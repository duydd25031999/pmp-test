"""Test cho file đáp án tạm answer-v{x}.md: `import --set <bài test> --answer-template` tạo mẫu cho lượt kế tiếp,
`import --set <bài test>` nhập nó vào attempts.csv (rồi chuyển file vào data/backup/).

Chạy trên thư mục tạm, không đụng data/ thật. Chạy: python -I -m unittest discover -s tests -v
"""
import csv
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp_import as imp  # noqa: E402
from test_pmp_inputs import CliTestCase, TODAY  # noqa: E402

N = 4


class SheetParsingTests(unittest.TestCase):
    def test_template_has_every_question_and_blank_answer(self):
        text = imp.answer_sheet_template(3)
        self.assertEqual(text.count('## Question'), 3)
        self.assertIn('## Question 3\n\n- My Answer: \n', text)
        picks, errs = imp.parse_answer_sheet(text)
        self.assertEqual(picks, {})
        self.assertEqual(len(errs), 3)                 # câu nào cũng chưa điền
        self.assertTrue(all('chưa điền' in m for _, m in errs))

    def test_parses_letters_in_several_spellings(self):
        picks, errs = imp.parse_answer_sheet('## Question 1\n\n- My Answer: b\n\n## Question 2\n\n- My Answer: A, E\n'
                                             '\n## Question 3\n\n- My Answer: D;B\n')
        self.assertEqual(errs, [])
        self.assertEqual(picks, {1: ['B'], 2: ['A', 'E'], 3: ['B', 'D']})

    def test_reports_bad_letter_missing_line_duplicate_and_empty_file(self):
        _, errs = imp.parse_answer_sheet('## Question 1\n\n- My Answer: X\n\n## Question 2\n\ntext\n\n'
                                         '## Question 1\n\n- My Answer: A\n')
        msgs = ' | '.join(m for _, m in errs)
        self.assertIn('không hợp lệ', msgs)
        self.assertIn('thiếu dòng "- My Answer:"', msgs)
        self.assertIn('câu 1 bị lặp', msgs)
        self.assertEqual(imp.parse_answer_sheet('')[1], [(0, 'không thấy dòng "## Question N" nào')])


class SheetCliTests(CliTestCase):
    def setUp(self):
        super(SheetCliTests, self).setUp()
        self.base = os.path.join(self.tmp, 'question-bank', 'domain-people')
        os.makedirs(self.base)
        q = []
        for i in range(1, N + 1):
            q += ['## Question %d' % i, '', 'Text %d' % i, '', '- A. one', '- B. two', '- C. three', '- D. four', '']
        with open(os.path.join(self.base, 'question.md'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(q))
        self.assertEqual(self.run_cli('sets', 'scan')[0], 0)
        with open(self.path('questions.csv'), encoding='utf-8-sig', newline='') as f:
            rows = list(csv.DictReader(f))
            fields = list(rows[0].keys())
        for r in rows:
            r['select_n'] = '1'
            r['correct_answer'] = 'A'
            r['domain'] = 'people'
        with open(self.path('questions.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
            w.writeheader()
            w.writerows(rows)

    def sheet(self, round_no):
        return os.path.join(self.base, 'answer-v%d.md' % round_no)

    def fill(self, round_no, answers):
        text = ''.join('## Question %d\n\n- My Answer: %s\n\n' % (i, a) for i, a in enumerate(answers, start=1))
        with open(self.sheet(round_no), 'w', encoding='utf-8') as f:
            f.write(text)

    def test_template_is_created_for_next_round_and_never_overwritten(self):
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--answer-template')
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isfile(self.sheet(1)))
        with open(self.sheet(1), encoding='utf-8') as f:
            self.assertEqual(f.read().count('## Question'), N)
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--answer-template')
        self.assertEqual(code, 1)
        self.assertIn('không ghi đè', err)

    def test_dry_run_creates_nothing(self):
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--answer-template', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertFalse(os.path.exists(self.sheet(1)))

    def test_import_without_sheet_points_to_template(self):
        code, out, err = self.run_cli('import', '--set', 'domain-people')
        self.assertEqual(code, 1)
        self.assertIn('--answer-template', err)

    def test_unfilled_sheet_writes_nothing(self):
        self.run_cli('import', '--set', 'domain-people', '--answer-template')
        code, out, err = self.run_cli('import', '--set', 'domain-people')
        self.assertEqual(code, 1)
        self.assertIn('chưa điền', err)
        self.assertFalse(os.path.exists(self.path('attempts.csv')))
        self.assertTrue(os.path.isfile(self.sheet(1)))

    def test_import_picks_up_sheet_writes_attempts_and_archives_it(self):
        self.fill(1, ['A', 'B', 'A', 'C'])
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        rows = self.rows('attempts')
        self.assertEqual([(r['answer'], r['correct'], r['round']) for r in rows],
                         [('A', '1', '1'), ('B', '0', '1'), ('A', '1', '1'), ('C', '0', '1')])
        self.assertEqual(self.rows('review_sessions')[0]['n_correct'], '2')
        self.assertFalse(os.path.exists(self.sheet(1)))                        # file tạm đã chuyển đi
        kept = os.path.join(self.tmp, 'data', 'backup', TODAY, 'domain-people-answer-v1.md')
        self.assertTrue(os.path.isfile(kept))

    def test_second_round_template_and_import(self):
        self.fill(1, ['A', 'B', 'A', 'C'])
        self.assertEqual(self.run_cli('import', '--set', 'domain-people', '--date', '2026-12-01')[0], 0)
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--answer-template')
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isfile(self.sheet(2)))                         # lượt kế tiếp là 2
        self.fill(2, ['A', 'A', 'A', 'A'])
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--date', '2026-12-05')
        self.assertEqual(code, 0, err)
        self.assertIn('sai→đúng 2 câu', out)
        self.assertEqual(sum(int(r['correct']) for r in self.rows('attempts') if r['round'] == '2'), 4)
        self.assertEqual([r['n_correct'] for r in self.rows('review_sessions')], ['2', '4'])

    def test_dry_run_import_keeps_sheet_and_data(self):
        self.fill(1, ['A', 'A', 'A', 'A'])
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isfile(self.sheet(1)))
        self.assertFalse(os.path.exists(self.path('attempts.csv')))

    def test_csv_template_and_import_still_work(self):
        out_csv = os.path.join(self.tmp, 'out', 'a.csv')
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--answer-template', '--out', out_csv)
        self.assertEqual(code, 0, err)
        with open(out_csv, 'w', encoding='utf-8') as f:
            f.write('q_no,answer\n1,A\n2,A\n3,A\n4,B\n')
        code, out, err = self.run_cli('import', '--set', 'domain-people', '--answers', out_csv, '--date', '2026-12-01')
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.rows('attempts')), N)
        self.assertTrue(os.path.isfile(out_csv))                               # file CSV do anh chỉ định không bị xóa


if __name__ == '__main__':
    unittest.main()
