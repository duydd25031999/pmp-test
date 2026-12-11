"""Test cho pmp_import.py (chuan hoa) va lenh `pmp.py import` (CSV tu nen tang, va --lms tu answer-vN.md),
va lenh `sets check`.

Chay tren thu muc tam; "hom nay" mac dinh 2026-12-15 (xem CliTestCase).

Chay: python -I -m unittest discover -s tests -v
"""
import csv
import io
import json
import os
import re
import sys
import unittest
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp  # noqa: E402
import pmp_import as imp  # noqa: E402
from test_pmp_inputs import CliTestCase, TODAY  # noqa: E402

TASKS = pmp.read_rows(os.path.join(ROOT, 'data', 'eco_tasks.csv'))
VALID = set(t['task_code'] for t in TASKS)
TASK_DOMAIN = dict((t['task_code'], t['domain']) for t in TASKS)
FIELDS = pmp.SCHEMAS['attempts']
TODAY_D = date(2026, 12, 15)


class NormalizeTests(unittest.TestCase):
    def test_norm_key(self):
        self.assertEqual(imp.norm_key('Question ID'), 'question_id')
        self.assertEqual(imp.norm_key(' Đúng/Sai '), 'dung_sai')
        self.assertEqual(imp.norm_key('Time (sec)'), 'time_sec')

    def test_detect_columns_by_alias_and_override(self):
        cm, errs = imp.detect_columns(['Date Taken', 'QID', 'Result', 'Domain', 'Weird'])
        self.assertEqual((cm['date'], cm['question_ref'], cm['correct'], cm['domain']), ('Date Taken', 'QID', 'Result', 'Domain'))
        self.assertNotIn('task_code', cm)
        self.assertEqual(errs, [])
        cm, errs = imp.detect_columns(['Weird', 'Dom'], {'weird': 'correct', 'Dom': 'domain'})
        self.assertEqual((cm['correct'], cm['domain']), ('Weird', 'Dom'))
        cm, errs = imp.detect_columns(['A'], {'Nope': 'correct'})
        self.assertIn('không có cột "Nope"', errs[0])
        cm, errs = imp.detect_columns(['A'], {'A': 'colour'})
        self.assertIn('không phải trường', errs[0])

    def test_parse_correct(self):
        for v in ('1', 'TRUE', 'Correct', 'yes', 'Đúng', 'pass'):
            self.assertEqual(imp.parse_correct(v), 1, v)
        for v in ('0', 'false', 'Incorrect', 'wrong', 'Sai', 'FAIL'):
            self.assertEqual(imp.parse_correct(v), 0, v)
        with self.assertRaises(ValueError):
            imp.parse_correct('maybe')

    def test_parse_date_any(self):
        for raw in ('2026-12-05', '2026-12-05 10:30:00', '05/12/2026', '5-12-2026', '2026/12/5', '05.12.2026'):
            self.assertEqual(imp.parse_date_any(raw, TODAY_D), date(2026, 12, 5), raw)
        self.assertEqual(imp.parse_date_any('03/04/2026', TODAY_D), date(2026, 4, 3))   # ngay truoc, thang sau
        for bad in ('2026-12-16', '31/02/2026', 'yesterday', ''):
            with self.assertRaises(ValueError):
                imp.parse_date_any(bad, TODAY_D)

    def test_parse_domain(self):
        self.assertEqual([imp.parse_domain(v) for v in ('People', 'process', 'Business Environment', 'Business', 'BE', 'Domain 1 - People')],
                         ['people', 'process', 'be', 'be', 'be', 'people'])
        self.assertEqual(imp.parse_domain(''), '')
        with self.assertRaises(ValueError):
            imp.parse_domain('Leadership')

    def test_parse_task_2026_labels(self):
        def pt(v, eco='2026', legacy=None):
            return imp.parse_task(v, VALID, TASK_DOMAIN, legacy or {}, eco)
        self.assertEqual([pt(v) for v in ('PE3', 'pe 3', 'PR10', 'be05')], ['PE3', 'PE3', 'PR10', 'BE5'])
        self.assertEqual([pt(v) for v in ('People Task 3', 'People - Task 8', 'Process: Task 10', 'Business Environment Task 5',
                                          'Process 7', 'BE Task 2')],
                         ['PE3', 'PE8', 'PR10', 'BE5', 'PR7', 'BE2'])
        for bad in ('People Task 9', 'Process Task 11', 'PR11', 'Leadership', 'Task 3'):
            with self.assertRaises(ValueError, msg=bad):
                pt(bad)

    def test_parse_task_legacy_labels_take_precedence_and_eco_2021_needs_them(self):
        legacy = {'people_task_3': 'PE6', '1_3': 'PE6'}
        self.assertEqual(imp.parse_task('People Task 3', VALID, TASK_DOMAIN, legacy, '2026'), 'PE6')  # legacy duoc uu tien
        self.assertEqual(imp.parse_task('1.3', VALID, TASK_DOMAIN, legacy, '2021'), 'PE6')
        with self.assertRaises(ValueError) as cm:
            imp.parse_task('People Task 4', VALID, TASK_DOMAIN, legacy, '2021')   # 2021: khong doan so thu tu
        self.assertIn('legacy_code', str(cm.exception))
        self.assertEqual(imp.parse_task('PR5', VALID, TASK_DOMAIN, {}, '2021'), 'PR5')   # ma cua du an luon dung duoc

    def test_parse_time(self):
        self.assertEqual([imp.parse_time(v) for v in ('75', '1:15', '1m15s', '75s', '1.5', '1 m', '')],
                         [75, 75, 75, 75, 2, 60, ''])
        for bad in ('abc', '4000', '-5'):
            with self.assertRaises(ValueError):
                imp.parse_time(bad)

    def test_small_parsers(self):
        self.assertEqual([imp.parse_conf(v) for v in ('3', '5.0', '')], [3, 5, ''])
        for bad in ('0', '6', 'high'):
            with self.assertRaises(ValueError):
                imp.parse_conf(bad)
        self.assertEqual([imp.parse_changed(v) for v in ('none', 'R2W', 'wrong to right', '')], ['none', 'r2w', 'w2r', ''])
        self.assertEqual([imp.parse_approach(v) for v in ('Predictive', 'Adaptive', 'HYBRID', 'waterfall', '')],
                         ['predictive', 'agile', 'hybrid', 'predictive', ''])
        with self.assertRaises(ValueError):
            imp.parse_approach('chaos')
        self.assertEqual([imp.parse_item_type(v) for v in ('Multiple Choice', 'Multiple Response', 'Hotspot', '')],
                         ['mcq', 'multi', 'hotspot', ''])
        self.assertEqual(imp.parse_recall('MATCH'), 'match')
        with self.assertRaises(ValueError):
            imp.parse_recall('x')

    def test_set_of_ref_prefers_longest_prefix(self):
        self.assertEqual(imp.set_of_ref('domain-people-Q6', ['lms', 'domain-people']), 'domain-people')
        self.assertIsNone(imp.set_of_ref('other-Q1', ['domain-people']))


