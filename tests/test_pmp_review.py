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

    def make_question_bank(self, spec, question_name='question.md', extra_files=()):
        """spec: tên thư mục (= tên bài test) -> số câu. Ghi question.md theo mẫu DATABASE.md mục 4.15
        (chỉ nội dung, không có dòng metadata); extra_files: các file khác ghi thêm vào mỗi thư mục."""
        for folder, n in spec.items():
            base = os.path.join(self.tmp, 'question-bank', folder)
            os.makedirs(base)
            with open(os.path.join(base, question_name), 'w', encoding='utf-8') as f:
                f.write('# Title\n\n' + ''.join('## Question %d\n\nBody\n\n- A. a\n- B. b\n\n' % i for i in range(1, n + 1)))
            for name in extra_files:
                with open(os.path.join(base, name), 'w', encoding='utf-8') as f:
                    f.write(''.join('## Question %d\n\nGiải thích...\n\n' % i for i in range(1, n + 5)))


class SetsTests(SrTestCase):
    """`sets scan` theo DATABASE.md mục 2 "Quy tắc lưu một bài test" (#33): mỗi thư mục con của question-bank/ có
    question.md là một bài test, tên thư mục là set_id; không còn tên lms-*, cột path hay domain_focus."""

    def test_scan_registers_each_folder_with_question_file(self):
        self.make_question_bank({'domain-people': 3, 'domain-process': 5, 'domain-business': 2},
                                extra_files=('wrong-answer-v1.md', 'tag-stats.md'))
        os.makedirs(os.path.join(self.tmp, 'question-bank', 'other-folder'))          # không có question.md
        with open(os.path.join(self.tmp, 'question-bank', 'pmp_experiement.md'), 'w', encoding='utf-8') as f:
            f.write('## Question 1\n')                                                 # file lẻ, không phải bài test
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('Đã đăng ký 3 bài test mới.', out)
        with open(self.path('sets'), encoding='utf-8-sig') as f:
            self.assertEqual(f.readline().strip(), ','.join(pmp.SCHEMAS['sets']))
        rows = dict((r['set_id'], r) for r in self.rows('sets'))
        self.assertEqual(sorted(rows), ['domain-business', 'domain-people', 'domain-process'])
        self.assertEqual([rows[s]['n_questions'] for s in ('domain-people', 'domain-process', 'domain-business')],
                         ['3', '5', '2'])                                             # đếm theo question.md, không theo file khác
        self.assertEqual((rows['domain-people']['title'], rows['domain-people']['source'], rows['domain-people']['status']),
                         ('domain-people', 'lms', 'active'))
        qs = self.rows('questions')                                                    # mỗi câu một dòng trống chờ điền
        self.assertEqual(len(qs), 10)
        q1 = next(r for r in qs if r['question_ref'] == 'domain-process-Q5')
        self.assertEqual((q1['set_id'], q1['q_no'], q1['select_n'], q1['correct_answer']), ('domain-process', '5', '', ''))

    def test_scan_only_reads_question_md(self):
        self.make_question_bank({'old-layout': 3}, question_name='old-layout-question.md')   # tên file cũ không còn được nhận
        self.make_question_bank({'domain-people': 2}, extra_files=('answer-v1.md',))
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        rows = dict((r['set_id'], r) for r in self.rows('sets'))
        self.assertEqual(sorted(rows), ['domain-people'])
        self.assertEqual(rows['domain-people']['n_questions'], '2')

    def test_scan_skips_folder_without_question_file(self):
        os.makedirs(os.path.join(self.tmp, 'question-bank', 'domain-people'))
        with open(os.path.join(self.tmp, 'question-bank', 'domain-people', 'answer.md'), 'w') as f:
            f.write('## Question 1\n')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('Không có bài test mới để đăng ký', out)
        self.assertFalse(os.path.exists(self.path('sets')))

    def test_scan_is_idempotent_and_warns_on_count_change(self):
        self.make_question_bank({'domain-people': 3})
        self.run_cli('sets', 'scan')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertIn('Không có bài test mới để đăng ký', out)
        self.assertEqual((len(self.rows('sets')), len(self.rows('questions'))), (1, 3))
        with open(os.path.join(self.tmp, 'question-bank', 'domain-people', 'question.md'), 'a', encoding='utf-8') as f:
            f.write('## Question 4\n\nBody\n\n- A. a\n- B. b\n')
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('có 4 câu trong question.md nhưng sets.csv ghi 3', out)         # cảnh báo, không tự sửa sets.csv
        self.assertEqual(self.rows('sets')[0]['n_questions'], '3')
        self.assertIn('Đã thêm 1 dòng', out)                                           # câu mới vẫn có dòng trong questions.csv
        self.assertEqual(len(self.rows('questions')), 4)

    def test_scan_without_question_bank(self):
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 1)
        self.assertIn('question-bank', err)

    def test_scan_and_check_against_a_copy_of_the_real_question_bank(self):
        """Bản sao question-bank/ thật (không dùng data/ thật): 3 bài test × 80 câu, question.md đúng mẫu.
        questions.csv mới chỉ có dòng trống do `sets scan` tạo, nên `sets check` chỉ được báo việc chưa điền
        select_n/correct_answer, không được báo lỗi nào ở file trong question-bank/."""
        for d in ('domain-people', 'domain-process', 'domain-business'):
            shutil.copytree(os.path.join(ROOT, 'question-bank', d), os.path.join(self.tmp, 'question-bank', d))
        code, out, err = self.run_cli('sets', 'scan')
        self.assertEqual(code, 0, err)
        self.assertIn('Đã đăng ký 3 bài test mới.', out)
        rows = dict((r['set_id'], r) for r in self.rows('sets'))
        self.assertEqual(sorted(rows), ['domain-business', 'domain-people', 'domain-process'])
        self.assertEqual([r['n_questions'] for r in rows.values()], ['80'] * 3)
        self.assertEqual(len(self.rows('questions')), 240)
        code, out, err = self.run_cli('sets', 'check')
        self.assertEqual(code, 1, out)
        self.assertNotIn('question-bank/', err)                                        # question.md của cả 3 bài đều đúng mẫu
        self.assertEqual(err.count('câu 1: chưa điền select_n trong questions.csv'), 3)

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
        self.review(60, '2026-11-28')
        code, out, err = self.run_cli('sets', 'list')
        self.assertIn('domain-people', out)
        self.assertIn('đã làm 1 lượt', out)
        self.assertIn('lượt 2 hạn 05/12/2026', out)


