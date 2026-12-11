"""Test cho cac lenh sets, review, card, plan va viec `report` doc cac bang on tap.

Chay tren thu muc tam (xem CliTestCase). "Hom nay" mac dinh 2026-12-15; dung self.set_today()
de dich chuyen khi can ngay muon hon.

Chay: python -I -m unittest discover -s tests -v
"""
import contextlib
import io
import json
import os
import shutil
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp  # noqa: E402
from test_pmp_inputs import CliTestCase, TODAY  # noqa: E402


class SrTestCase(CliTestCase):
    def set_today(self, iso):
        os.environ['PMP_TODAY'] = iso  # tearDown cua CliTestCase tu khoi phuc

    def add_set(self, set_id='domain-people', n=80, domain='people'):
        return self.run_cli('sets', 'add', '--id', set_id, '--title', 'Test %s' % set_id, '--source', 'lms',
                            '--n', str(n), '--minutes', '100')

    def review(self, correct, date, set_id='domain-people', *extra):
        return self.run_cli('review', '--set', set_id, '--correct', str(correct), '--date', date, *extra)

    def schedule(self):
        return self.rows('review_schedule')

    def pending(self, set_id='domain-people'):
        return [r for r in self.schedule() if r['set_id'] == set_id and r['status'] == 'pending']

    def make_question_bank(self, spec, question_name=None, answer_name=None):
        """spec: ten thu muc -> so cau. Mac dinh ten file la <thu muc>-question.md / -answer.md."""
        for folder, n in spec.items():
            base = os.path.join(self.tmp, 'question-bank', folder)
            os.makedirs(base)
            with open(os.path.join(base, question_name or folder + '-question.md'), 'w', encoding='utf-8') as f:
                f.write('# Title\n\n' + ''.join('## Question %d\n\nBody\n\n' % i for i in range(1, n + 1)))
            with open(os.path.join(base, answer_name or folder + '-answer.md'), 'w', encoding='utf-8') as f:
                f.write(''.join('## Question %d\n\n- Correct Answer: A\n\n' % i for i in range(1, n + 5)))