def env(**over):
    base = {'source': 'study_hall', 'default_date': None, 'today': TODAY_D, 'valid_codes': VALID, 'task_domain': TASK_DOMAIN,
            'legacy': {}, 'eco_version': '2026', 'set_ids': [], 'sessions': set(), 'existing': {}, 'existing_keys': set(),
            'set_type': 'practice', 'mock_id': None}
    base.update(over)
    return base


def conv(rows, colmap=None, **over):
    colmap = colmap or {'date': 'date', 'question_ref': 'ref', 'correct': 'correct', 'task_code': 'task', 'domain': 'domain'}
    return imp.convert_csv(rows, colmap, env(**over), FIELDS)


class ConvertCsvTests(unittest.TestCase):
    def row(self, **kw):
        r = {'date': '2026-12-01', 'ref': 'sh-1', 'correct': '1', 'task': 'PR3', 'domain': ''}
        r.update(kw)
        return r

    def test_basic_row_fills_all_columns(self):
        out, errors, stats = conv([self.row()])
        self.assertEqual(errors, [])
        r = out[0]
        self.assertEqual((r['date'], r['round'], r['first_attempt'], r['correct']), ('2026-12-01', 1, 1, 1))
        self.assertEqual(set(r), set(FIELDS))                      # attempts.csv chi con cac cot cua schema
        self.assertEqual(stats['question_info'][r['question_ref']], {'domain': 'process', 'task_code': 'PR3'})
        self.assertEqual((stats['imported'], stats['duplicates']), (1, 0))

    def test_domain_only_row_is_allowed_and_counted(self):
        out, errors, stats = conv([self.row(task='', domain='People')])
        self.assertEqual(list(stats['question_info'].values()), [{'domain': 'people', 'task_code': ''}])
        self.assertEqual(stats['domain_only'], 1)

    def test_row_without_domain_or_task_is_an_error(self):
        out, errors, stats = conv([self.row(task='', domain='')])
        self.assertEqual(out, [])
        self.assertEqual(errors[0][0], 2)
        self.assertIn('domain hoặc task', errors[0][1])

    def test_conflicting_domain_and_task(self):
        out, errors, _ = conv([self.row(task='PR3', domain='People')])
        self.assertIn('mâu thuẫn', errors[0][1])

    def test_all_errors_of_a_row_are_reported_with_line_numbers(self):
        rows = [self.row(), self.row(ref='x', correct='?', date='2099-01-01', task='ZZ')]
        out, errors, _ = conv(rows)
        self.assertEqual(len(out), 1)
        self.assertEqual(errors[0][0], 3)
        for needle in ('kết quả', 'tương lai', 'task'):
            self.assertIn(needle, errors[0][1])

    def test_missing_date_uses_default_or_errors(self):
        rows = [self.row(date='')]
        self.assertEqual(conv(rows)[1][0][1], 'thiếu ngày (không có cột ngày và không có --date)')
        out, errors, _ = conv(rows, default_date=date(2026, 12, 9))
        self.assertEqual(out[0]['date'], '2026-12-09')

    def test_retake_gets_next_round_and_first_attempt_zero(self):
        rows = [self.row(date='2026-12-01'), self.row(date='2026-12-08', correct='0')]
        out, errors, stats = conv(rows)
        self.assertEqual([(r['round'], r['first_attempt']) for r in out], [(1, 1), (2, 0)])
        self.assertEqual(stats['retakes'], 1)

    def test_existing_attempts_set_the_round(self):
        out, errors, _ = conv([self.row(date='2026-12-08')], existing={'sh-1': [('2026-12-01', 1)]})
        self.assertEqual((out[0]['round'], out[0]['first_attempt']), (2, 0))

    def test_older_than_existing_attempt_is_rejected(self):
        out, errors, _ = conv([self.row(date='2026-11-20')], existing={'sh-1': [('2026-12-01', 1)]})
        self.assertIn('muộn hơn', errors[0][1])

    def test_duplicates_are_skipped_not_counted_as_retakes(self):
        out, errors, stats = conv([self.row(), self.row()], existing_keys=set([('sh-9', '2026-12-01', 1)]))
        self.assertEqual((len(out), stats['duplicates']), (1, 1))
        out, errors, stats = conv([self.row(ref='sh-9')], existing_keys=set([('sh-9', '2026-12-01', 1)]))
        self.assertEqual((out, stats['duplicates']), ([], 1))

    def test_round_column_is_respected(self):
        colmap = {'date': 'date', 'question_ref': 'ref', 'correct': 'correct', 'task_code': 'task', 'round': 'rnd'}
        out, errors, _ = conv([dict(self.row(), rnd='2')], colmap)
        self.assertEqual((out[0]['round'], out[0]['first_attempt']), (2, 0))
        out, errors, _ = conv([dict(self.row(), rnd='0')], colmap)
        self.assertIn('round', errors[0][1])

    def test_generated_refs_are_stable_and_flagged(self):
        a, _, stats = conv([self.row(ref='')])
        b, _, _ = conv([self.row(ref='')])
        self.assertEqual(a[0]['question_ref'], b[0]['question_ref'])
        self.assertTrue(a[0]['question_ref'].startswith('study_hall-'))
        self.assertEqual(stats['generated_refs'], 1)

    def test_reference_with_spaces_is_rejected(self):
        out, errors, _ = conv([self.row(ref='bad ref')])
        self.assertIn('khoảng trắng', errors[0][1])

    def test_set_questions_need_the_matching_session(self):
        rows = [self.row(ref='domain-people-Q1', task='')]
        rows[0]['domain'] = 'people'
        out, errors, _ = conv(rows, set_ids=['domain-people'])
        self.assertIn('review --set domain-people', errors[0][1])
        out, errors, _ = conv(rows, set_ids=['domain-people'], sessions=set([('domain-people', 1)]))
        self.assertEqual((out[0]['session_id'], errors), ('domain-people-r1', []))

    def test_mock_set_type_requires_mock_id(self):
        out, errors, _ = conv([self.row()], set_type='mock')
        self.assertIn('mock', errors[0][1])
        out, errors, _ = conv([self.row()], set_type='mock', mock_id='mock-1')
        self.assertEqual(errors, [])

    def test_optional_columns_are_normalised(self):
        colmap = {'date': 'date', 'question_ref': 'ref', 'correct': 'correct', 'task_code': 'task', 'approach': 'ap',
                  'item_type': 'it', 'time_sec': 't', 'confidence': 'c', 'changed_answer': 'ch', 'recall_pre': 'rp'}
        r = dict(self.row(), ap='Adaptive', it='Multiple Response', t='1:20', c='4', ch='w2r', rp='match')
        out, errors, _ = conv([r], colmap)
        self.assertEqual(errors, [])
        self.assertEqual((out[0]['item_type'], out[0]['time_sec'], out[0]['confidence'],
                          out[0]['changed_answer'], out[0]['recall_pre']), ('multi', 80, 4, 'w2r', 'match'))


