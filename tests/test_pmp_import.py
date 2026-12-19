"""Test cho pmp_import.py (chuan hoa) va lenh `pmp.py import` (CSV tu nen tang, va --set: mot luot lam bai test
tu file tam answer-v{x}.md, dap an dung o questions.csv), va lenh `sets check`.

Chay tren thu muc tam; "hom nay" mac dinh 2026-12-15 (xem CliTestCase).

Chay: python -I -m unittest discover -s tests -v
"""
import csv
import io
import json
import os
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

    def test_small_parsers(self):
        self.assertEqual([imp.parse_item_type(v) for v in ('Multiple Choice', 'Multiple Response', 'Hotspot', '')],
                         ['mcq', 'multi', 'hotspot', ''])

    def test_set_of_ref_prefers_longest_prefix(self):
        self.assertEqual(imp.set_of_ref('domain-people-Q6', ['lms', 'domain-people']), 'domain-people')
        self.assertIsNone(imp.set_of_ref('other-Q1', ['domain-people']))


def env(**over):
    base = {'source': 'study_hall', 'default_date': None, 'today': TODAY_D, 'valid_codes': VALID, 'task_domain': TASK_DOMAIN,
            'legacy': {}, 'eco_version': '2026', 'set_ids': [], 'sessions': set(), 'existing': {}, 'existing_keys': set()}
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

    def test_optional_columns_are_normalised(self):
        colmap = {'date': 'date', 'question_ref': 'ref', 'correct': 'correct', 'task_code': 'task', 'item_type': 'it'}
        r = dict(self.row(), it='Multiple Response')
        out, errors, _ = conv([r], colmap)
        self.assertEqual(errors, [])
        self.assertEqual(out[0]['item_type'], 'multi')
        for gone in ('time_sec', 'confidence', 'changed_answer', 'recall_pre'):    # cot da bo khoi attempts.csv
            self.assertNotIn(gone, out[0])


QUESTION_MD = """# LMS

## Question 1

First question text?

- A. Alpha
- B. Beta
- C. Gamma
- D. Delta

## Question 2

Choose 2. Second question
with a second line.

- A. One
- B. Two
- C. Three
- D. Four
- E. Five

## Question 3

Third question, no tags.

- A. a
- B. b
- C. c
- D. d
- E. e
"""

WRONG_ANSWER_MD = """# Lời giải lượt 1

> ghi chú không phải trường

## Question 2

> Nguyên nhân: Bị lừa bởi từ khóa

### Tại sao Đáp án D lại là Đáp án Đúng (Correct Answer)?

Giải thích dài...

- Correct Answer: giả (nằm trong lời giải nên không bị coi là metadata)

## Question 3
"""


def qrow(q, select, correct, tags='', domain='people', task='', set_id='domain-people', ref=None):
    """Một dòng questions.csv (DATABASE.md mục 4.16)."""
    return {'question_ref': ref or '%s-Q%d' % (set_id, q), 'set_id': set_id, 'q_no': str(q), 'select_n': select,
            'correct_answer': correct, 'tags': tags, 'domain': domain, 'task_code': task}


QROWS = [qrow(1, '1', 'C', 'Risk Register & Prompt Lists;Stakeholder (Bên liên quan)'),
         qrow(2, '2', 'B;D', 'Stewardship, Governance & PMBOK 7th Principles'),
         qrow(3, '2', 'B;E')]
PICKS = {1: ['C'], 2: ['E'], 3: ['A', 'C']}