class SetsTests(SrTestCase):
    def test_scan_registers_lms_sets_and_ignores_answer_files(self):
        self.make_question_bank({'lms-domain-people': 3, 'lms-domain-process': 5, 'lms-domain-business': 2})
        os.makedirs(os.path.join(self.tmp, 'question-bank', 'other-folder'))
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('3 đề mới', out)
        rows = dict((r['set_id'], r) for r in self.rows('sets'))
        self.assertEqual(sorted(rows), ['lms-business', 'domain-people', 'lms-process'])
        self.assertEqual((rows['domain-people']['n_questions'], rows['domain-people']['domain_focus']), ('3', 'people'))
        self.assertEqual((rows['lms-business']['n_questions'], rows['lms-business']['domain_focus']), ('2', 'be'))
        self.assertEqual(rows['lms-process']['path'], 'question-bank/lms-domain-process/lms-domain-process-question.md')
        self.assertEqual(rows['domain-people']['status'], 'active')

    def test_scan_accepts_current_layout_with_plain_file_names(self):
        self.make_question_bank({'domain-people': 3, 'domain-business': 2}, question_name='question.md',
                                answer_name='answer.md')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        rows = dict((r['set_id'], r) for r in self.rows('sets'))
        self.assertEqual(sorted(rows), ['lms-business', 'domain-people'])
        self.assertEqual(rows['lms-business']['path'], 'question-bank/domain-business/question.md')
        self.assertEqual(rows['lms-business']['n_questions'], '2')

    def test_scan_skips_folder_without_question_file(self):
        os.makedirs(os.path.join(self.tmp, 'question-bank', 'domain-people'))
        with open(os.path.join(self.tmp, 'question-bank', 'domain-people', 'answer.md'), 'w') as f:
            f.write('## Question 1\n')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('Không có đề mới', out)

    def test_scan_is_idempotent_and_warns_on_count_change(self):
        self.make_question_bank({'lms-domain-people': 3})
        self.run_cli('sets', 'scan')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertIn('Không có đề mới', out)
        self.assertEqual(len(self.rows('sets')), 1)
        with open(os.path.join(self.tmp, 'question-bank', 'lms-domain-people', 'lms-domain-people-question.md'), 'a') as f:
            f.write('## Question 4\n')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertIn('có 4 câu', out)

    def test_scan_without_question_bank(self):
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 1)
        self.assertIn('question-bank', err)

    def test_scan_and_check_against_a_copy_of_the_real_question_bank(self):
        """Ban sao question-bank/ that (khong dung data/ that): 3 de x 80 cau, dung mau, chua nhap vao attempts."""
        for d in ('domain-people', 'domain-process', 'domain-business'):
            shutil.copytree(os.path.join(ROOT, 'question-bank', d), os.path.join(self.tmp, 'question-bank', d))
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('3 đề mới', out)
        rows = dict((r['set_id'], r) for r in self.rows('sets'))
        self.assertEqual(sorted(rows), ['lms-business', 'domain-people', 'lms-process'])
        self.assertEqual([r['n_questions'] for r in rows.values()], ['80'] * 3)
        self.assertEqual(rows['domain-people']['path'], 'question-bank/domain-people/question.md')
        code, out, err = self.run_cli('sets', 'check')
        self.assertEqual((code, err), (0, ''), out)
        self.assertEqual(out.count('chưa nhập vào attempts.csv'), 3)

    def test_add_validates_and_rejects_duplicates(self):
        self.assertEqual(self.add_set()[0], 0)
        code, out, err = self.add_set()
        self.assertEqual(code, 1)
        self.assertIn('đã có', err)
        code, out, err = self.run_cli('sets', 'add', '--id', 'Bad Id', '--title', 't', '--source', 'lms',
                                      '--n', '0')
        self.assertEqual(code, 1)
        for needle in ('--id', '--n'):
            self.assertIn(needle, err)

    def test_list(self):
        code, out, err = self.run_cli('sets', 'list')
        self.assertIn('sets scan', out)
        self.add_set()
        self.review(60, '2026-12-01')
        code, out, err = self.run_cli('sets', 'list')
        self.assertIn('domain-people', out)
        self.assertIn('đã làm 1 lượt', out)
        self.assertIn('lượt 2 hạn 05/12/2026', out)