QUESTION_MD = """# LMS

- Set: domain-people

## Question 1

- Tags: `Risk Register & Prompt Lists`, `Stakeholder (Bên liên quan)`
- Select: 1

First question text?

- A. Alpha
- B. Beta
- C. Gamma
- D. Delta

## Question 2

- Tags: `Stewardship, Governance & PMBOK 7th Principles`
- Select: 2

Choose 2. Second question
with a second line.

- A. One
- B. Two
- C. Three
- D. Four
- E. Five

## Question 3

- Select: 2

Third question, no tags.

- A. a
- B. b
- C. c
- D. d
- E. e
"""

ANSWER_MD = """# Title

- Set: domain-people
- Round: 1
- Date: 2026-11-10
- Minutes: 95

> ghi chú không phải trường

## Question 1

- Correct Answer: C
- My Answer: C

## Question 2

- Correct Answer: B & D
- My Answer: E

> Nguyên nhân: Bị lừa bởi từ khóa

### Tại sao Đáp án D lại là Đáp án Đúng (Correct Answer)?

Giải thích dài...

- Correct Answer: giả (sau dòng trống nên là lời giải, bị bỏ qua)

## Question 3

- Correct Answer: B, E
- My Answer: A, C
"""


class LmsParsingTests(unittest.TestCase):
    def test_parse_letters(self):
        for raw, want in (('B', ['B']), ('b', ['B']), ('B & D', ['B', 'D']), ('D, B', ['B', 'D']), ('B;D', ['B', 'D']),
                          ('B and D', ['B', 'D']), ('', [])):
            self.assertEqual(imp.parse_letters(raw), want, raw)
        for bad in ('G', 'B, B', 'BD', '1', 'B or D'):
            with self.assertRaises(ValueError, msg=bad):
                imp.parse_letters(bad)

    def test_parse_question_file(self):
        head, qs, errs = imp.parse_question_file(QUESTION_MD)
        self.assertEqual((head, errs), ({'set': 'domain-people'}, []))
        self.assertEqual(sorted(qs), [1, 2, 3])
        self.assertEqual(qs[1]['tags'], ['Risk Register & Prompt Lists', 'Stakeholder (Bên liên quan)'])
        self.assertEqual(qs[2]['tags'], ['Stewardship, Governance & PMBOK 7th Principles'])   # dau phay nam trong tag
        self.assertEqual(qs[3]['tags'], [])
        self.assertEqual((qs[1]['select'], qs[2]['select']), (1, 2))
        self.assertEqual(qs[2]['text'], 'Choose 2. Second question\nwith a second line.')
        self.assertEqual(qs[1]['options'], {'A': 'Alpha', 'B': 'Beta', 'C': 'Gamma', 'D': 'Delta'})
        self.assertEqual(sorted(qs[3]['options']), list('ABCDE'))

    def question_errors(self, body, header='- Set: domain-people\n'):
        qs, errs = imp.parse_question_file('# T\n\n%s\n## Question 1\n\n%s' % (header, body))[1:]
        return qs, [m for _, m in errs]

    def test_question_file_errors_are_reported_with_the_question_number(self):
        good = '- Select: 1\n\nText\n\n- A. a\n- B. b\n'
        self.assertEqual(self.question_errors(good), ({1: {'tags': [], 'select': 1, 'text': 'Text', 'line': 5,
                                                          'options': {'A': 'a', 'B': 'b'}}}, []))
        cases = [
            ('- Tags: `x`\n\nText\n\n- A. a\n- B. b\n', 'Select'),                           # thieu Select
            ('- Tags: [x]\n- Select: 1\n\nText\n\n- A. a\n- B. b\n', 'Tags phải đặt trong dấu'),
            ('- Select: 1\n\nText\n\n- A. a\n- B. b\n\nstray line\n', 'nằm sau các lựa chọn'),
            ('- Select: 1\n\nText\n\n- A. a\n- C. c\n', 'liên tiếp từ A'),
            ('- Select: 5\n\nText\n\n- A. a\n- B. b\n', 'lớn hơn số lựa chọn'),
            ('- Level: 3\n- Select: 1\n\nText\n\n- A. a\n- B. b\n', 'không hợp lệ'),
            ('- Select: 1\n- Select: 2\n\nText\n\n- A. a\n- B. b\n', 'bị lặp'),
            ('- Select: 1\n\nText\n\na. x\nb. y\n', 'ít nhất 2 lựa chọn'),                  # dinh dang cu "a." khong duoc nhan
            ('- Select: 1\n\n- A. a\n- B. b\n', 'không có nội dung'),
        ]
        for body, needle in cases:
            qs, msgs = self.question_errors(body)
            self.assertEqual(qs, {}, body)
            self.assertTrue(msgs and all(m.startswith('câu 1: ') for m in msgs), (body, msgs))
            self.assertIn(needle, ' | '.join(msgs), body)

    def test_question_file_header_and_heading_errors(self):
        errs = [m for _, m in imp.parse_question_file('# T\n\n## Question 1\n\n' + '- Select: 1\n\nT\n\n- A. a\n- B. b\n')[2]]
        self.assertIn('thiếu dòng "- Set', ' '.join(errs))
        _, qs, errs = imp.parse_question_file('- Set: x\n\n## Question 3 (multi)\n\nbody\n\n## Question 4\n\n- Select: 1\n\nT\n\n'
                                              '- A. a\n- B. b\n\n## Question 4\n\n- Select: 1\n\nT\n\n- A. a\n- B. b\n')
        msgs = ' | '.join(m for _, m in errs)
        self.assertIn('## Question N', msgs)
        self.assertIn('câu 4 bị trùng', msgs)
        self.assertEqual(sorted(qs), [4])                                      # khoi hop le dau tien van duoc giu

    def test_parse_answer_file(self):
        head, a, errs = imp.parse_answer_file(ANSWER_MD)
        self.assertEqual(errs, [])
        self.assertEqual(head, {'set': 'domain-people', 'round': 1, 'date': '2026-11-10', 'minutes': 95})
        self.assertEqual([(a[i]['correct'], a[i]['mine'], a[i]['has_notes']) for i in (1, 2, 3)],
                         [(['C'], ['C'], False), (['B', 'D'], ['E'], True), (['B', 'E'], ['A', 'C'], False)])

    def answer_errors(self, text):
        head, a, errs = imp.parse_answer_file(text)
        return head, a, [m for _, m in errs]

    def test_answer_file_errors(self):
        base = '- Set: s\n- Round: 1\n- Date: 2026-11-10\n\n## Question 1\n\n'
        cases = [
            ('- Correct Answer: A\n- My Answer:\n', 'chưa điền My Answer'),
            ('- Correct Answer: A\n', 'thiếu dòng "- My Answer'),
            ('- Correct Answer:\n- My Answer: A\n', 'đáp án đúng đang để trống'),
            ('- Correct Answer: A\n- My Answer: Z\n', 'chỉ nhận chữ A-F'),
            ('- Correct Answer: A\n- My Answer: A\n- My Answer: B\n', 'bị lặp'),
            ('- My Answer: A\n\nlời giải\n', 'thiếu dòng "- Correct Answer'),
        ]
        for body, needle in cases:
            _, a, msgs = self.answer_errors(base + body)
            self.assertEqual(a, {}, body)
            self.assertIn(needle, ' | '.join(msgs), body)
            self.assertTrue(all(m.startswith('câu 1: ') for m in msgs), msgs)

    def test_answer_header_errors(self):
        ok = '- Set: s\n- Round: 1\n- Date: 2026-11-10\n- Minutes:\n\n## Question 1\n\n- Correct Answer: A\n- My Answer: A\n'
        head, a, msgs = self.answer_errors(ok)
        self.assertEqual((msgs, head['minutes'], sorted(a)), ([], None, [1]))        # Minutes de trong = chua biet
        for text, needle in ((ok.replace('- Round: 1\n', ''), 'thiếu dòng "- Round'),
                             (ok.replace('2026-11-10', '2026-13-40'), 'YYYY-MM-DD'),
                             (ok.replace('Round', 'Rond'), 'không hợp lệ ở đầu file'),
                             (ok.replace('- Round: 1', '- Round: 0'), 'số nguyên dương'),
                             (ok.replace('- Date: 2026-11-10', '- Date:'), 'đang để trống')):
            self.assertIn(needle, ' | '.join(self.answer_errors(text)[2]), text)

    def test_tag_key_ignores_vietnamese_suffix(self):
        self.assertEqual(imp.tag_key('Stakeholder (Bên liên quan)'), 'stakeholder')
        self.assertEqual(imp.tag_key('`Risk Register & Prompt Lists`'), 'risk_register_prompt_lists')

    def test_read_tag_map(self):
        m, errs = imp.read_tag_map([{'tag': 'Stakeholder (Bên liên quan)', 'task_code': 'pe4'}, {'tag': 'X', 'task_code': ''},
                                    {'tag': 'Y', 'task_code': 'ZZ9'}], VALID)
        self.assertEqual(m, {'stakeholder': 'PE4'})
        self.assertIn('dòng 4', errs[0])

    def lms(self, tag_map=None, n=3, dom='people', round_no=1, answers=ANSWER_MD):
        s = {'set_id': 'domain-people', 'n_questions': str(n), 'domain_focus': dom}
        qs = imp.parse_question_file(QUESTION_MD)[1]
        an = imp.parse_answer_file(answers)[1]
        return imp.lms_rows(s, qs, an, tag_map or {},
                            {'date': date(2026, 11, 10), 'round': round_no, 'task_domain': TASK_DOMAIN}, FIELDS)

    def test_lms_rows_correct_means_exactly_the_right_set_and_the_pick_is_stored(self):
        rows, errors, stats = self.lms()
        self.assertEqual(errors, [])
        self.assertEqual([r['correct'] for r in rows], [1, 0, 0])               # Q2: chon thieu (E thay vi B,D) cung la sai
        self.assertEqual([r['answer'] for r in rows], ['C', 'E', 'A;C'])
        self.assertEqual([r['item_type'] for r in rows], ['mcq', 'multi', 'multi'])    # theo Select, khong doan tu dap an
        self.assertEqual([r['question_ref'] for r in rows], ['domain-people-Q1', 'domain-people-Q2', 'domain-people-Q3'])
        self.assertEqual({(r['round'], r['first_attempt'], r['session_id'], r['domain'], r['source'], r['set_type'])
                          for r in rows}, {(1, 1, 'domain-people-r1', 'people', 'lms', 'practice')})
        self.assertEqual(stats['wrong'], 2)

    def test_lms_rows_later_round_is_a_review_and_not_a_first_attempt(self):
        rows, errors, _ = self.lms(round_no=2)
        self.assertEqual({(r['round'], r['first_attempt'], r['session_id'], r['set_type']) for r in rows},
                         {(2, 0, 'domain-people-r2', 'review')})

    def test_lms_rows_take_task_from_first_mapped_tag(self):
        rows, errors, stats = self.lms({'stakeholder': 'PE4', 'risk_register_prompt_lists': 'BE5'})
        self.assertEqual([r['task_code'] for r in rows], ['BE5', '', ''])         # Q1: tag dau co anh xa -> BE5
        self.assertEqual(rows[0]['domain'], 'be')                                  # domain theo task, khong theo de
        self.assertEqual((stats['with_task'], stats['tags_without_map']), (1, 1))  # Q2 co tag nhung chua anh xa

    def test_lms_rows_errors(self):
        rows, errors, _ = self.lms(n=5)
        self.assertEqual({e[0] for e in errors}, {4, 5})
        rows, errors, _ = self.lms(n=2)
        self.assertIn('ngoài khoảng', errors[0][1])
        rows, errors, _ = self.lms(dom='mixed')
        self.assertIn('domain_focus', errors[0][1])

    def test_lms_rows_cross_check_answers_against_the_question_file(self):
        for old, new, needle in (('- My Answer: C\n', '- My Answer: E\n', 'không có trong các lựa chọn'),   # Q1 chi co A-D
                                 ('- Correct Answer: C\n', '- Correct Answer: C, D\n', 'yêu cầu chọn 1'),
                                 ('- Correct Answer: B & D\n', '- Correct Answer: B\n', 'yêu cầu chọn 2'),
                                 ('- My Answer: C\n', '- My Answer: A, C\n', 'chỉ cho chọn 1')):
            rows, errors, _ = self.lms(answers=ANSWER_MD.replace(old, new, 1))
            self.assertIn(needle, errors[0][1], (old, new))
            self.assertEqual(len(rows), 2)                                         # cau loi bi bo, cau khac van duoc dung

    def test_key_conflicts_between_rounds(self):
        a1 = imp.parse_answer_file(ANSWER_MD)[1]
        a2 = imp.parse_answer_file(ANSWER_MD.replace('Round: 1', 'Round: 2').replace('Answer: B, E', 'Answer: B, D'))[1]
        self.assertEqual(imp.key_conflicts({1: a1, 2: a2}), [(3, 1, ['B', 'E'], 2, ['B', 'D'])])
        self.assertEqual(imp.key_conflicts({1: a1, 2: a1}), [])
        self.assertEqual(imp.key_conflicts({1: a1}), [])

    def test_answer_template_prefills_keys_and_leaves_my_answer_blank(self):
        keys = dict((q, a['correct']) for q, a in imp.parse_answer_file(ANSWER_MD)[1].items())
        text = imp.answer_template('LMS Domain People', 'domain-people', 2, '2026-12-05', 3, keys)
        head, ans, errs = imp.parse_answer_file(text)
        self.assertEqual(head, {'set': 'domain-people', 'round': 2, 'date': '2026-12-05', 'minutes': None})
        self.assertEqual(ans, {})
        self.assertEqual([m for _, m in errs], ['câu %d: chưa điền My Answer' % q for q in (1, 2, 3)])
        self.assertIn('- Correct Answer: B, D\n- My Answer:\n', text)
        self.assertNotIn(' \n', text)                                              # khong co khoang trang cuoi dong
        blank = imp.parse_answer_file(imp.answer_template('T', 'domain-people', 1, '2026-12-05', 2, {}))[2]
        self.assertEqual(len(blank), 4)                                            # moi cau thieu ca Correct lan My Answer


