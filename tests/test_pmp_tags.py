"""Test cho pmp_tags.py (lich 3 lan) va lenh `pmp.py tags` (DATABASE.md muc 4.18-4.19).

"Hom nay" trong test la 2026-12-15 (TODAY cua test_pmp_inputs).
Chay: python -I -m unittest discover -s tests -v
"""
import csv
import json
import os
import sys
import unittest
from datetime import date
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp  # noqa: E402
import pmp_tags  # noqa: E402
from test_pmp_inputs import CliTestCase  # noqa: E402

GAPS = [7, 14]
D = date


class TagStateTests(unittest.TestCase):
    def test_just_learned_is_due_seven_days_later(self):
        s = pmp_tags.tag_state(D(2026, 12, 1), [], GAPS)
        self.assertEqual((s['times'], s['last'], s['due'], s['n_reviews'], s['finished']),
                         (1, D(2026, 12, 1), D(2026, 12, 8), 0, False))

    def test_three_rounds_from_the_real_dates_then_finished(self):
        with open(os.path.join(ROOT, 'config.json'), encoding='utf-8') as f:
            cfg = json.load(f)
        self.assertEqual((cfg['tag_review_gaps_days'], cfg['set_review_gaps_days']), ([7, 14], [7, 14]))
        learned = D(2026, 11, 22)                                                   # lần 1
        s = pmp_tags.tag_state(learned, [(D(2026, 12, 2), 2)], GAPS)                # lần 2 làm trễ
        self.assertEqual((s['times'], s['due']), (2, D(2026, 12, 16)))              # lần 3: +14 từ ngày làm thật
        s = pmp_tags.tag_state(learned, [(D(2026, 12, 2), 2), (D(2026, 12, 16), 0)], GAPS)
        self.assertEqual((s['times'], s['due'], s['finished'], s['last_grade']), (3, None, True, 0))
        s = pmp_tags.tag_state(learned, [(D(2026, 12, 2), 2), (D(2026, 12, 16), 0), (D(2026, 12, 20), 2)], GAPS)
        self.assertEqual((s['times'], s['due']), (4, None))                         # lần 4 anh tự ôn: vẫn không xếp

    def test_grade_does_not_change_the_schedule(self):
        states = [pmp_tags.tag_state(D(2026, 12, 1), [(D(2026, 12, 8), g)], GAPS) for g in pmp_tags.GRADES]
        self.assertEqual([s['due'] for s in states], [D(2026, 12, 22)] * 3)
        self.assertEqual([s['lapses'] for s in states], [1, 0, 0])

    def test_reviews_are_replayed_in_date_order(self):
        a = pmp_tags.tag_state(D(2026, 12, 1), [(D(2026, 12, 5), 0), (D(2026, 12, 2), 2)], GAPS)
        b = pmp_tags.tag_state(D(2026, 12, 1), [(D(2026, 12, 2), 2), (D(2026, 12, 5), 0)], GAPS)
        self.assertEqual(a, b)

    def test_due_is_clamped_to_cutoff_and_finished_at_cutoff(self):
        cut = D(2027, 1, 14)
        s = pmp_tags.tag_state(D(2027, 1, 1), [(D(2027, 1, 12), 2)], GAPS, cut)
        self.assertEqual((s['due'], s['finished']), (cut, False))
        s = pmp_tags.tag_state(D(2027, 1, 1), [(cut, 2)], GAPS, cut)
        self.assertEqual((s['due'], s['finished']), (None, True))

    def test_a_date_set_by_hand_after_the_third_round_is_still_due(self):
        tags = [{'tag_id': 'a', 'learned': '1', 'learned_date': '2026-11-22'}]
        log = [{'tag_id': 'a', 'date': '2026-11-22', 'grade': '', 'next_date': ''},
               {'tag_id': 'a', 'date': '2026-11-29', 'grade': '2', 'next_date': ''},
               {'tag_id': 'a', 'date': '2026-12-13', 'grade': '0', 'next_date': '2026-12-20'}]
        s = pmp_tags.states_from_rows(tags, log, GAPS, None)['a']
        self.assertEqual((s['due'], s['finished']), (D(2026, 12, 20), False))