class ReviewTests(SrTestCase):
    def setUp(self):
        super(ReviewTests, self).setUp()
        self.assertEqual(self.add_set()[0], 0)

    def test_first_round_creates_session_and_schedules_second(self):
        code, out, err = self.review(60, '2026-12-01')
        self.assertEqual(code, 0, err)
        s = self.rows('review_sessions')[0]
        self.assertEqual((s['session_id'], s['round'], s['scope'], s['n_questions'], s['n_correct']),
                         ('domain-people-r1', '1', 'full', '80', '60'))
        p = self.pending()
        self.assertEqual(len(p), 1)
        # 01/12 + 3 ngay = 04/12 la ngay du phong (0 phut) -> don 1 ngay sang 05/12 (T7, 210 phut)
        self.assertEqual((p[0]['round'], p[0]['due_date'], p[0]['interval_days']), ('2', '2026-12-05', '3'))
        self.assertIn('dời 1 ngày', p[0]['note'])
        self.assertIn('Lượt 1 của domain-people: 60/80 (75%)', out)
        self.assertIn('05/12/2026', out)

    def test_full_chain_advances_then_masters(self):
        self.set_today('2027-01-14')
        self.review(60, '2026-12-01')
        code, out, err = self.review(70, '2026-12-05')            # 87,5% -> giãn 3 -> 7
        self.assertEqual(code, 0, err)
        p = self.pending()[0]
        self.assertEqual((p['round'], p['due_date'], p['interval_days']), ('3', '2026-12-12', '7'))
        self.review(70, '2026-12-12')                              # -> 14
        p = self.pending()[0]
        self.assertEqual((p['round'], p['due_date'], p['interval_days']), ('4', '2026-12-26', '14'))
        code, out, err = self.review(70, '2026-12-26')            # qua khoang cach cuoi -> mastered
        self.assertEqual(code, 0, err)
        self.assertIn('mastered', out)
        self.assertEqual(self.pending(), [])
        self.assertEqual([(r['round'], r['status'], r['session_id']) for r in self.schedule()],
                         [('2', 'done', 'domain-people-r2'), ('3', 'done', 'domain-people-r3'), ('4', 'done', 'domain-people-r4')])
        self.assertEqual(self.rows('sets')[0]['status'], 'mastered')
        code, out, err = self.review(70, '2026-12-27')
        self.assertEqual(code, 1)
        self.assertIn('mastered', err)
        self.assertEqual(self.review(70, '2026-12-27', 'domain-people', '--force')[0], 0)

    def test_low_score_resets_to_first_gap(self):
        self.review(60, '2026-12-01')
        self.review(45, '2026-12-05')                              # 56% < 60% -> quay ve 3 ngay
        p = self.pending()[0]
        self.assertEqual((p['round'], p['interval_days']), ('3', '3'))
        self.assertIn('quay về khoảng cách đầu', p['note'])
        self.assertEqual(p['due_date'], '2026-12-08')              # khong ngay nao du 100 phut trong 2 ngay toi
        self.assertIn('không có ngày đủ thời gian', p['note'])

    def test_middle_score_repeats_same_gap(self):
        self.set_today('2026-12-20')
        self.review(60, '2026-12-01')
        self.review(70, '2026-12-05')                              # -> 7 ngay (round 3, due 12/12)
        self.review(55, '2026-12-12')                              # 68,75% -> lap lai 7 ngay
        p = self.pending()[0]
        self.assertEqual((p['round'], p['interval_days'], p['due_date']), ('4', '7', '2026-12-19'))
        self.assertIn('lặp lại khoảng cách', p['note'])

    def test_low_first_round_is_flagged_but_still_scheduled(self):
        self.review(30, '2026-12-01')
        p = self.pending()[0]
        self.assertEqual(p['interval_days'], '3')
        self.assertIn('điểm lượt 1 dưới 60%', p['note'])

    def test_lateness_is_recorded_on_the_completed_row(self):
        self.review(60, '2026-12-01')                              # hạn 05/12
        code, out, err = self.review(70, '2026-12-08')
        self.assertIn('trễ 3 ngày', out)
        done = [r for r in self.schedule() if r['status'] == 'done'][0]
        self.assertIn('làm trễ 3 ngày', done['note'])
        # lượt sau tính từ ngày làm thật (08/12 + 7 = 15/12), không phải từ hạn cũ
        self.assertEqual(self.pending()[0]['due_date'], '2026-12-15')

    def test_early_round(self):
        self.review(60, '2026-12-01')
        code, out, err = self.review(70, '2026-12-03')
        self.assertIn('sớm 2 ngày', out)

    def test_cutoff_clamps_and_stops(self):
        self.set_today('2027-01-14')
        self.review(60, '2027-01-12')                              # +3 = 15/01 vượt hạn cuối 14/01
        p = self.pending()[0]
        self.assertEqual(p['due_date'], '2027-01-14')
        self.assertIn('hạn cuối', p['note'])
        code, out, err = self.run_cli('sets', 'add', '--id', 'late-1', '--title', 't', '--source', 'x',
                                      '--n', '10')
        code, out, err = self.review(5, '2027-01-14', 'late-1', '--n', '10')
        self.assertEqual(code, 0, err)
        self.assertIn('hạn cuối', out)
        self.assertEqual(self.pending('late-1'), [])

    def test_one_set_per_day_across_sets(self):
        self.add_set('b-1')
        self.review(60, '2026-12-02', 'domain-people')
        self.review(60, '2026-12-02', 'b-1')
        self.assertEqual(self.pending('domain-people')[0]['due_date'], '2026-12-05')
        self.assertEqual(self.pending('b-1')[0]['due_date'], '2026-12-06')
        self.assertIn('dời 1 ngày', self.pending('b-1')[0]['note'])

    def test_missed_only_session_does_not_touch_schedule(self):
        self.review(60, '2026-12-01')
        before = self.schedule()
        code, out, err = self.review(9, '2026-12-03', 'domain-people', '--scope', 'missed_only', '--n', '12')
        self.assertEqual(code, 0, err)
        self.assertIn('không đổi lịch', out)
        self.review(11, '2026-12-04', 'domain-people', '--scope', 'missed_only', '--n', '12')
        self.assertEqual(self.schedule(), before)
        ids = [r['session_id'] for r in self.rows('review_sessions')]
        self.assertEqual(ids, ['domain-people-r1', 'domain-people-r1m1', 'domain-people-r1m2'])

    def test_missed_only_needs_prior_full_round_and_n(self):
        code, out, err = self.review(5, '2026-12-01', 'domain-people', '--scope', 'missed_only', '--n', '10')
        self.assertEqual(code, 1)
        self.assertIn('chưa có lượt làm đủ đề', err)
        self.review(60, '2026-12-01')
        code, out, err = self.review(5, '2026-12-02', 'domain-people', '--scope', 'missed_only')
        self.assertEqual(code, 1)
        self.assertIn('--n', err)

    def test_validation_errors(self):
        code, out, err = self.review(60, '2026-12-01', 'nope')
        self.assertEqual(code, 1)
        self.assertIn('sets scan', err)
        code, out, err = self.review(81, '2026-12-01')
        self.assertEqual(code, 1)
        self.assertIn('lớn hơn', err)
        code, out, err = self.review(10, '2026-12-01', 'domain-people', '--n', '40')
        self.assertEqual(code, 1)
        self.assertIn('đủ 80 câu', err)
        code, out, err = self.review(60, '2026-12-16')
        self.assertEqual(code, 1)
        self.assertIn('tương lai', err)
        self.assertFalse(os.path.exists(self.path('review_sessions')))

    def test_same_day_full_round_rejected(self):
        self.review(60, '2026-12-01')
        code, out, err = self.review(65, '2026-12-01')
        self.assertEqual(code, 1)
        self.assertIn('--force', err)

    def test_dry_run_writes_nothing(self):
        code, out, err = self.review(60, '2026-12-01', 'domain-people', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.assertFalse(os.path.exists(self.path('review_sessions')))
        self.assertFalse(os.path.exists(self.path('review_schedule')))

    def test_schedule_rewrite_is_backed_up(self):
        self.review(60, '2026-12-01')
        self.review(70, '2026-12-05')
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'review_schedule.csv')))

    def test_session_has_no_minutes_column(self):
        self.review(60, '2026-12-01')
        self.assertNotIn('minutes', self.rows('review_sessions')[0])
        code, out, err = self.review(60, '2026-12-02', 'domain-people', '--minutes', '96')
        self.assertEqual(code, 2)                                  # tham so cu da bo

    def test_report_reads_review_tables(self):
        self.set_today('2026-12-10')
        self.review(60, '2026-12-01')
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        self.assertIn('[6 Ôn tập ngắt quãng]', out)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        item = rep['review_queue']['sets']['items'][0]
        self.assertEqual((item['set_id'], item['rounds_done'], item['last_pct']), ('domain-people', 1, 75.0))
        self.assertEqual(item['overdue_days'], 5)       # hạn 05/12, hôm nay 10/12
        self.assertEqual(rep['review_queue']['sets']['overdue'], ['domain-people'])
        self.assertEqual(rep['data_status']['tables']['review_sessions'], 1)