# ------------------------------------------------------------------------- CLI
class ImportCliCase(CliTestCase):
    def write_csv(self, name, text, encoding='utf-8'):
        path = os.path.join(self.tmp, name)
        with open(path, 'w', encoding=encoding, newline='') as f:
            f.write(text)
        return path

    def attempts(self):
        return self.rows('attempts')


CSV_OK = ('Question ID,Date,Result,Domain,Task,Approach,Time\n'
          'sh-1,2026-12-01,Correct,People,PE3,Agile,1:10\n'
          'sh-2,2026-12-01,Incorrect,Process,PR3,Predictive,95\n'
          'sh-3,02/12/2026,Correct,Business Environment,,Hybrid,60\n')


class ImportCsvTests(ImportCliCase):
    def test_imports_rows_with_autodetected_columns(self):
        path = self.write_csv('sh.csv', CSV_OK)
        code, out, err = self.run_cli('import', path, '--source', 'study_hall')
        self.assertEqual(code, 0, err)
        rows = self.attempts()
        self.assertEqual(len(rows), 3)
        self.assertEqual([(r['question_ref'], r['correct'], r['time_sec']) for r in rows],
                         [('sh-1', '1', '70'), ('sh-2', '0', '95'), ('sh-3', '1', '60')])
        qs = self.rows('questions')                                # domain, task cua cau nam o questions.csv
        self.assertEqual([(r['question_ref'], r['set_id'], r['domain'], r['task_code']) for r in qs],
                         [('sh-1', '', 'people', 'PE3'), ('sh-2', '', 'process', 'PR3'), ('sh-3', '', 'be', '')])
        self.assertEqual(rows[2]['date'], '2026-12-02')
        self.assertTrue(self.raw('attempts.csv').startswith(b'\xef\xbb\xbf'))
        self.assertIn('1 câu chỉ có domain', out)
        self.assertIn('Đã ghi 3 dòng', out)

    def test_reimport_is_idempotent(self):
        path = self.write_csv('sh.csv', CSV_OK)
        self.run_cli('import', path, '--source', 'study_hall')
        before = self.raw('attempts.csv')
        code, out, err = self.run_cli('import', path, '--source', 'study_hall')
        self.assertEqual(code, 0, err)
        self.assertIn('3 dòng trùng', out)
        self.assertEqual(self.raw('attempts.csv'), before)

    def test_all_or_nothing_with_line_numbers(self):
        bad = CSV_OK + 'sh-4,2026-12-01,maybe,People,PE1,,\n'
        path = self.write_csv('bad.csv', bad)
        code, out, err = self.run_cli('import', path, '--source', 'study_hall')
        self.assertEqual(code, 1)
        self.assertIn('dòng 5', err)
        self.assertIn('Không ghi gì', err)
        self.assertFalse(os.path.exists(self.path('attempts.csv')))

    def test_skip_invalid_imports_the_rest(self):
        path = self.write_csv('bad.csv', CSV_OK + 'sh-4,2026-12-01,maybe,People,PE1,,\n')
        code, out, err = self.run_cli('import', path, '--source', 'study_hall', '--skip-invalid')
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.attempts()), 3)
        self.assertIn('đã bỏ qua 1 dòng lỗi', out)

    def test_dry_run_writes_nothing(self):
        path = self.write_csv('sh.csv', CSV_OK)
        code, out, err = self.run_cli('import', path, '--source', 'study_hall', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run] Sẽ ghi 3 dòng', out)
        self.assertFalse(os.path.exists(self.path('attempts.csv')))

    def test_second_file_is_appended_with_backup(self):
        self.run_cli('import', self.write_csv('a.csv', CSV_OK), '--source', 'study_hall')
        more = self.write_csv('b.csv', 'Question ID,Date,Result,Domain\nsh-9,2026-12-03,1,People\n')
        code, out, err = self.run_cli('import', more, '--source', 'study_hall')
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.attempts()), 4)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'attempts.csv')))
        self.assertEqual(self.raw('attempts.csv').count(b'\xef\xbb\xbf'), 1)

    def test_retake_in_a_later_file_becomes_round_two(self):
        self.run_cli('import', self.write_csv('a.csv', CSV_OK), '--source', 'study_hall')
        again = self.write_csv('b.csv', 'Question ID,Date,Result,Domain\nsh-2,2026-12-10,Correct,Process\n')
        self.run_cli('import', again, '--source', 'study_hall')
        r = [x for x in self.attempts() if x['question_ref'] == 'sh-2']
        self.assertEqual([(x['round'], x['first_attempt']) for x in r], [('1', '1'), ('2', '0')])

    def test_semicolon_and_tab_delimiters_and_cp1252(self):
        semi = self.write_csv('s.csv', 'qid;date;result;domain\nq-1;2026-12-01;1;People\n')
        self.assertEqual(self.run_cli('import', semi, '--source', 'x1')[0], 0)
        tab = self.write_csv('t.csv', 'qid\tdate\tresult\tdomain\nq-2\t2026-12-01\t0\tProcess\n')
        self.assertEqual(self.run_cli('import', tab, '--source', 'x1')[0], 0)
        latin = self.write_csv('l.csv', 'qid,date,result,domain,note\nq-3,2026-12-01,1,People,caf\xe9\n', encoding='cp1252')
        code, out, err = self.run_cli('import', latin, '--source', 'x1')
        self.assertEqual(code, 0, err)
        self.assertIn('cp1252', out)
        self.assertEqual([r['question_ref'] for r in self.attempts()], ['q-1', 'q-2', 'q-3'])

    def test_map_argument_for_unknown_headers(self):
        path = self.write_csv('w.csv', 'Item,Day,Verdict,Area\nz-1,2026-12-01,right,People\n')
        code, out, err = self.run_cli('import', path, '--source', 'zz')
        self.assertEqual(code, 1)
        self.assertIn('--map', err)
        self.assertIn('Item, Day, Verdict, Area', err)
        code, out, err = self.run_cli('import', path, '--source', 'zz', '--map', 'Verdict=correct,Area=domain,Day=date,Item=question_ref')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.attempts()[0]['question_ref'], 'z-1')

    def test_argument_errors(self):
        code, out, err = self.run_cli('import')
        self.assertEqual(code, 1)
        self.assertIn('--lms', err)
        path = self.write_csv('sh.csv', CSV_OK)
        code, out, err = self.run_cli('import', path)
        self.assertIn('--source', err)
        code, out, err = self.run_cli('import', path, '--source', 'Bad Name', '--date', '2099-01-01', '--map', 'novalue')
        for needle in ('--source', '--date', '--map'):
            self.assertIn(needle, err)
        code, out, err = self.run_cli('import', os.path.join(self.tmp, 'nope.csv'), '--source', 'x')
        self.assertIn('không thấy file', err)

    def test_default_date_and_future_dates(self):
        path = self.write_csv('nd.csv', 'qid,result,domain\nq-1,1,People\n')
        code, out, err = self.run_cli('import', path, '--source', 'x')
        self.assertEqual(code, 1)
        self.assertIn('thiếu ngày', err)
        code, out, err = self.run_cli('import', path, '--source', 'x', '--date', '2026-12-09')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.attempts()[0]['date'], '2026-12-09')

    def test_eco_2021_labels_use_legacy_code_column(self):
        tasks_path = self.path('eco_tasks.csv')
        rows = pmp.read_rows(tasks_path)
        for r in rows:
            if r['task_code'] == 'PE6':
                r['legacy_code'] = '1.3;People Task 3'
        with open(tasks_path, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['task_code', 'domain', 'title', 'legacy_code'], lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
        path = self.write_csv('old.csv', 'qid,date,result,task\nq-1,2026-12-01,1,1.3\nq-2,2026-12-01,0,People Task 3\n')
        code, out, err = self.run_cli('import', path, '--source', 'old', '--eco', '2021')
        self.assertEqual(code, 0, err)
        self.assertEqual([r['task_code'] for r in self.rows('questions')], ['PE6', 'PE6'])
        unmapped = self.write_csv('old2.csv', 'qid,date,result,task\nq-3,2026-12-01,1,People Task 4\n')
        code, out, err = self.run_cli('import', unmapped, '--source', 'old', '--eco', '2021')
        self.assertEqual(code, 1)
        self.assertIn('legacy_code', err)

    def test_set_questions_need_session_then_link_to_it(self):
        self.run_cli('sets', 'add', '--id', 'domain-people', '--title', 'T', '--source', 'lms', '--n', '80')
        path = self.write_csv('lms.csv', 'qid,date,result,domain\ndomain-people-Q1,2026-12-01,1,People\ndomain-people-Q2,2026-12-01,0,People\n')
        code, out, err = self.run_cli('import', path, '--source', 'lms')
        self.assertEqual(code, 1)
        self.assertIn('review --set domain-people', err)
        self.run_cli('review', '--set', 'domain-people', '--correct', '56', '--date', '2026-12-01')
        code, out, err = self.run_cli('import', path, '--source', 'lms')
        self.assertEqual(code, 0, err)
        self.assertEqual({r['session_id'] for r in self.attempts()}, {'domain-people-r1'})

    def test_imported_data_feeds_report_and_dashboard(self):
        rows = ['qid,date,result,domain,task,approach,confidence']
        for i in range(14):
            rows.append('p-%d,2026-12-01,%d,People,PE3,Agile,4' % (i, 1 if i < 9 else 0))
            rows.append('r-%d,2026-12-02,%d,Process,PR3,Predictive,5' % (i, 1 if i < 10 else 0))
            rows.append('b-%d,2026-12-03,%d,Business Environment,,Hybrid,3' % (i, 1 if i < 12 else 0))
        self.run_cli('import', self.write_csv('big.csv', '\n'.join(rows) + '\n'), '--source', 'study_hall')
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        ri = rep['overview']['ri']
        self.assertEqual(ri['basis'], 'attempts')
        self.assertEqual([ri['by_domain'][d]['n'] for d in ('people', 'process', 'be')], [14, 14, 14])
        self.assertEqual(rep['data_status']['attempts_domain_only'], 14)
        self.assertEqual(rep['progress']['questions']['done'], 42)
        self.assertEqual(rep['calibration']['status'], 'ok')
        self.run_cli('dashboard')
        with open(os.path.join(self.tmp, 'out', 'dashboard.md'), encoding='utf-8') as f:
            self.assertIn('chỉ có domain', f.read())


class ImportLmsTests(ImportCliCase):
    N = 12

    def setUp(self):
        super(ImportLmsTests, self).setUp()
        self.base = os.path.join(self.tmp, 'question-bank', 'domain-people')
        os.makedirs(self.base)
        q = ['# LMS', '', '- Set: domain-people']
        for i in range(1, self.N + 1):
            tag = '`Stakeholder (Bên liên quan)`' if i <= 6 else '`Risk Register & Prompt Lists`'
            q += ['', '## Question %d' % i, '', '- Tags: %s' % tag, '- Select: %d' % (2 if i == 2 else 1), '', 'Text %d' % i,
                  '', '- A. one', '- B. two', '- C. three', '- D. four']
        self.write_file('question.md', '\n'.join(q) + '\n')
        self.write_answer(1)
        self.assertEqual(self.run_cli('sets', 'scan')[0], 0)

    def write_file(self, name, text):
        with open(os.path.join(self.base, name), 'w', encoding='utf-8') as f:
            f.write(text)

    def read_file(self, name):
        with open(os.path.join(self.base, name), encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def key(i):
        return 'B, D' if i == 2 else 'A'

    def write_answer(self, round_no, mine=None, date='2026-12-01', minutes=None, keys=None, extra=''):
        """Ghi answer-v<round>.md. Mac dinh dung het; rieng luot 1 cac cau 4, 8, 12 chon C (sai). mine: {so_cau: 'X'} ghi de."""
        lines = ['# Answers', '', '- Set: domain-people', '- Round: %d' % round_no, '- Date: %s' % date]
        if minutes:
            lines.append('- Minutes: %d' % minutes)
        for i in range(1, self.N + 1):
            key = (keys or {}).get(i, self.key(i))
            if mine is not None and i in mine:
                m = mine[i]
            else:
                m = 'C' if round_no == 1 and i % 4 == 0 else key
            lines += ['', '## Question %d' % i, '', '- Correct Answer: %s' % key, '- My Answer: %s' % m]
            if m != key:
                lines += ['', 'Giải thích...']
        self.write_file('answer-v%d.md' % round_no, '\n'.join(lines) + '\n' + extra)

    def lms(self, *extra):
        return self.run_cli('import', '--lms', 'domain-people', *extra)

    def no_data_written(self):
        for name in ('attempts.csv', 'review_sessions.csv', 'review_schedule.csv'):
            self.assertFalse(os.path.exists(self.path(name)), name)

    def test_imports_first_round_with_answers_session_and_schedule(self):
        self.write_answer(1, minutes=95)
        code, out, err = self.lms()
        self.assertEqual(code, 0, err)
        rows = self.attempts()
        self.assertEqual(len(rows), 12)
        self.assertEqual([r['question_ref'] for r in rows if r['correct'] == '0'],
                         ['domain-people-Q4', 'domain-people-Q8', 'domain-people-Q12'])
        self.assertEqual({(r['source'], r['round'], r['first_attempt'], r['domain'], r['session_id'], r['set_type'], r['date'])
                          for r in rows}, {('lms', '1', '1', 'people', 'domain-people-r1', 'practice', '2026-12-01')})
        self.assertEqual([rows[i]['answer'] for i in (0, 1, 3)], ['A', 'B;D', 'C'])     # dap an da chon duoc luu
        self.assertEqual(rows[1]['item_type'], 'multi')
        s = self.rows('review_sessions')[0]
        self.assertEqual((s['session_id'], s['n_questions'], s['n_correct'], s['date'], s['minutes']),
                         ('domain-people-r1', '12', '9', '2026-12-01', '95'))
        self.assertEqual(len(self.rows('review_schedule')), 1)
        self.assertIn('9 đúng, 3 sai trên 12 câu', out)

    def test_header_date_can_be_overridden_and_a_future_date_is_refused(self):
        self.write_answer(1, date='2027-01-01')
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('tương lai', err)
        self.no_data_written()
        code, out, err = self.lms('--date', '2026-12-02')
        self.assertEqual(code, 0, err)
        self.assertIn('dùng --date', out)
        self.assertEqual({r['date'] for r in self.attempts()}, {'2026-12-02'})

    def test_same_round_is_not_imported_twice_and_rounds_cannot_be_skipped(self):
        self.assertEqual(self.lms()[0], 0)
        code, out, err = self.lms()                                   # luot ke tiep la 2 nhung chua co answer-v2.md
        self.assertEqual(code, 1)
        self.assertIn('answer-v2.md', err)
        self.assertIn('--answer-template', err)
        code, out, err = self.lms('--round', '1')
        self.assertEqual(code, 1)
        self.assertIn('đã có 12 dòng của lượt 1', err)
        code, out, err = self.lms('--round', '3')
        self.assertEqual(code, 1)
        self.assertIn('nhảy cóc', err)
        self.assertEqual(len(self.attempts()), 12)

    def test_uses_existing_session_when_consistent(self):
        self.run_cli('review', '--set', 'domain-people', '--correct', '9', '--n', '12', '--date', '2026-12-01', '--force')
        code, out, err = self.lms()
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.rows('review_sessions')), 1)        # khong tao session thu hai
        self.assertNotIn('đã ghi ngày', out)

    def test_existing_session_with_another_date_only_warns(self):
        self.run_cli('review', '--set', 'domain-people', '--correct', '9', '--n', '12', '--date', '2026-12-02', '--force')
        code, out, err = self.lms()
        self.assertEqual(code, 0, err)
        self.assertIn('đã ghi ngày 02/12/2026', out)
        self.assertEqual({r['date'] for r in self.attempts()}, {'2026-12-01'})

    def test_inconsistent_existing_session_is_refused_unless_forced(self):
        self.run_cli('review', '--set', 'domain-people', '--correct', '7', '--n', '12', '--date', '2026-12-01', '--force')
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('7/12', err)
        self.assertFalse(os.path.exists(self.path('attempts.csv')))
        self.assertEqual(self.lms('--force')[0], 0)

    def test_dry_run_writes_nothing(self):
        code, out, err = self.lms('--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.no_data_written()

    def test_unknown_set_and_missing_files(self):
        code, out, err = self.run_cli('import', '--lms', 'nope')
        self.assertEqual(code, 1)
        self.assertIn('sets scan', err)
        os.remove(os.path.join(self.base, 'answer-v1.md'))
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('--answer-template', err)
        os.remove(os.path.join(self.base, 'question.md'))
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('file đề', err)

    def test_answer_file_problems_are_reported_and_nothing_is_written(self):
        base = self.read_file('answer-v1.md')
        cases = [
            (lambda: self.write_answer(1, mine={3: ''}), 'chưa điền My Answer'),
            (lambda: self.write_answer(1, mine={5: 'E'}), 'không có trong các lựa chọn'),
            (lambda: self.write_file('answer-v1.md', base.replace('Set: domain-people', 'Set: lms-process')), 'lms-process'),
            (lambda: self.write_file('answer-v1.md', base.replace('Round: 1', 'Round: 2')), 'Round: 2'),
            (lambda: self.write_answer(1, extra='\n## Question 13\n\n- Correct Answer: A\n- My Answer: A\n'), 'ngoài khoảng'),
            (lambda: self.write_file('answer-v1.md', base.split('## Question 12')[0]), 'câu 12'),
        ]
        for setup, needle in cases:
            setup()
            code, out, err = self.lms()
            self.assertEqual(code, 1, needle)
            self.assertIn(needle, err)
            self.assertIn('answer-v1.md', err)
            self.no_data_written()

    def test_question_file_problems_stop_the_import(self):
        text = self.read_file('question.md')
        self.write_file('question.md', text.replace('- Select: 1\n', '', 1))
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('question.md', err)
        self.assertIn('Select', err)
        self.no_data_written()

    def test_tag_template_then_update_tasks(self):
        code, out, err = self.lms('--tag-template')
        self.assertEqual(code, 0, err)
        tags = self.rows('tag_map')
        self.assertEqual(sorted(t['tag'] for t in tags), ['Risk Register & Prompt Lists', 'Stakeholder (Bên liên quan)'])
        self.assertTrue(all(t['task_code'] == '' for t in tags))
        self.lms()
        self.assertEqual({r['task_code'] for r in self.attempts()}, {''})
        code, out, err = self.lms('--update-tasks')
        self.assertEqual(code, 1)                          # chua dien task nao
        self.assertIn('task_code', err)
        for t in tags:
            t['task_code'] = 'PE4' if t['tag'].startswith('Stakeholder') else 'BE5'
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['tag', 'task_code'], lineterminator='\n')
            w.writeheader()
            w.writerows(tags)
        code, out, err = self.lms('--update-tasks')
        self.assertEqual(code, 0, err)
        self.assertIn('12 câu', out)
        rows = self.attempts()
        self.assertEqual([(r['task_code'], r['domain']) for r in rows[:1] + rows[-1:]], [('PE4', 'people'), ('BE5', 'be')])
        self.assertEqual(rows[1]['answer'], 'B;D')           # gan task khong lam mat dap an da luu
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'attempts.csv')))
        self.assertIn('Không có câu nào cần cập nhật', self.lms('--update-tasks')[1])

    def test_tag_template_merges_and_keeps_existing_mapping(self):
        self.lms('--tag-template')
        tags = self.rows('tag_map')
        tags[0]['task_code'] = 'PE4'
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['tag', 'task_code'], lineterminator='\n')
            w.writeheader()
            w.writerows(tags)
        code, out, err = self.lms('--tag-template')
        self.assertIn('0 tag mới', out)
        self.assertEqual(self.rows('tag_map')[0]['task_code'], 'PE4')

    def test_import_with_tag_map_present_sets_tasks_immediately(self):
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('tag,task_code\nStakeholder (Bên liên quan),PE4\n')
        self.lms()
        rows = self.attempts()
        self.assertEqual({r['task_code'] for r in rows[:6]}, {'PE4'})
        self.assertEqual({r['task_code'] for r in rows[6:]}, {''})

    def test_invalid_tag_map_is_reported(self):
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('tag,task_code\nStakeholder (Bên liên quan),ZZ9\n')
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('ZZ9', err)

    # ---- luot 2 tro di
    def test_template_for_a_new_set_leaves_the_key_blank(self):
        os.remove(os.path.join(self.base, 'answer-v1.md'))
        code, out, err = self.lms('--answer-template', '--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        head, answers, errs = imp.parse_answer_file(self.read_file('answer-v1.md'))
        self.assertEqual((head['round'], head['date'], answers), (1, '2026-12-01', {}))
        self.assertIn('đáp án đúng đang để trống', ' '.join(m for _, m in errs))
        self.assertIn('điền theo kết quả LMS', out)

    def test_second_round_template_fill_import_and_comparison_with_round_one(self):
        self.assertEqual(self.lms()[0], 0)
        code, out, err = self.lms('--answer-template', '--date', '2026-12-05')
        self.assertEqual(code, 0, err)
        text = self.read_file('answer-v2.md')
        self.assertIn('- Round: 2', text)
        self.assertIn('- Date: 2026-12-05', text)
        self.assertIn('- Correct Answer: B, D\n- My Answer:\n', text)             # dap an dung chep tu answer-v1.md
        self.assertIn('Correct Answer chép từ answer-v1.md', out)
        code, out, err = self.lms('--answer-template')                            # khong ghi de file da co
        self.assertEqual(code, 1)
        self.assertIn('không ghi đè', err)
        code, out, err = self.lms()                                               # mau chua dien khong nhap duoc
        self.assertEqual(code, 1)
        self.assertIn('chưa điền My Answer', err)
        self.assertEqual(len(self.attempts()), 12)

        # Q4 sua dung (A); Q8 van sai va chon lai dung dap an sai cu (C); Q12 van sai nhung doi dap an sai (D)
        self.write_answer(2, mine={4: 'A', 8: 'C', 12: 'D'}, date='2026-12-05', minutes=88)
        code, out, err = self.lms()
        self.assertEqual(code, 0, err)
        r2 = [r for r in self.attempts() if r['round'] == '2']
        self.assertEqual(len(r2), 12)
        self.assertEqual({(r['set_type'], r['first_attempt'], r['session_id'], r['date']) for r in r2},
                         {('review', '0', 'domain-people-r2', '2026-12-05')})        # luot lam lai khong phai lan dau
        by = dict((r['question_ref'], r) for r in r2)
        self.assertEqual([(by['domain-people-Q%d' % q]['answer'], by['domain-people-Q%d' % q]['correct']) for q in (4, 8, 12)],
                         [('A', '1'), ('C', '0'), ('D', '0')])
        self.assertIn('So với lượt 1: sai→đúng 1 câu, đúng→sai 0 câu, vẫn sai 2 câu (chọn lại đúng đáp án sai cũ ở 1 câu).', out)
        sessions = dict((s['session_id'], s) for s in self.rows('review_sessions'))
        self.assertEqual((sessions['domain-people-r2']['n_correct'], sessions['domain-people-r2']['minutes']), ('10', '88'))
        sched = dict((int(r['round']), r) for r in self.rows('review_schedule'))
        self.assertEqual((sched[2]['status'], sched[2]['session_id'], sched[3]['status']), ('done', 'domain-people-r2', 'pending'))
        self.assertEqual(len(self.attempts()), 24)
        # luot 1 van la nguon cua RI: chi dong first_attempt = 1 duoc tinh
        self.assertEqual(sum(1 for r in self.attempts() if r['first_attempt'] == '1'), 12)

    def test_changed_key_between_rounds_is_refused_unless_forced(self):
        self.lms()
        self.write_answer(2, keys={1: 'B'}, mine={1: 'B'}, date='2026-12-05')
        code, out, err = self.lms()
        self.assertEqual(code, 1)
        self.assertIn('câu 1 là A ở answer-v1.md nhưng B ở answer-v2.md', err)
        self.assertEqual(len(self.attempts()), 12)
        self.assertEqual(self.lms('--force')[0], 0)

    # ---- sets check
    def check(self):
        return self.run_cli('sets', 'check')

    def test_check_before_and_after_import(self):
        code, out, err = self.check()
        self.assertEqual(code, 0, err)
        self.assertIn('question.md: 12 câu, đúng mẫu', out)
        self.assertIn('lượt 1, 01/12/2026, 9/12 đúng; chưa nhập vào attempts.csv', out)
        self.lms()
        code, out, err = self.check()
        self.assertEqual(code, 0, err)
        self.assertIn('attempts.csv khớp 12 dòng', out)
        self.assertIn('Không thấy vấn đề nào', out)

    def test_check_detects_an_answer_file_edited_after_import(self):
        self.lms()
        self.write_answer(1, mine={1: 'B'})                           # sua Q1 trong file, attempts.csv van la A
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('khác file ở 1/12 dòng', out)

    def test_check_reports_format_errors_and_set_count_mismatch(self):
        self.write_answer(1, mine={3: ''})
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('chưa điền My Answer', err)
        self.write_answer(1)
        self.write_file('question.md', self.read_file('question.md').split('## Question 12')[0])
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('có 11 câu nhưng sets.csv ghi 12', err)

    def test_check_reports_key_changes_between_rounds(self):
        self.write_answer(2, keys={1: 'B'}, mine={1: 'B'}, date='2026-12-05')
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('câu 1: đáp án đúng là A ở answer-v1.md nhưng B ở answer-v2.md', err)

    def test_check_without_sets(self):
        os.remove(self.path('sets.csv'))
        self.assertIn('sets scan', self.check()[1])


class FileHygieneTests(unittest.TestCase):
    def test_real_question_bank_follows_the_documented_format(self):
        """question.md va answer-v1.md that phai dung mau (mau CU truoc DATABASE.md muc 4.15; chua chuyen) va khop nhau tung cau."""
        folder = os.path.join(ROOT, 'question-bank')
        seen = 0
        for d in sorted(os.listdir(folder)):
            m = re.match(r'^(?:lms-)?domain-(.+)$', d)
            if not m or not os.path.isdir(os.path.join(folder, d)):
                continue
            sid = 'lms-' + m.group(1)
            with io.open(os.path.join(folder, d, 'question.md'), encoding='utf-8') as f:
                qhead, qs, qerrs = imp.parse_question_file(f.read())
            with io.open(os.path.join(folder, d, 'answer-v1.md'), encoding='utf-8') as f:
                ahead, an, aerrs = imp.parse_answer_file(f.read())
            self.assertEqual((qerrs, aerrs), ([], []), d)
            self.assertEqual((qhead['set'], ahead['set'], ahead['round']), (sid, sid, 1), d)
            self.assertEqual((sorted(qs), sorted(an)), (list(range(1, 81)),) * 2, d)
            rows, errors, _ = imp.lms_rows({'set_id': sid, 'n_questions': '80', 'domain_focus': 'people'}, qs, an, {},
                                           {'date': date(2026, 11, 20), 'round': 1, 'task_domain': TASK_DOMAIN}, FIELDS)
            self.assertEqual((errors, len(rows)), ([], 80), d)
            seen += 1
        self.assertEqual(seen, 3)


if __name__ == '__main__':
    unittest.main()