class QueueTests(unittest.TestCase):
    TAGS = [{'tag_id': 'a', 'qtags': 'A', 'learned': '1'}, {'tag_id': 'b', 'qtags': 'B (vi);B', 'learned': '1'},
            {'tag_id': 'c', 'qtags': '', 'learned': '0'}, {'tag_id': 'd', 'qtags': 'D', 'learned': '0'}]
    QUESTIONS = [{'question_ref': 'q1', 'tags': 'A'}, {'question_ref': 'q2', 'tags': 'B (vi)'},
                 {'question_ref': 'q3', 'tags': 'B'}, {'question_ref': 'q4', 'tags': 'D'},
                 {'question_ref': 'q5', 'tags': 'khong-co'}]

    def attempt(self, ref, correct, first='1'):
        return {'question_ref': ref, 'first_attempt': first, 'correct': correct}

    def test_accuracy_counts_first_attempts_only_and_maps_by_qtags(self):
        att = [self.attempt('q1', '1'), self.attempt('q2', '0'), self.attempt('q3', '0'), self.attempt('q4', '0'),
               self.attempt('q4', '0', first='0'), self.attempt('q5', '0')]
        acc = pmp_tags.tag_accuracy(self.TAGS, self.QUESTIONS, att)
        self.assertEqual(acc['a'], {'n': 1, 'wrong': 0})
        self.assertEqual(acc['b'], {'n': 2, 'wrong': 2})
        self.assertEqual(acc['c'], {'n': 0, 'wrong': 0})
        self.assertEqual(acc['d'], {'n': 1, 'wrong': 1})

    def state(self, due, finished=False):
        return {'times': 1, 'last': due, 'due': due, 'n_reviews': 0, 'lapses': 0, 'finished': finished}

    def test_due_queue_skips_future_and_finished_and_orders_by_lateness_then_wrong(self):
        today = D(2026, 12, 15)
        states = {'a': self.state(D(2026, 12, 10)), 'b': self.state(D(2026, 12, 10)), 'c': self.state(D(2026, 12, 14)),
                  'd': self.state(D(2026, 12, 16)), 'e': self.state(D(2026, 12, 1), finished=True),
                  'f': self.state(D(2026, 12, 15))}
        acc = {'a': {'n': 5, 'wrong': 1}, 'b': {'n': 5, 'wrong': 4}}
        self.assertEqual(pmp_tags.due_queue(states, today, acc), [('b', 5), ('a', 5), ('c', 1), ('f', 0)])

    def test_learn_queue_orders_unlearned_by_wrong(self):
        acc = {'c': {'n': 3, 'wrong': 0}, 'd': {'n': 3, 'wrong': 2}}
        self.assertEqual(pmp_tags.learn_queue(self.TAGS, acc), ['d', 'c'])