class CardTests(SrTestCase):
    def add_card(self, front='Định nghĩa risk?', *extra):
        return self.run_cli('card', 'add', '--task', 'BE5', '--front', front, '--back', 'Sự kiện bất định', *extra)

    def test_add_assigns_sequential_ids_and_is_due_immediately(self):
        self.add_card()
        code, out, err = self.add_card('Issue là gì?', '--source', 'knowledge/pmp_risk.md', '--origin', 'knowledge')
        self.assertEqual(code, 0, err)
        rows = self.rows('cards')
        self.assertEqual([r['card_id'] for r in rows], ['c-1', 'c-2'])
        self.assertEqual((rows[1]['box'], rows[1]['created'], rows[1]['next_due'], rows[1]['last_review']),
                         ('1', TODAY, TODAY, ''))
        self.assertEqual((rows[1]['origin'], rows[1]['source_ref']), ('knowledge', 'knowledge/pmp_risk.md'))
        self.assertEqual(rows[0]['origin'], 'manual')

    def test_add_validation(self):
        code, out, err = self.run_cli('card', 'add', '--task', 'ZZ1', '--front', 'x')
        self.assertEqual(code, 1)
        self.assertIn('--task', err)
        self.assertIn('--back', err)
        code, out, err = self.add_card('x', '--origin', 'magic')
        self.assertEqual(code, 1)
        self.assertIn('--origin', err)

    def test_review_moves_boxes_and_logs_history(self):
        self.add_card('Định nghĩa risk?', '--date', '2026-12-13')
        code, out, err = self.run_cli('card', 'review', '--id', 'c-1', '--result', '1', '--date', '2026-12-14')
        self.assertEqual(code, 0, err)
        c = self.rows('cards')[0]
        self.assertEqual((c['box'], c['last_review'], c['next_due']), ('2', '2026-12-14', '2026-12-16'))  # hộp 2: 2 ngày
        self.assertIn('hộp 2', out)
        code, out, err = self.run_cli('card', 'review', '--id', 'c-1', '--result', '0')  # hôm nay, quên
        self.assertEqual(code, 0, err)
        c = self.rows('cards')[0]
        self.assertEqual((c['box'], c['last_review'], c['next_due']), ('1', TODAY, '2026-12-16'))  # hộp 1: 1 ngày
        self.assertEqual([(r['card_id'], r['date'], r['result']) for r in self.rows('card_reviews')],
                         [('c-1', '2026-12-14', '1'), ('c-1', TODAY, '0')])

    def test_review_future_date_rejected_and_box_capped(self):
        self.add_card()
        code, out, err = self.run_cli('card', 'review', '--id', 'c-1', '--result', '1', '--date', '2026-12-16')
        self.assertEqual(code, 1)
        for day in range(1, 7):
            self.run_cli('card', 'review', '--id', 'c-1', '--result', '1', '--date', '2026-12-%02d' % day)
        c = self.rows('cards')[0]
        self.assertEqual(c['box'], '5')
        self.assertEqual(c['next_due'], '2026-12-22')  # 06/12 + 16 ngày

    def test_review_requires_valid_card_and_blocks_same_day_repeat(self):
        self.add_card()
        code, out, err = self.run_cli('card', 'review', '--id', 'c-9', '--result', '1')
        self.assertEqual(code, 1)
        self.assertIn('không thấy thẻ', err)
        self.run_cli('card', 'review', '--id', 'c-1', '--result', '1')
        code, out, err = self.run_cli('card', 'review', '--id', 'c-1', '--result', '0')
        self.assertEqual(code, 1)
        self.assertIn('--force', err)
        code, out, err = self.run_cli('card', 'review', '--id', 'c-1', '--result', '7')
        self.assertEqual(code, 1)
        self.assertIn('--result', err)

    def test_review_backs_up_cards_file(self):
        self.add_card()
        self.run_cli('card', 'review', '--id', 'c-1', '--result', '1')
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'cards.csv')))

    def test_list_shows_due_and_overdue(self):
        self.add_card('Thẻ A')
        self.add_card('Thẻ B', '--date', '2026-12-10')
        self.run_cli('card', 'review', '--id', 'c-1', '--result', '1')   # c-1 -> 17/12, chưa đến hạn
        code, out, err = self.run_cli('card', 'list')
        self.assertEqual(code, 0, err)
        self.assertIn('c-2', out)
        self.assertNotIn('c-1 ', out)
        self.assertIn('trễ 5 ngày', out)
        self.assertIn('Tổng 2 thẻ, 1 quá hạn (khối lượng một ngày: 20)', out)
        code, out, err = self.run_cli('card', 'list', '--all')
        self.assertIn('c-1', out)

    def test_dry_run(self):
        code, out, err = self.add_card('x', '--dry-run')
        self.assertIn('[dry-run]', out)
        self.assertFalse(os.path.exists(self.path('cards')))

    def test_report_reads_cards(self):
        self.add_card()
        self.run_cli('card', 'review', '--id', 'c-1', '--result', '1')
        code, out, err = self.run_cli('report', '--json')
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        c = rep['review_queue']['cards']
        self.assertEqual((c['total'], c['overdue']), (1, 0))
        self.assertEqual(c['retention']['pct'], 100.0)
        self.assertEqual(c['boxes']['2'], 1)