class QuestionBankParsingTests(unittest.TestCase):
    """question.md, wrong-answer-v{x}.md và questions.csv theo DATABASE.md mục 4.15-4.16 (#34-#35): Markdown chỉ có
    nội dung; đáp án đúng, số đáp án phải chọn, tag, domain nằm ở questions.csv; đáp án đã chọn đến từ file tạm."""

    def test_parse_letters(self):
        for raw, want in (('B', ['B']), ('b', ['B']), ('B & D', ['B', 'D']), ('D, B', ['B', 'D']), ('B;D', ['B', 'D']),
                          ('B and D', ['B', 'D']), ('', [])):
            self.assertEqual(imp.parse_letters(raw), want, raw)
        for bad in ('G', 'B, B', 'BD', '1', 'B or D'):
            with self.assertRaises(ValueError, msg=bad):
                imp.parse_letters(bad)

    def test_parse_question_file(self):
        qs, errs = imp.parse_question_file(QUESTION_MD)
        self.assertEqual(errs, [])
        self.assertEqual(sorted(qs), [1, 2, 3])
        self.assertEqual(qs[2]['text'], 'Choose 2. Second question\nwith a second line.')
        self.assertEqual(qs[1]['options'], {'A': 'Alpha', 'B': 'Beta', 'C': 'Gamma', 'D': 'Delta'})
        self.assertEqual(sorted(qs[3]['options']), list('ABCDE'))
        self.assertEqual([qs[q]['line'] for q in (1, 2, 3)], [3, 12, 23])
        for q in qs.values():
            self.assertEqual(sorted(q), ['line', 'options', 'text'])            # không còn tags/select trong Markdown

    def question_errors(self, body, header=''):
        qs, errs = imp.parse_question_file('# T\n\n%s## Question 1\n\n%s' % (header, body))
        return qs, [m for _, m in errs]

    def test_question_file_errors_are_reported_with_the_question_number(self):
        good = 'Text\n\n- A. a\n- B. b\n'
        self.assertEqual(self.question_errors(good), ({1: {'text': 'Text', 'line': 3, 'options': {'A': 'a', 'B': 'b'}}}, []))
        cases = [
            ('- Tags: `x`\n\nText\n\n- A. a\n- B. b\n', 'dòng "Tags" là metadata'),          # tag ở questions.csv
            ('- Select: 1\n\nText\n\n- A. a\n- B. b\n', 'dòng "Select" là metadata'),        # select_n ở questions.csv
            ('Text\n\n- A. a\n- B. b\n- Correct Answer: B\n', 'dòng "Correct Answer" là metadata'),
            ('Text\n\n- A. a\n- B. b\n\nstray line\n', 'nằm sau các lựa chọn'),
            ('Text\n\n- A. a\n- C. c\n', 'liên tiếp từ A'),
            ('Text\n\na. x\nb. y\n', 'ít nhất 2 lựa chọn'),                                  # định dạng cũ "a." không được nhận
            ('- A. a\n- B. b\n', 'không có nội dung'),
        ]
        for body, needle in cases:
            qs, msgs = self.question_errors(body)
            self.assertEqual(qs, {}, body)
            self.assertTrue(msgs and all(m.startswith('câu 1: ') for m in msgs), (body, msgs))
            self.assertIn(needle, ' | '.join(msgs), body)

    def test_question_file_header_and_heading_errors(self):
        qs, errs = imp.parse_question_file('- Set: domain-people\n\n## Question 3 (multi)\n\nbody\n\n## Question 4\n\nT\n\n'
                                           '- A. a\n- B. b\n\n## Question 4\n\nT\n\n- A. a\n- B. b\n')
        msgs = ' | '.join(m for _, m in errs)
        self.assertIn('dòng "Set" là metadata', msgs)                          # tên bài test là tên thư mục
        self.assertIn('## Question N', msgs)
        self.assertIn('câu 4 bị trùng', msgs)
        self.assertEqual(errs[0][0], 1)                                         # lỗi sắp theo số dòng
        self.assertEqual(sorted(qs), [4])                                      # khối hợp lệ đầu tiên vẫn được giữ

    def test_parse_wrong_answer_file(self):
        a, errs = imp.parse_answer_file(WRONG_ANSWER_MD)
        self.assertEqual(errs, [])
        self.assertEqual(a, {2: {'line': 5, 'has_notes': True}, 3: {'line': 15, 'has_notes': False}})

    def test_wrong_answer_file_rejects_old_metadata_lines(self):
        cases = [
            ('- Set: s\n- Round: 1\n- Date: 2026-11-10\n\n## Question 1\n\nGiải thích\n',
             ['dòng "Set" là metadata', 'dòng "Round" là metadata', 'dòng "Date" là metadata']),
            ('## Question 1\n\n- Correct Answer: A\n- My Answer: B\n\nGiải thích\n',
             ['câu 1: dòng "Correct Answer" là metadata', 'câu 1: dòng "My Answer" là metadata']),
        ]
        for text, needles in cases:
            msgs = ' | '.join(m for _, m in imp.parse_answer_file(text)[1])
            for needle in needles:
                self.assertIn(needle, msgs, text)

    def test_tag_key_ignores_vietnamese_suffix(self):
        self.assertEqual(imp.tag_key('Stakeholder (Bên liên quan)'), 'stakeholder')
        self.assertEqual(imp.tag_key('`Risk Register & Prompt Lists`'), 'risk_register_prompt_lists')

    def test_read_tag_map(self):
        m, errs = imp.read_tag_map([{'tag': 'Stakeholder (Bên liên quan)', 'task_code': 'pe4'}, {'tag': 'X', 'task_code': ''},
                                    {'tag': 'Y', 'task_code': 'ZZ9'}], VALID)
        self.assertEqual(m, {'stakeholder': 'PE4'})
        self.assertIn('dòng 4', errs[0])

    def test_read_questions(self):
        qmeta, errs = imp.read_questions(QROWS + [qrow(1, '1', 'A', set_id='other')], 'domain-people', VALID)
        self.assertEqual(errs, [])
        self.assertEqual(sorted(qmeta), [1, 2, 3])                              # dòng của bài test khác bị bỏ
        self.assertEqual((qmeta[1]['select'], qmeta[1]['correct'], qmeta[1]['tags']),
                         (1, ['C'], ['Risk Register & Prompt Lists', 'Stakeholder (Bên liên quan)']))
        self.assertEqual(qmeta[2]['tags'], ['Stewardship, Governance & PMBOK 7th Principles'])   # dấu phẩy nằm trong tag
        self.assertEqual((qmeta[2]['correct'], qmeta[3]['tags'], qmeta[3]['domain']), (['B', 'D'], [], 'people'))
        blank, errs = imp.read_questions([qrow(1, '', '')], 'domain-people', VALID)
        self.assertEqual((blank[1]['select'], blank[1]['correct'], errs), (None, [], []))   # chưa điền: check_bank báo

    def test_read_questions_errors(self):
        rows = [qrow(1, '0', 'C'), qrow(2, '1', 'G'), qrow(3, '1', 'A', domain='leadership'), qrow(4, '1', 'A', task='ZZ9'),
                qrow(5, '1', 'A', ref='domain-people-Q9'), qrow(1, '1', 'A'), dict(qrow(6, '1', 'A'), q_no='x')]
        _, errs = imp.read_questions(rows, 'domain-people', VALID)
        msgs = ' | '.join(errs)
        for needle in ('dòng 2: select_n "0"', 'dòng 3: correct_answer', 'dòng 4: domain "leadership"', 'dòng 5: mã task "ZZ9"',
                       'dòng 6: question_ref phải là domain-people-Q5', 'dòng 7: câu 1 bị trùng', 'dòng 8: q_no "x"'):
            self.assertIn(needle, msgs)

    def test_check_bank_cross_checks_question_md_with_questions_csv(self):
        mdq = imp.parse_question_file(QUESTION_MD)[0]

        def errs(rows, n='3'):
            qmeta = imp.read_questions(rows, 'domain-people', VALID)[0]
            return ' | '.join(m for _, m in imp.check_bank({'set_id': 'domain-people', 'n_questions': n}, qmeta, mdq))
        self.assertEqual(errs(QROWS), '')
        self.assertIn('question.md có 3 câu nhưng sets.csv ghi 4', errs(QROWS, n='4'))
        self.assertIn('questions.csv thiếu 1 câu có trong question.md (3)', errs(QROWS[:2]))
        self.assertIn('questions.csv có 1 câu không có trong question.md (4)', errs(QROWS + [qrow(4, '1', 'A')]))
        for row, needle in ((qrow(1, '', 'C'), 'câu 1: chưa điền select_n'),
                            (qrow(1, '1', ''), 'câu 1: chưa điền correct_answer'),
                            (qrow(1, '1', 'E'), 'câu 1: correct_answer E không có trong các lựa chọn'),   # câu 1 chỉ có A-D
                            (qrow(1, '1', 'B;C'), 'câu 1: select_n là 1 nhưng correct_answer có 2 đáp án')):
            self.assertIn(needle, errs([row] + QROWS[1:]))

    def test_parse_answers_csv(self):
        picks, errs = imp.parse_answers_csv('q_no,answer\n1,c\n2,"B, D"\n3,E;B\n')
        self.assertEqual((picks, errs), ({1: ['C'], 2: ['B', 'D'], 3: ['B', 'E']}, []))
        picks, errs = imp.parse_answers_csv('q_no,answer\n1,\nx,A\n2,Z\n2,A\n2,B\n')
        self.assertEqual(picks, {2: ['A']})
        self.assertEqual([line for line, _ in errs], [2, 3, 4, 6])               # chưa điền, q_no sai, chữ sai, lặp
        self.assertIn('bị lặp', errs[-1][1])
        self.assertIn('q_no,answer', imp.parse_answers_csv('qno,ans\n1,A\n')[1][0][1])

    def rows_for(self, picks=None, n=3, round_no=1, tag_map=None, qrows=None):
        s = {'set_id': 'domain-people', 'n_questions': str(n), 'source': 'lms'}
        mdq = imp.parse_question_file(QUESTION_MD)[0]
        qmeta = imp.read_questions(qrows or QROWS, 'domain-people', VALID)[0]
        return imp.answer_rows(s, qmeta, mdq, PICKS if picks is None else picks, tag_map or {},
                               {'date': date(2026, 11, 10), 'round': round_no, 'task_domain': TASK_DOMAIN}, FIELDS)

    def test_answer_rows_correct_means_exactly_the_right_set_and_the_pick_is_stored(self):
        rows, errors, stats = self.rows_for()
        self.assertEqual(errors, [])
        self.assertEqual([r['correct'] for r in rows], [1, 0, 0])               # Q2: chọn E thay vì B, D là sai
        self.assertEqual([r['answer'] for r in rows], ['C', 'E', 'A;C'])
        self.assertEqual([r['item_type'] for r in rows], ['mcq', 'multi', 'multi'])    # theo select_n, không đoán từ đáp án
        self.assertEqual([r['question_ref'] for r in rows], ['domain-people-Q1', 'domain-people-Q2', 'domain-people-Q3'])
        self.assertEqual({(r['round'], r['first_attempt'], r['session_id'], r['date']) for r in rows},
                         {(1, 1, 'domain-people-r1', '2026-11-10')})
        self.assertEqual(stats['wrong'], 2)
        rows = self.rows_for(picks={1: ['C'], 2: ['B'], 3: ['B', 'E']})[0]
        self.assertEqual([r['correct'] for r in rows], [1, 0, 1])               # Q2 chọn thiếu (chỉ B) là sai

    def test_answer_rows_later_round_is_a_review_and_not_a_first_attempt(self):
        rows, errors, _ = self.rows_for(round_no=2)
        self.assertEqual({(r['round'], r['first_attempt'], r['session_id']) for r in rows}, {(2, 0, 'domain-people-r2')})

    def test_answer_rows_take_task_from_first_mapped_tag(self):
        rows, errors, stats = self.rows_for(tag_map={'stakeholder': 'PE4', 'risk_register_prompt_lists': 'BE5'})
        self.assertEqual(errors, [])
        self.assertEqual((stats['with_task'], stats['tags_without_map']), (1, 1))  # Q1: tag đầu có ánh xạ; Q2 có tag chưa ánh xạ
        # câu chưa có domain trong questions.csv: domain theo task của tag (DATABASE.md mục 4.15), không có thì báo lỗi
        no_dom = [qrow(1, '1', 'C', 'Stakeholder (Bên liên quan)', domain='')] + QROWS[1:]
        self.assertEqual(self.rows_for(qrows=no_dom, tag_map={'stakeholder': 'PE4'})[1], [])
        errors = self.rows_for(qrows=no_dom)[1]
        self.assertEqual(errors[0][0], 1)
        self.assertIn('chưa có domain hoặc task_code', errors[0][1])

    def test_answer_rows_errors(self):
        rows, errors, _ = self.rows_for(n=5)
        self.assertEqual({e[0] for e in errors}, {4, 5})                         # sets.csv ghi 5 câu nhưng đề chỉ có 3
        rows, errors, _ = self.rows_for(n=2)
        self.assertIn('ngoài khoảng', errors[0][1])
        rows, errors, _ = self.rows_for(picks={1: ['C'], 2: ['B', 'D']})
        self.assertEqual(errors, [(3, 'câu 3 không có đáp án đã chọn trong file đáp án')])
        rows, errors, _ = self.rows_for(qrows=[qrow(1, '', '')] + QROWS[1:])
        self.assertIn('chưa điền select_n hoặc correct_answer', errors[0][1])

    def test_answer_rows_cross_check_picks_against_the_question_file(self):
        for pick, needle in ((['E'], 'không có trong các lựa chọn'),             # câu 1 chỉ có A-D
                             (['A', 'C'], 'chỉ cho chọn 1')):
            picks = dict(PICKS)
            picks[1] = pick
            rows, errors, _ = self.rows_for(picks=picks)
            self.assertIn(needle, errors[0][1], pick)
            self.assertEqual(len(rows), 2)                                       # câu lỗi bị bỏ, câu khác vẫn được dựng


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
        self.assertEqual([(r['question_ref'], r['correct']) for r in rows],
                         [('sh-1', '1'), ('sh-2', '0'), ('sh-3', '1')])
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
        self.assertIn('--set', err)                       # DATABASE.md #36: `import --lms` đổi thành `--set`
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
        rows = ['qid,date,result,domain,task']
        for i in range(14):
            rows.append('p-%d,2026-12-01,%d,People,PE3' % (i, 1 if i < 9 else 0))
            rows.append('r-%d,2026-12-02,%d,Process,PR3' % (i, 1 if i < 10 else 0))
            rows.append('b-%d,2026-12-03,%d,Business Environment,' % (i, 1 if i < 12 else 0))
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
        self.assertNotIn('calibration', rep)         # đã chuyển sang BACKLOG.md
        self.run_cli('dashboard')
        with open(os.path.join(self.tmp, 'out', 'dashboard.md'), encoding='utf-8') as f:
            self.assertIn('chỉ có domain', f.read())