class HelperTests(unittest.TestCase):
    TAGS = [{'tag_id': 'icc', 'keyword': 'Integrated Change Control'}, {'tag_id': 'cr', 'keyword': 'Change Request'},
            {'tag_id': 'risk-register', 'keyword': 'Risk Register & Prompt Lists'}]

    def test_parse_grade(self):
        self.assertEqual([pmp_tags.parse_grade(x) for x in ('0', '1', '2', 'good', 'AGAIN', 'hard')], [0, 1, 2, 2, 0, 1])
        for bad in ('3', 'x', ''):
            with self.assertRaises(ValueError):
                pmp_tags.parse_grade(bad)

    def test_resolve_tag(self):
        self.assertEqual(pmp_tags.resolve_tag(self.TAGS, 'ICC')['tag_id'], 'icc')
        self.assertEqual(pmp_tags.resolve_tag(self.TAGS, 'register')['tag_id'], 'risk-register')
        with self.assertRaises(ValueError):
            pmp_tags.resolve_tag(self.TAGS, 'change')       # khop icc va cr
        with self.assertRaises(ValueError):
            pmp_tags.resolve_tag(self.TAGS, 'zzz')

    def test_wrong_attempts_joins_questions_and_attempts(self):
        tag = {'tag_id': 'icc', 'qtags': 'ICC;Change Control'}
        questions = [
            {'question_ref': 's-Q2', 'set_id': 's', 'q_no': '2', 'correct_answer': 'B', 'tags': 'Change Control', 'domain': 'be', 'task_code': 'BE3'},
            {'question_ref': 's-Q10', 'set_id': 's', 'q_no': '10', 'correct_answer': 'C', 'tags': 'Khac;ICC', 'domain': 'be', 'task_code': 'BE3'},
            {'question_ref': 's-Q3', 'set_id': 's', 'q_no': '3', 'correct_answer': 'A', 'tags': 'Khac', 'domain': 'be', 'task_code': 'BE1'}]
        att = lambda ref, rnd, ok: {'question_ref': ref, 'round': str(rnd), 'first_attempt': '1' if rnd == 1 else '0',
                                    'correct': ok, 'answer': 'D', 'date': '2026-12-0%d' % rnd}
        attempts = [att('s-Q10', 1, '0'), att('s-Q2', 1, '1'), att('s-Q2', 2, '0'), att('s-Q3', 1, '0'), att('s-Q10', 2, '0')]
        n, rows = pmp_tags.wrong_attempts(tag, questions, attempts)
        self.assertEqual(n, 2)                      # s-Q3 khong thuoc tag
        self.assertEqual([(r['question_ref'], r['round']) for r in rows],
                         [('s-Q2', '2'), ('s-Q10', '1'), ('s-Q10', '2')])    # xep theo so cau (2 truoc 10), roi luot
        self.assertEqual(rows[0]['correct_answer'], 'B')
        self.assertEqual(rows[0]['task_code'], 'BE3')
        n, rows = pmp_tags.wrong_attempts(tag, questions, attempts, first_only=True)
        self.assertEqual([r['question_ref'] for r in rows], ['s-Q10'])
        self.assertEqual(pmp_tags.wrong_attempts({'qtags': ''}, questions, attempts), (0, []))

    def test_heading(self):
        self.assertEqual(pmp_tags.heading('\n# **ICC: kiem soat** thay doi\n\n## Main'), 'ICC: kiem soat thay doi')
        self.assertEqual(pmp_tags.heading('khong co tieu de'), '')