class PlanTests(SrTestCase):
    def test_show_three_days_with_checkpoint(self):
        code, out, err = self.run_cli('plan', '--show', '3')
        self.assertEqual(code, 0, err)
        lines = out.splitlines()
        self.assertIn('Kế hoạch 3 ngày tới (từ 15/12/2026)', lines[0])
        self.assertTrue(lines[1].startswith('15/12 T3 D25 P4'))
        self.assertIn('[G1]', lines[2])
        self.assertTrue(lines[3].startswith('17/12 T5 D27'))

    def test_default_is_three_days_and_buffer_tag(self):
        self.set_today('2026-12-24')
        code, out, err = self.run_cli('plan')
        self.assertEqual(len([l for l in out.splitlines() if ' D' in l]), 3)
        self.assertIn('[dự phòng]', out)  # 25/12

    def test_shows_due_set_review_and_overdue(self):
        self.add_set()
        self.review(60, '2026-12-01')            # hạn 05/12
        self.set_today('2026-12-15')
        code, out, err = self.run_cli('plan', '--show', '2')
        self.assertIn('Quá hạn: đề domain-people lượt 2', out)
        self.review(60, '2026-12-12', 'domain-people', '--force')   # lượt 2: 60/80 = 75% -> lặp lại 3 ngày -> 15/12
        code, out, err = self.run_cli('plan', '--show', '1')
        self.assertIn('Làm lại đề domain-people lượt 3 (hạn hôm nay)', out)

    def test_shows_cards_and_retest_counts(self):
        self.run_cli('card', 'add', '--task', 'BE5', '--front', 'a', '--back', 'b', '--date', '2026-12-10')
        self.error(date='2026-12-10')
        code, out, err = self.run_cli('plan', '--show', '1')
        self.assertIn('Thẻ đến hạn hôm nay: 1', out)
        self.assertIn('Câu lỗi đến hạn làm lại: 1', out)

    def test_invalid_show_and_past_the_plan(self):
        for bad in ('0', 'x', '99'):
            code, out, err = self.run_cli('plan', '--show', bad)
            self.assertEqual(code, 1, bad)
        self.set_today('2027-01-20')
        code, out, err = self.run_cli('plan', '--show', '3')
        self.assertIn('Không còn ngày nào', out)

    def test_plan_is_read_only(self):
        before = self.raw('plan.csv')
        self.run_cli('plan', '--show', '5')
        self.assertEqual(self.raw('plan.csv'), before)


class SchemaTests(unittest.TestCase):
    def test_schemas_match_database_design(self):
        self.assertEqual(pmp.SCHEMAS['sets'], ['set_id', 'title', 'source', 'n_questions', 'minutes', 'status'])
        self.assertEqual(pmp.SCHEMAS['review_schedule'],
                         ['set_id', 'round', 'due_date', 'interval_days', 'status', 'session_id', 'note'])
        self.assertEqual(pmp.SCHEMAS['card_reviews'], ['card_id', 'date', 'result'])
        self.assertEqual(len(pmp.SCHEMAS['cards']), 10)


if __name__ == '__main__':
    unittest.main()