class ImportSetTests(ImportCliCase):
    """`import --set <bài test>` (DATABASE.md #36, thay cho `import --lms`) và `sets check`: đáp án đúng, số đáp án
    phải chọn, tag và domain lấy từ questions.csv; đáp án đã chọn từ file tạm question-bank/<bài test>/answer-v<lượt>.md."""
    N = 12

    def setUp(self):
        super(ImportSetTests, self).setUp()
        self.base = os.path.join(self.tmp, 'question-bank', 'domain-people')
        os.makedirs(self.base)
        q = ['# LMS']
        for i in range(1, self.N + 1):
            q += ['', '## Question %d' % i, '', 'Text %d' % i, '', '- A. one', '- B. two', '- C. three', '- D. four']
        self.write_file('question.md', '\n'.join(q) + '\n')
        self.assertEqual(self.run_cli('sets', 'scan')[0], 0)
        self.fill_questions()
        self.write_sheet(1)

    def write_file(self, name, text):
        with open(os.path.join(self.base, name), 'w', encoding='utf-8') as f:
            f.write(text)

    def read_file(self, name):
        with open(os.path.join(self.base, name), encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def key(i):
        return 'B;D' if i == 2 else 'A'

    def fill_questions(self, over=None):
        """Điền questions.csv: câu 2 chọn 2 (B;D), các câu khác chọn 1 (A); domain people; tag Stakeholder cho câu 1-6,
        Risk cho câu 7-12. over: {số câu: {trường: giá trị}} ghi đè."""
        rows = self.rows('questions')
        for r in rows:
            i = int(r['q_no'])
            r.update({'select_n': '2' if i == 2 else '1', 'correct_answer': self.key(i), 'domain': 'people',
                      'tags': 'Stakeholder (Bên liên quan)' if i <= 6 else 'Risk Register & Prompt Lists'})
            r.update((over or {}).get(i, {}))
        with open(self.path('questions.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=pmp.SCHEMAS['questions'], lineterminator='\n')
            w.writeheader()
            w.writerows(rows)

    def sheet(self, round_no):
        return os.path.join(self.base, 'answer-v%d.md' % round_no)

    def write_sheet(self, round_no, mine=None, extra=''):
        """Ghi file tạm answer-v<lượt>.md. Mặc định đúng hết; riêng lượt 1 các câu 4, 8, 12 chọn C (sai).
        mine: {số câu: 'X'} ghi đè ('' = chưa điền, None = bỏ hẳn câu đó khỏi file)."""
        parts = []
        for i in range(1, self.N + 1):
            m = (mine or {}).get(i, 'C' if round_no == 1 and i % 4 == 0 else self.key(i))
            if m is not None:
                parts.append('## Question %d\n\n- My Answer: %s\n' % (i, m))
        self.write_file('answer-v%d.md' % round_no, '\n'.join(parts) + extra)

    def imp_set(self, *extra):
        return self.run_cli('import', '--set', 'domain-people', *extra)

    def no_data_written(self):
        for name in ('attempts.csv', 'review_sessions.csv', 'review_schedule.csv'):
            self.assertFalse(os.path.exists(self.path(name)), name)

    def test_imports_first_round_with_answers_session_and_schedule(self):
        code, out, err = self.imp_set('--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        rows = self.attempts()
        self.assertEqual(len(rows), 12)
        self.assertEqual([r['question_ref'] for r in rows if r['correct'] == '0'],
                         ['domain-people-Q4', 'domain-people-Q8', 'domain-people-Q12'])
        self.assertEqual({(r['round'], r['first_attempt'], r['session_id'], r['date']) for r in rows},
                         {('1', '1', 'domain-people-r1', '2026-12-01')})
        self.assertEqual([rows[i]['answer'] for i in (0, 1, 3)], ['A', 'B;D', 'C'])     # đáp án đã chọn được lưu
        self.assertEqual(rows[1]['item_type'], 'multi')                                # theo select_n của questions.csv
        with open(self.path('attempts'), encoding='utf-8-sig') as f:
            self.assertEqual(f.readline().strip(), ','.join(FIELDS))                   # domain, task nằm ở questions.csv
        s = self.rows('review_sessions')[0]
        self.assertEqual((s['session_id'], s['n_questions'], s['n_correct'], s['date'], s['scope']),
                         ('domain-people-r1', '12', '9', '2026-12-01', 'full'))
        self.assertEqual(len(self.rows('review_schedule')), 1)
        self.assertIn('9 đúng, 3 sai trên 12 câu', out)
        self.assertFalse(os.path.exists(self.sheet(1)))                                # file tạm đã chuyển vào data/backup/

    def test_date_defaults_to_today_and_a_future_date_is_refused(self):
        code, out, err = self.imp_set('--date', '2027-01-01')
        self.assertEqual(code, 1)
        self.assertIn('tương lai', err)
        self.no_data_written()
        code, out, err = self.imp_set()
        self.assertEqual(code, 0, err)
        self.assertEqual({r['date'] for r in self.attempts()}, {TODAY})
        self.assertEqual(self.rows('review_sessions')[0]['date'], TODAY)

    def test_same_round_is_not_imported_twice_and_rounds_cannot_be_skipped(self):
        self.assertEqual(self.imp_set('--date', '2026-12-01')[0], 0)
        code, out, err = self.imp_set()                               # lượt kế tiếp là 2 nhưng chưa có answer-v2.md
        self.assertEqual(code, 1)
        self.assertIn('answer-v2.md', err)
        self.assertIn('--answer-template', err)
        code, out, err = self.imp_set('--round', '1')
        self.assertEqual(code, 1)
        self.assertIn('đã có 12 dòng của lượt 1', err)
        code, out, err = self.imp_set('--round', '3')
        self.assertEqual(code, 1)
        self.assertIn('nhảy cóc', err)
        self.assertEqual(len(self.attempts()), 12)

    def test_uses_existing_session_when_consistent(self):
        self.run_cli('review', '--set', 'domain-people', '--correct', '9', '--n', '12', '--date', '2026-12-01', '--force')
        code, out, err = self.imp_set('--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.rows('review_sessions')), 1)        # không tạo session thứ hai
        self.assertNotIn('đã ghi ngày', out)

    def test_existing_session_with_another_date_only_warns(self):
        self.run_cli('review', '--set', 'domain-people', '--correct', '9', '--n', '12', '--date', '2026-12-02', '--force')
        code, out, err = self.imp_set('--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        self.assertIn('đã ghi ngày 02/12/2026', out)
        self.assertEqual({r['date'] for r in self.attempts()}, {'2026-12-01'})

    def test_inconsistent_existing_session_is_refused_unless_forced(self):
        self.run_cli('review', '--set', 'domain-people', '--correct', '7', '--n', '12', '--date', '2026-12-01', '--force')
        code, out, err = self.imp_set('--date', '2026-12-01')
        self.assertEqual(code, 1)
        self.assertIn('7/12', err)
        self.assertFalse(os.path.exists(self.path('attempts.csv')))
        self.assertEqual(self.imp_set('--date', '2026-12-01', '--force')[0], 0)

    def test_dry_run_writes_nothing(self):
        code, out, err = self.imp_set('--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.no_data_written()
        self.assertTrue(os.path.isfile(self.sheet(1)))

    def test_unknown_set_and_missing_files(self):
        code, out, err = self.run_cli('import', '--set', 'nope')
        self.assertEqual(code, 1)
        self.assertIn('sets scan', err)
        os.remove(self.sheet(1))
        code, out, err = self.imp_set()
        self.assertEqual(code, 1)
        self.assertIn('--answer-template', err)
        os.remove(os.path.join(self.base, 'question.md'))
        code, out, err = self.imp_set()
        self.assertEqual(code, 1)
        self.assertIn('file đề', err)

    def test_answer_file_problems_are_reported_and_nothing_is_written(self):
        cases = [
            ({3: ''}, '', 'câu 3: chưa điền đáp án'),
            ({5: 'E'}, '', 'không có trong các lựa chọn'),
            ({1: 'A, B'}, '', 'chỉ cho chọn 1'),
            ({12: None}, '', 'câu 12'),
            (None, '\n## Question 13\n\n- My Answer: A\n', 'ngoài khoảng'),
        ]
        for mine, extra, needle in cases:
            self.write_sheet(1, mine=mine, extra=extra)
            code, out, err = self.imp_set()
            self.assertEqual(code, 1, needle)
            self.assertIn(needle, err)
            self.assertIn('answer-v1.md', err)
            self.no_data_written()
            self.assertTrue(os.path.isfile(self.sheet(1)))                # file tạm giữ nguyên để sửa

    def test_question_bank_problems_stop_the_import(self):
        text = self.read_file('question.md')
        self.write_file('question.md', text.replace('Text 3\n', '- Select: 1\n\nText 3\n', 1))
        code, out, err = self.imp_set()
        self.assertEqual(code, 1)
        self.assertIn('question-bank/domain-people/question.md', err)
        self.assertIn('dòng "Select" là metadata', err)
        self.no_data_written()
        self.write_file('question.md', text)
        self.fill_questions({3: {'select_n': ''}})
        code, out, err = self.imp_set()
        self.assertEqual(code, 1)
        self.assertIn('câu 3: chưa điền select_n trong questions.csv', err)
        self.no_data_written()

    def test_tag_template_then_update_tasks(self):
        code, out, err = self.imp_set('--tag-template')
        self.assertEqual(code, 0, err)
        tags = self.rows('tag_map')
        self.assertEqual(sorted(t['tag'] for t in tags), ['Risk Register & Prompt Lists', 'Stakeholder (Bên liên quan)'])
        self.assertTrue(all(t['task_code'] == '' for t in tags))
        self.assertEqual(self.imp_set('--date', '2026-12-01')[0], 0)
        self.assertEqual({r['task_code'] for r in self.rows('questions')}, {''})
        code, out, err = self.imp_set('--update-tasks')
        self.assertEqual(code, 1)                          # chưa điền task nào
        self.assertIn('task_code', err)
        for t in tags:
            t['task_code'] = 'PE4' if t['tag'].startswith('Stakeholder') else 'BE5'
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['tag', 'task_code'], lineterminator='\n')
            w.writeheader()
            w.writerows(tags)
        code, out, err = self.imp_set('--update-tasks')
        self.assertEqual(code, 0, err)
        self.assertIn('12 câu', out)
        qs = dict((r['q_no'], r) for r in self.rows('questions'))           # task của câu nằm ở questions.csv
        self.assertEqual([(qs[q]['task_code'], qs[q]['domain']) for q in ('1', '12')], [('PE4', 'people'), ('BE5', 'be')])
        self.assertEqual(self.attempts()[1]['answer'], 'B;D')                # gán task không đụng attempts.csv
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'questions.csv')))
        self.assertIn('Không có câu nào cần cập nhật', self.imp_set('--update-tasks')[1])

    def test_tag_template_merges_and_keeps_existing_mapping(self):
        self.imp_set('--tag-template')
        tags = self.rows('tag_map')
        tags[0]['task_code'] = 'PE4'
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['tag', 'task_code'], lineterminator='\n')
            w.writeheader()
            w.writerows(tags)
        code, out, err = self.imp_set('--tag-template')
        self.assertIn('0 tag mới', out)
        self.assertEqual(self.rows('tag_map')[0]['task_code'], 'PE4')

    def test_import_with_tag_map_present_writes_tasks_to_questions_and_feeds_the_heatmap(self):
        """DATABASE.md mục 4.15: `task_code` lấy từ questions.task_code, nếu trống thì từ tag đầu tiên có trong tag_map.csv.
        attempts.csv không có cột task_code và `report` chỉ đọc questions.csv, nên `import --set` ghi task (và domain của
        task) vào questions.csv ngay lúc nhập (anh chọn 19/12/2026), không phải chờ `--update-tasks`. Câu đã có
        task_code thì giữ nguyên."""
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('tag,task_code\nStakeholder (Bên liên quan),PE4\n')
        self.fill_questions({1: {'task_code': 'PE2'}})
        before = self.rows('questions')
        code, out, err = self.imp_set('--date', '2026-12-01', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run] Sẽ ghi task theo data/tag_map.csv cho 5 câu', out)
        self.assertEqual(self.rows('questions'), before)                    # dry-run không ghi questions.csv
        self.no_data_written()

        code, out, err = self.imp_set('--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        self.assertIn('Đã ghi task theo data/tag_map.csv cho 5 câu chưa có task_code', out)
        qs = dict((int(r['q_no']), r) for r in self.rows('questions'))
        self.assertEqual([(qs[q]['task_code'], qs[q]['domain']) for q in range(1, 13)],
                         [('PE2', 'people')] + [('PE4', 'people')] * 5 + [('', 'people')] * 6)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'questions.csv')))
        self.assertIn('6 câu có tag nhưng chưa gán task', out)               # tag Risk chưa có trong tag_map
        self.assertEqual(self.run_cli('sets', 'check')[0], 0)                # questions.csv vẫn khớp attempts.csv

        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            heat = dict((t['task_code'], t) for t in json.load(f)['heatmap']['tasks'])
        self.assertEqual([heat[t]['n_all'] for t in ('PE2', 'PE4', 'BE5')], [1, 5, 0])
        self.assertIn('Không có câu nào cần cập nhật', self.imp_set('--update-tasks')[1])

    def test_invalid_tag_map_is_reported(self):
        with open(self.path('tag_map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('tag,task_code\nStakeholder (Bên liên quan),ZZ9\n')
        code, out, err = self.imp_set()
        self.assertEqual(code, 1)
        self.assertIn('ZZ9', err)

    # ---- lượt 2 trở đi
    def test_second_round_template_fill_import_and_comparison_with_round_one(self):
        self.assertEqual(self.imp_set('--date', '2026-12-01')[0], 0)
        code, out, err = self.imp_set('--answer-template', '--date', '2026-12-08')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.read_file('answer-v2.md').count('- My Answer: \n'), 12)  # mẫu lượt kế tiếp, chưa điền
        code, out, err = self.imp_set('--answer-template')                            # không ghi đè file đã có
        self.assertEqual(code, 1)
        self.assertIn('không ghi đè', err)
        code, out, err = self.imp_set()                                               # mẫu chưa điền không nhập được
        self.assertEqual(code, 1)
        self.assertIn('chưa điền', err)
        self.assertEqual(len(self.attempts()), 12)

        # Q4 sửa đúng (A); Q8 vẫn sai và chọn lại đúng đáp án sai cũ (C); Q12 vẫn sai nhưng đổi đáp án sai (D)
        self.write_sheet(2, mine={4: 'A', 8: 'C', 12: 'D'})
        code, out, err = self.imp_set('--date', '2026-12-08')
        self.assertEqual(code, 0, err)
        r2 = [r for r in self.attempts() if r['round'] == '2']
        self.assertEqual(len(r2), 12)
        self.assertEqual({(r['first_attempt'], r['session_id'], r['date']) for r in r2},
                         {('0', 'domain-people-r2', '2026-12-08')})                   # lượt làm lại không phải lần đầu
        by = dict((r['question_ref'], r) for r in r2)
        self.assertEqual([(by['domain-people-Q%d' % q]['answer'], by['domain-people-Q%d' % q]['correct']) for q in (4, 8, 12)],
                         [('A', '1'), ('C', '0'), ('D', '0')])
        self.assertIn('So với lượt 1: sai→đúng 1 câu, đúng→sai 0 câu, vẫn sai 2 câu (chọn lại đúng đáp án sai cũ ở 1 câu).', out)
        sessions = dict((s['session_id'], s) for s in self.rows('review_sessions'))
        self.assertEqual(sessions['domain-people-r2']['n_correct'], '10')
        sched = dict((int(r['round']), r) for r in self.rows('review_schedule'))
        self.assertEqual((sched[2]['status'], sched[2]['session_id'], sched[3]['status']), ('done', 'domain-people-r2', 'pending'))
        self.assertEqual(len(self.attempts()), 24)
        # lượt 1 vẫn là nguồn của RI: chỉ dòng first_attempt = 1 được tính
        self.assertEqual(sum(1 for r in self.attempts() if r['first_attempt'] == '1'), 12)

    # ---- sets check
    def check(self):
        return self.run_cli('sets', 'check')

    def test_check_before_and_after_import(self):
        code, out, err = self.check()
        self.assertEqual(code, 0, err)
        self.assertIn('question.md: 12 câu, khớp questions.csv', out)
        self.assertIn('answer-v1.md: file đáp án tạm lượt 1, đã điền đủ', out)
        self.imp_set('--date', '2026-12-01')
        code, out, err = self.check()
        self.assertEqual(code, 0, err)
        self.assertIn('lượt 1: 9/12 đúng; attempts.csv khớp 12 dòng', out)
        self.assertIn('Không thấy vấn đề nào', out)

    def test_check_detects_a_key_edited_after_import(self):
        """Đáp án đúng chỉ còn ở questions.csv (#34-#35), nên thay cho việc so `Correct Answer` giữa các file của từng lượt,
        `sets check` phát hiện correct_answer bị sửa sau khi nhập (attempts.correct không còn khớp)."""
        self.imp_set('--date', '2026-12-01')
        self.fill_questions({1: {'correct_answer': 'B'}})
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('correct lệch đáp án đúng trong questions.csv ở 1/12 dòng', out)

    def test_check_reports_unfilled_sheet_format_errors_and_set_count_mismatch(self):
        self.write_sheet(1, mine={3: ''})
        code, out, err = self.check()
        self.assertEqual(code, 0, err)                     # file tạm chưa điền xong chỉ được báo, không tính là lỗi
        self.assertIn('answer-v1.md: file đáp án tạm lượt 1, còn 1 câu chưa điền', out)
        text = self.read_file('question.md')
        self.write_file('question.md', text.replace('Text 3\n', '- Tags: `x`\n\nText 3\n', 1))
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('dòng "Tags" là metadata', err)
        self.write_file('question.md', text.split('## Question 12')[0])
        code, out, err = self.check()
        self.assertEqual(code, 1)
        self.assertIn('question.md có 11 câu nhưng sets.csv ghi 12', err)

    def test_check_without_sets(self):
        os.remove(self.path('sets.csv'))
        self.assertIn('sets scan', self.check()[1])


class FileHygieneTests(unittest.TestCase):
    def test_real_question_bank_follows_the_documented_format(self):
        """question.md thật của mọi bài test phải đúng mẫu DATABASE.md mục 4.15: tên thư mục là tên bài test hợp lệ,
        không có dòng metadata, câu liền từ 1, lựa chọn liên tiếp từ A. Chỉ đọc question-bank/, không đọc data/."""
        folder = os.path.join(ROOT, 'question-bank')
        seen = 0
        for d in sorted(os.listdir(folder)):
            qpath = os.path.join(folder, d, 'question.md')
            if not os.path.isfile(qpath):
                continue
            self.assertEqual(pmp.p_set_id(None, d), d)
            with io.open(qpath, encoding='utf-8') as f:
                qs, errs = imp.parse_question_file(f.read())
            self.assertEqual(errs, [], d)
            self.assertEqual(sorted(qs), list(range(1, len(qs) + 1)), d)
            seen += 1
        self.assertGreaterEqual(seen, 3)


if __name__ == '__main__':
    unittest.main()