class ReviewTests(SrTestCase):
    def setUp(self):
        super(ReviewTests, self).setUp()
        self.assertEqual(self.add_set()[0], 0)

    def test_first_round_creates_session_and_schedules_second(self):
        code, out, err = self.review(60, '2026-11-27')
        self.assertEqual(code, 0, err)
        s = self.rows('review_sessions')[0]
        self.assertEqual((s['session_id'], s['round'], s['scope'], s['n_questions'], s['n_correct']),
                         ('domain-people-r1', '1', 'full', '80', '60'))
        p = self.pending()
        self.assertEqual(len(p), 1)
        # 27/11 + 7 ngay = 04/12 la ngay du phong -> don 1 ngay sang 05/12
        self.assertEqual((p[0]['round'], p[0]['due_date'], p[0]['interval_days']), ('2', '2026-12-05', '7'))
        self.assertIn('dời 1 ngày', p[0]['note'])
        self.assertIn('Lượt 1 của domain-people: 60/80 (75%)', out)
        self.assertIn('05/12/2026', out)

    def test_three_rounds_then_no_more_schedule_but_a_fourth_can_be_recorded(self):
        self.set_today('2027-01-14')
        self.review(60, '2026-12-01')                              # lượt 2 hạn 08/12
        code, out, err = self.review(70, '2026-12-08')
        self.assertEqual(code, 0, err)
        p = self.pending()[0]
        self.assertEqual((p['round'], p['due_date'], p['interval_days']), ('3', '2026-12-22', '14'))
        code, out, err = self.review(30, '2026-12-22')             # điểm thấp cũng không xếp thêm
        self.assertEqual(code, 0, err)
        self.assertIn('Đã đủ 3 lượt', out)
        self.assertEqual(self.pending(), [])
        self.assertEqual([(r['round'], r['status'], r['session_id']) for r in self.schedule()],
                         [('2', 'done', 'domain-people-r2'), ('3', 'done', 'domain-people-r3')])
        self.assertEqual(self.rows('sets')[0]['status'], 'mastered')
        code, out, err = self.review(70, '2026-12-27')             # lượt 4 do anh chủ động: không cần --force
        self.assertEqual(code, 0, err)
        self.assertEqual(self.pending(), [])
        self.assertEqual(self.rows('review_sessions')[-1]['session_id'], 'domain-people-r4')

    def test_score_does_not_change_the_gap(self):
        self.review(60, '2026-12-01')
        self.review(30, '2026-12-08')                              # 37,5% vẫn đi tiếp lượt 3 sau 14 ngày
        p = self.pending()[0]
        self.assertEqual((p['round'], p['interval_days'], p['due_date']), ('3', '14', '2026-12-22'))

    def test_low_first_round_is_flagged_but_still_scheduled(self):
        self.review(30, '2026-12-01')
        p = self.pending()[0]
        self.assertEqual(p['interval_days'], '7')
        self.assertIn('điểm lượt 1 dưới 60%', p['note'])

    def test_lateness_is_recorded_on_the_completed_row(self):
        self.review(60, '2026-12-01')                              # hạn 08/12
        code, out, err = self.review(70, '2026-12-10')
        self.assertIn('trễ 2 ngày', out)
        done = [r for r in self.schedule() if r['status'] == 'done'][0]
        self.assertIn('làm trễ 2 ngày', done['note'])
        # lượt sau tính từ ngày làm thật (10/12 + 14 = 24/12), không phải từ hạn cũ
        self.assertEqual(self.pending()[0]['due_date'], '2026-12-24')

    def test_early_round_is_recorded_with_a_warning(self):
        self.review(60, '2026-12-01')
        code, out, err = self.review(70, '2026-12-03')
        self.assertEqual(code, 0, err)
        self.assertIn('sớm 5 ngày', out)
        self.assertIn('ít nhất 7 ngày', out)

    def test_cutoff_clamps_and_stops(self):
        self.set_today('2027-01-14')
        self.review(60, '2027-01-12')                              # +7 = 19/01 vượt hạn cuối 14/01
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
        self.assertEqual(self.pending('domain-people')[0]['due_date'], '2026-12-09')
        self.assertEqual(self.pending('b-1')[0]['due_date'], '2026-12-10')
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
        self.assertIn('[5 Ôn tập ngắt quãng]', out)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        item = rep['review_queue']['sets']['items'][0]
        self.assertEqual((item['set_id'], item['rounds_done'], item['last_pct']), ('domain-people', 1, 75.0))
        self.assertEqual(item['overdue_days'], 2)       # hạn 08/12, hôm nay 10/12
        self.assertEqual(rep['review_queue']['sets']['overdue'], ['domain-people'])
        self.assertEqual(rep['data_status']['tables']['review_sessions'], 1)