class TagLogTests(unittest.TestCase):
    """Nhật ký tag_reviews.csv: dòng học lần 1 (grade trống) + các lần ôn, mỗi dòng có next_date."""
    def test_join_learning_reads_learned_columns_from_the_log(self):
        tags = [{'tag_id': 'a'}, {'tag_id': 'b'}, {'tag_id': 'c'}]
        log = [{'tag_id': 'a', 'learned': '1', 'date': '2026-11-22', 'grade': '', 'next_date': ''},
               {'tag_id': 'a', 'learned': '1', 'date': '2026-11-25', 'grade': '2', 'next_date': ''},
               {'tag_id': 'b', 'learned': '1', 'date': 'hom-qua', 'grade': '', 'next_date': ''}]
        out = pmp_tags.join_learning(tags, log)
        self.assertEqual([(x['tag_id'], x['learned'], x['learned_date']) for x in out],
                         [('a', '1', '2026-11-22'), ('b', '1', 'hom-qua'), ('c', '0', '')])
        self.assertNotIn('learned', tags[0])                                  # không sửa dữ liệu vào

    def test_first_learn_rows_are_not_reviews(self):
        self.assertFalse(pmp_tags.is_review_row({'grade': ''}))
        self.assertTrue(all(pmp_tags.is_review_row({'grade': g}) for g in ('0', '1', '2')))
        tags = [{'tag_id': 'a', 'learned': '1', 'learned_date': '2026-11-22'}]
        log = [{'tag_id': 'a', 'date': '2026-11-22', 'grade': '', 'next_date': '2026-11-25'},
               {'tag_id': 'a', 'date': '2026-11-25', 'grade': '2', 'next_date': '2026-12-02'}]
        s = pmp_tags.states_from_rows(tags, log, [7, 14], None)['a']
        self.assertEqual((s['times'], s['n_reviews'], s['due']), (2, 1, D(2026, 12, 2)))

    def test_due_comes_from_the_stored_next_date_of_the_latest_row(self):
        tags = [{'tag_id': 'a', 'learned': '1', 'learned_date': '2026-11-22'}]
        log = [{'tag_id': 'a', 'date': '2026-11-22', 'grade': '', 'next_date': '2026-12-20'}]    # anh dời hạn bằng tay
        self.assertEqual(pmp_tags.states_from_rows(tags, log, [7, 14], None)['a']['due'], D(2026, 12, 20))
        log[0]['next_date'] = ''                                                                 # thiếu thì tính lại
        self.assertEqual(pmp_tags.states_from_rows(tags, log, [7, 14], None)['a']['due'], D(2026, 11, 29))

    def test_restamp_next_dates_replays_every_event(self):
        rows = [{'tag_id': 'a', 'date': '2026-11-25', 'grade': '2', 'next_date': ''},       # ngày học lần 1 = date của dòng grade trống
                {'tag_id': 'a', 'date': '2026-11-22', 'grade': '', 'next_date': ''},
                {'tag_id': 'a', 'date': '2026-12-02', 'grade': '0', 'next_date': ''}]
        pmp_tags.restamp_next_dates(rows, [7, 14], None)
        self.assertEqual([(r['date'], r['next_date']) for r in sorted(rows, key=lambda r: r['date'])],
                         [('2026-11-22', '2026-11-29'), ('2026-11-25', '2026-12-09'), ('2026-12-02', '')])