class PlanTests(SrTestCase):
    def test_show_three_days_with_checkpoint(self):
        code, out, err = self.run_cli('plan', '--show', '3')
        self.assertEqual(code, 0, err)
        lines = out.splitlines()
        self.assertIn('Kế hoạch 3 ngày tới (từ 15/12/2026)', lines[0])
        self.assertTrue(lines[1].startswith('15/12 T3 D25 P3'))
        self.assertIn('[G1]', lines[2])
        self.assertTrue(lines[3].startswith('17/12 T5 D27'))

    def test_default_is_three_days_and_buffer_tag(self):
        self.set_today('2026-12-24')
        code, out, err = self.run_cli('plan')
        self.assertEqual(len([l for l in out.splitlines() if ' D' in l]), 3)
        self.assertIn('[dự phòng]', out)  # 25/12

    def test_shows_due_set_review_and_overdue(self):
        self.add_set()
        self.review(60, '2026-12-01')            # hạn 08/12
        self.set_today('2026-12-15')
        code, out, err = self.run_cli('plan', '--show', '2')
        self.assertIn('Quá hạn: đề domain-people lượt 2', out)
        self.add_set('b-1')
        self.review(60, '2026-12-08', 'b-1')     # hạn 15/12
        code, out, err = self.run_cli('plan', '--show', '1')
        self.assertIn('Làm lại đề b-1 lượt 2 (hạn hôm nay)', out)

    def test_does_not_mention_question_retests_or_cards(self):
        code, out, err = self.run_cli('plan', '--show', '1')
        self.assertEqual(code, 0, err)
        self.assertNotIn('Câu lỗi', out)           # lệnh retest và bảng errors đã bỏ
        self.assertNotIn('Thẻ', out)               # thẻ Active Recall đã chuyển sang BACKLOG.md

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
        self.assertNotIn('cards', pmp.SCHEMAS)


if __name__ == '__main__':
    unittest.main()