class TagsCliTests(CliTestCase):
    def setUp(self):
        super(TagsCliTests, self).setUp()
        os.makedirs(os.path.join(self.tmp, 'knowledge'))
        for name in ('pmp_icc.md', 'pmp_cr.md', 'pmp_wbs.md'):
            with open(os.path.join(self.tmp, 'knowledge', name), 'w', encoding='utf-8') as f:
                f.write('# **%s: dinh nghia ngan**\n\nNoi dung\n' % name)
        self.write('tags', pmp.SCHEMAS['tags'], [
            ['icc', 'Integrated Change Control', 'knowledge/pmp_icc.md', 'ICC', 'Integrated Change Control'],
            ['cr', 'Change Request', 'knowledge/pmp_cr.md', '', ''],
            ['wbs', 'WBS', 'knowledge/pmp_wbs.md', '', 'WBS (Cau truc)'],
        ])
        # icc học 01/12 (hạn 02/12), cr học 14/12 (hạn 15/12), wbs chưa học
        self.write('tag_reviews', pmp.SCHEMAS['tag_reviews'], [
            ['icc', '1', '2026-12-01', '', '2026-12-02'],
            ['cr', '1', '2026-12-14', '', '2026-12-15'],
        ])
        self.write('questions', pmp.SCHEMAS['questions'], [
            ['s-Q1', 's', '1', '1', 'A', 'Integrated Change Control', 'be', 'BE3'],
            ['s-Q2', 's', '2', '1', 'A', 'WBS (Cau truc)', 'process', 'PR1']])
        self.write('attempts', pmp.SCHEMAS['attempts'], [
            ['2026-12-10', 's-r1', '1', 's-Q1', '1', 'mcq', 'B', '0', '', '', ''],
            ['2026-12-10', 's-r1', '1', 's-Q2', '1', 'mcq', 'B', '0', '', '', '']])

    def write(self, name, fields, rows):
        with open(self.path(name), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(fields)
            w.writerows(rows)

    def graded(self):
        """Các dòng nhật ký là lần ôn (có grade), bỏ dòng học lần 1."""
        return [r for r in self.rows('tag_reviews') if r['grade']]

    def test_due_lists_overdue_and_unlearned(self):
        code, out, err = self.run_cli('tags', 'due')
        self.assertEqual(code, 0, err)
        self.assertIn('2/3 tag đã học', out)
        self.assertIn('icc — Integrated Change Control   [lần 2 · quá hạn 13 ngày · sai 1/1 câu]', out)
        self.assertIn('cr — Change Request   [lần 2 · hôm nay]', out)
        self.assertIn('Chưa học (1 tag', out)
        self.assertIn('wbs — WBS', out)

    def test_wrong_lists_wrong_questions_of_tag(self):
        self.write('attempts', pmp.SCHEMAS['attempts'], [
            ['2026-12-10', 's-r1', '1', 's-Q1', '1', 'mcq', 'B', '0', 'R5', 'kw', 'why'],
            ['2026-12-12', 's-r2', '2', 's-Q1', '0', 'mcq', 'C', '0', '', '', ''],
            ['2026-12-10', 's-r1', '1', 's-Q2', '1', 'mcq', 'B', '0', '', '', '']])
        before = self.raw('attempts')
        code, out, err = self.run_cli('tags', 'wrong', 'icc')
        self.assertEqual(code, 0, err)
        self.assertIn('icc — Integrated Change Control: 2 lượt sai / 1 câu có tag (1 sai ở lượt đầu, 1 câu sai khác nhau)', out)
        self.assertIn('s-Q1', out)
        self.assertIn('B → A', out)
        self.assertIn('R5', out)
        self.assertIn('chưa ghi', out)
        self.assertNotIn('s-Q2', out)                       # Q2 thuoc tag wbs
        code, out, _ = self.run_cli('tags', 'wrong', 'icc', '--first-only')
        self.assertIn('1 lượt sai (chỉ lượt đầu)', out)
        self.assertNotIn('C → A', out)
        code, out, _ = self.run_cli('tags', 'wrong', 'cr')
        self.assertIn('chưa nối với câu hỏi nào', out)      # cr co qtags trong
        code, out, err = self.run_cli('tags', 'wrong')
        self.assertEqual(code, 1)
        self.assertEqual(self.raw('attempts'), before)      # chi doc

    def test_review_appends_log_row_with_next_date(self):
        code, out, err = self.run_cli('tags', 'review', 'icc', '--grade', '2')
        self.assertEqual(code, 0, err)
        self.assertIn('đã học 2 lần, ôn tiếp 29/12/2026', out)
        self.assertEqual(self.rows('tag_reviews')[-1], {'tag_id': 'icc', 'learned': '1', 'date': '2026-12-15',
                                                          'grade': '2', 'next_date': '2026-12-29'})
        self.assertEqual(len(self.rows('tag_reviews')), 3)                                # học lần 1 của icc, cr và lần ôn mới
        code, out, _ = self.run_cli('tags', 'due')
        self.assertNotIn('icc —', out.split('Chưa học')[0])

    def test_third_review_ends_the_schedule_and_early_reviews_warn(self):
        self.assertEqual(self.run_cli('tags', 'review', 'icc', '--grade', '2', '--date', '2026-12-08')[0], 0)
        code, out, err = self.run_cli('tags', 'review', 'icc', '--grade', '0')       # mới 7 ngày, quy định 14
        self.assertEqual(code, 0, err)
        self.assertIn('ít nhất 14 ngày', out)
        self.assertIn('đã học 3 lần, hết lịch ôn', out)
        self.assertEqual(self.rows('tag_reviews')[-1]['next_date'], '')
        code, out, err = self.run_cli('tags', 'list')
        self.assertIn('[đã học 3 lần · hết lịch · lần cuối: quên', out)

    def test_review_several_tags_and_by_partial_name(self):
        code, out, err = self.run_cli('tags', 'review', 'icc', 'request', '--grade', '0')
        self.assertEqual(code, 0, err)
        self.assertEqual([(r['tag_id'], r['grade']) for r in self.graded()], [('icc', '0'), ('cr', '0')])

    def test_review_refusals_write_nothing(self):
        before = self.raw('tag_reviews')
        for args, text in ((['review', 'wbs', '--grade', '2'], 'chưa học'),
                           (['review', 'icc'], 'Thiếu --grade'),
                           (['review', 'icc', '--grade', '5'], 'không hợp lệ'),
                           (['review', 'icc', '--grade', '2', '--date', '2026-12-31'], 'tương lai'),
                           (['review', 'cr', '--grade', '2', '--date', '2026-12-10'], 'trước ngày học'),
                           (['review', 'nope', '--grade', '2'], 'không có tag nào'),
                           (['review', '--grade', '2'], 'Thiếu mã tag')):
            code, out, err = self.run_cli('tags', *args)
            self.assertEqual(code, 1, args)
            self.assertIn(text, err, args)
        self.assertEqual(self.raw('tag_reviews'), before)

    def test_same_day_review_needs_force(self):
        self.assertEqual(self.run_cli('tags', 'review', 'icc', '--grade', '2')[0], 0)
        code, out, err = self.run_cli('tags', 'review', 'icc', '--grade', '1')
        self.assertEqual(code, 1)
        self.assertIn('đã ôn ngày 2026-12-15', err)
        self.assertEqual(self.run_cli('tags', 'review', 'icc', '--grade', '1', '--force')[0], 0)
        self.assertEqual(len(self.graded()), 2)

    def test_dry_run_writes_nothing(self):
        before_log, before_tags = self.raw('tag_reviews'), self.raw('tags')
        code, out, _ = self.run_cli('tags', 'review', 'icc', '--grade', '2', '--dry-run')
        self.assertEqual(code, 0)
        self.assertIn('[dry-run]', out)
        code, out, _ = self.run_cli('tags', 'learn', 'wbs', '--dry-run')
        self.assertIn('[dry-run] Sẽ ghi học lần 1: wbs', out)
        self.assertEqual((self.raw('tag_reviews'), self.raw('tags')), (before_log, before_tags))

    def test_learn_appends_first_learn_row_and_refuses_twice(self):
        before_tags = self.raw('tags')
        code, out, err = self.run_cli('tags', 'learn', 'wbs')
        self.assertEqual(code, 0, err)
        self.assertIn('ôn đầu tiên 22/12/2026', out)
        self.assertEqual(self.rows('tag_reviews')[-1], {'tag_id': 'wbs', 'learned': '1', 'date': '2026-12-15',
                                                          'grade': '', 'next_date': '2026-12-22'})
        self.assertEqual(self.raw('tags'), before_tags)                 # tags.csv chỉ là danh mục, không bị ghi
        code, out, err = self.run_cli('tags', 'learn', 'wbs')
        self.assertEqual(code, 1)
        self.assertIn('--force', err)

    def test_learn_force_changes_the_date_backs_up_and_restamps(self):
        self.assertEqual(self.run_cli('tags', 'review', 'cr', '--grade', '2', '--date', '2026-12-14')[0], 0)
        code, out, err = self.run_cli('tags', 'learn', 'cr', '--force', '--date', '2026-12-12')
        self.assertEqual(code, 0, err)
        mine = [r for r in self.rows('tag_reviews') if r['tag_id'] == 'cr']
        self.assertEqual([(r['date'], r['grade'], r['next_date']) for r in mine],
                         [('2026-12-12', '', '2026-12-19'), ('2026-12-14', '2', '2026-12-28')])
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', '2026-12-15', 'tag_reviews.csv')))
        code, out, err = self.run_cli('tags', 'learn', 'cr', '--force', '--date', '2026-12-15')      # sau lần ôn đầu: từ chối
        self.assertEqual(code, 1)
        self.assertIn('đã có lần ôn', err)

    def test_quiz_grades_with_patched_input(self):
        answers = iter(['', '2', '', '0'])            # lat icc, cham 2; lat cr, cham 0
        with mock.patch.object(pmp, 'ask', side_effect=lambda prompt: next(answers)):
            code, out, err = self.run_cli('tags', 'quiz')
        self.assertEqual(code, 0, err)
        self.assertIn('pmp_icc.md: dinh nghia ngan', out)
        self.assertEqual([(r['tag_id'], r['grade']) for r in self.graded()], [('icc', '2'), ('cr', '0')])

    def test_quiz_quit_and_skip_and_bad_grade(self):
        before = self.raw('tag_reviews')
        answers = iter(['s', '', 'x', '9', 'q'])      # bo qua icc; lat cr, cham sai 2 lan, roi dung
        with mock.patch.object(pmp, 'ask', side_effect=lambda prompt: next(answers)):
            code, out, err = self.run_cli('tags', 'quiz')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.raw('tag_reviews'), before)

    def test_quiz_stops_cleanly_on_eof(self):
        with mock.patch.object(pmp, 'ask', side_effect=EOFError):
            code, out, err = self.run_cli('tags', 'quiz')
        self.assertEqual(code, 0, err)
        self.assertIn('Đã chấm 0 tag', out)

    def test_stored_next_date_overrides_the_computed_due(self):
        self.write('tag_reviews', pmp.SCHEMAS['tag_reviews'], [
            ['icc', '1', '2026-12-01', '', '2026-12-30']])      # anh dời hạn ôn icc tới 30/12
        code, out, err = self.run_cli('tags', 'list')
        self.assertIn('icc — Integrated Change Control   [lần 2 · ôn 30/12/2026', out)

    def test_dashboard_and_report_use_the_log_without_writing_tags(self):
        before, before_log = self.raw('tags'), self.raw('tag_reviews')
        code, out, err = self.run_cli('dashboard')
        self.assertEqual(code, 0, err)
        with open(os.path.join(self.tmp, 'out', 'dashboard.md'), encoding='utf-8') as f:
            page = f.read()
        self.assertIn('Integrated Change Control', page.split('## Ôn kiến thức (tag)')[1])
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        self.assertIn('[7 Ôn kiến thức theo tag] 2/3 tag đã học', out)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        self.assertEqual(rep['tag_review']['learned'], 2)
        self.assertEqual(rep['tag_review']['reviews_7d'], 0)             # dòng học lần 1 không phải lần ôn
        self.assertEqual((self.raw('tags'), self.raw('tag_reviews')), (before, before_log))

    def test_check_clean_and_finds_problems(self):
        code, out, err = self.run_cli('tags', 'check')
        self.assertEqual(code, 0, out)
        self.assertIn('0 lỗi', out)
        self.write('tags', pmp.SCHEMAS['tags'], [
            ['icc', 'A', 'knowledge/pmp_icc.md', '', 'Khong co'],
            ['icc', 'B', 'knowledge/pmp_missing.md', '', ''],
            ['wbs', 'C', 'knowledge/pmp_wbs.md', '', '']])
        self.write('tag_reviews', pmp.SCHEMAS['tag_reviews'], [
            ['zzz', '1', '2026-12-01', '', ''],
            ['wbs', '1', 'hom-qua', '', ''],
            ['wbs', '1', '2026-12-20', '', 'mai'],
            ['wbs', '1', '2026-12-10', '1', ''],
            ['icc', '1', '2026-12-05', '7', ''],
            ['icc', '0', '2026-11-20', '2', '']])
        code, out, err = self.run_cli('tags', 'check')
        self.assertEqual(code, 1)
        for text in ('ngày "hom-qua"', 'qtags "Khong co"', 'bị trùng', 'pmp_missing.md', 'ở tương lai',
                     '"zzz" không có', 'grade "7"', 'next_date "mai"', 'learned phải là 1',
                     'có 2 dòng học lần 1', 'có lần ôn nhưng chưa có dòng học lần 1',
                     'trước ngày học lần 1 2026-12-20'):
            self.assertIn(text, out)


if __name__ == '__main__':
    unittest.main()
