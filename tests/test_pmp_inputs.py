"""Test cho lenh nhap lieu `error` cua pmp.py (ghi nguyen nhan sai R1-R5, key_phrase, why_best vao attempts.csv).

Moi test chay tren mot thu muc tam co ban sao config.json, eco_tasks.csv, plan.csv;
KHONG bao gio cham vao data/ that cua anh. "Hom nay" duoc co dinh la 2026-12-15.

Chay: python -I -m unittest discover -s tests -v
"""
import contextlib
import csv
import io
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import pmp  # noqa: E402

TODAY = '2026-12-15'


class CliTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='pmp-test-')
        os.makedirs(os.path.join(self.tmp, 'data'))
        shutil.copy(os.path.join(ROOT, 'config.json'), self.tmp)
        self.pin_tag_gaps([7, 14])        # lịch ôn tag của test cố định, không theo config.json thật
        for name in ('eco_tasks.csv', 'plan.csv'):
            shutil.copy(os.path.join(ROOT, 'data', name), os.path.join(self.tmp, 'data', name))
        self._old_today = os.environ.get('PMP_TODAY')
        os.environ['PMP_TODAY'] = TODAY

    def tearDown(self):
        if self._old_today is None:
            os.environ.pop('PMP_TODAY', None)
        else:
            os.environ['PMP_TODAY'] = self._old_today
        shutil.rmtree(self.tmp, ignore_errors=True)

    # ---- tien ich
    def pin_tag_gaps(self, gaps):
        """Ghi `tag_review_gaps_days` vào bản sao config.json trong thư mục tạm (không đụng config.json thật)."""
        import json
        path = os.path.join(self.tmp, 'config.json')
        with open(path, encoding='utf-8') as f:
            cfg = json.load(f)
        cfg['tag_review_gaps_days'] = list(gaps)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(cfg, f, ensure_ascii=False, indent=1)

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = pmp.main(list(args) + ['--root', self.tmp])
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def path(self, name):
        if not name.endswith('.csv'):
            name += '.csv'
        return os.path.join(self.tmp, 'data', name)

    def rows(self, name):
        with open(self.path(name), encoding='utf-8-sig', newline='') as f:
            return list(csv.DictReader(f))

    def raw(self, name):
        with open(self.path(name), 'rb') as f:
            return f.read()

    def seed_attempts(self, rows=None):
        """Ghi data/attempts.csv mẫu (trong thư mục tạm): mặc định 3 câu của domain-people, Q6 sai, Q7 sai, Q8 đúng."""
        rows = rows or [('domain-people-Q6', 1, 0), ('domain-people-Q7', 1, 0), ('domain-people-Q8', 1, 1)]
        with open(self.path('attempts.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(pmp.SCHEMAS['attempts'])
            for ref, rnd, correct in rows:
                w.writerow(['2026-12-10', 'domain-people-r%d' % rnd, rnd, ref, 1 if rnd == 1 else 0, 'mcq', 'B', correct,
                            '', '', ''])

    def error(self, ref='domain-people-Q6', **kw):
        opts = dict(trap='R1', why='Phân tích trước rồi mới nộp CR')
        opts.update(kw)
        args = ['error', '--ref', ref]
        for k, v in opts.items():
            if v is not None:
                args += ['--' + k, str(v)]
        return self.run_cli(*args)


class ErrorTests(CliTestCase):
    def setUp(self):
        super(ErrorTests, self).setUp()
        self.seed_attempts()

    def row(self, ref, rnd='1'):
        return next(r for r in self.rows('attempts') if r['question_ref'] == ref and r['round'] == rnd)

    def test_error_writes_into_the_attempts_row_with_backup(self):
        code, out, err = self.error(trap='R2,R4', phrase='submit a change request')
        self.assertEqual(code, 0, err)
        row = self.row('domain-people-Q6')
        self.assertEqual((row['trap_type'], row['key_phrase']), ('R2;R4', 'submit a change request'))
        self.assertEqual(row['why_best'], 'Phân tích trước rồi mới nộp CR')
        self.assertEqual(row['correct'], '0')
        self.assertIn('R2 Không hiểu câu hỏi', out)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'attempts.csv')))
        self.assertFalse(os.path.exists(self.path('errors.csv')))

    def test_other_rows_and_columns_are_untouched(self):
        before = [r for r in self.rows('attempts') if r['question_ref'] != 'domain-people-Q6']
        self.error()
        after = [r for r in self.rows('attempts') if r['question_ref'] != 'domain-people-Q6']
        self.assertEqual(before, after)
        self.assertEqual(self.row('domain-people-Q6')['answer'], 'B')

    def test_codes_are_normalised_sorted_and_deduplicated(self):
        self.error(trap='r5; r3 r5', phrase='x')
        self.assertEqual(self.row('domain-people-Q6')['trap_type'], 'R3;R5')

    def test_invalid_code_is_rejected_and_nothing_written(self):
        for bad in ('R6', 'R0', '2', 'knowledge'):
            code, out, err = self.error(trap=bad)
            self.assertEqual(code, 1, bad)
            self.assertIn('--trap', err)
        self.assertEqual(self.row('domain-people-Q6')['trap_type'], '')

    def test_keyword_causes_require_key_phrase(self):
        for trap in ('R4', 'R5', 'R3,R4'):
            code, out, err = self.error(trap=trap)
            self.assertEqual(code, 1, trap)
            self.assertIn('--phrase', err)
        code, out, err = self.error(trap='R1,R2,R3')
        self.assertEqual(code, 0, err)   # R1-R3 khong bat buoc key_phrase

    def test_why_is_required(self):
        code, out, err = self.error(why=None)
        self.assertEqual(code, 1)
        self.assertIn('--why', err)

    def test_correct_attempt_cannot_get_a_cause(self):
        code, out, err = self.error(ref='domain-people-Q8')
        self.assertEqual(code, 1)
        self.assertIn('làm đúng', err)

    def test_unknown_question_is_rejected(self):
        code, out, err = self.error(ref='domain-people-Q99')
        self.assertEqual(code, 1)
        self.assertIn('chưa có trong attempts.csv', err)

    def test_overwrite_needs_force(self):
        self.error(trap='R1')
        code, out, err = self.error(trap='R3')
        self.assertEqual(code, 1)
        self.assertIn('--force', err)
        self.assertEqual(self.row('domain-people-Q6')['trap_type'], 'R1')
        code, out, err = self.run_cli('error', '--ref', 'domain-people-Q6', '--trap', 'R3', '--why', 'x', '--force')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.row('domain-people-Q6')['trap_type'], 'R3')

    def test_defaults_to_latest_round_and_round_can_be_chosen(self):
        self.seed_attempts([('domain-people-Q6', 1, 0), ('domain-people-Q6', 2, 0), ('domain-people-Q7', 1, 1),
                            ('domain-people-Q7', 2, 0)])
        self.error(trap='R3')
        self.assertEqual((self.row('domain-people-Q6', '1')['trap_type'], self.row('domain-people-Q6', '2')['trap_type']),
                         ('', 'R3'))
        code, out, err = self.error(trap='R1', round='1')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.row('domain-people-Q6', '1')['trap_type'], 'R1')
        code, out, err = self.error(ref='domain-people-Q7', trap='R2', round='1')   # lượt 1 của Q7 đúng
        self.assertEqual(code, 1)
        code, out, err = self.error(trap='R1', round='5')
        self.assertEqual(code, 1)
        self.assertIn('không có lượt 5', err)

    def test_dry_run_writes_nothing(self):
        before = self.raw('attempts')
        code, out, err = self.run_cli('error', '--ref', 'domain-people-Q6', '--trap', 'R3', '--why', 'x', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.assertEqual(self.raw('attempts'), before)

    def test_text_with_commas_and_quotes_roundtrips(self):
        code, out, err = self.error(why='Đề nói "sponsor", nên làm A, không làm B', trap='R4',
                                    phrase='"sponsor insists", quyết định đã có')
        self.assertEqual(code, 0, err)
        row = self.row('domain-people-Q6')
        self.assertEqual(row['why_best'], 'Đề nói "sponsor", nên làm A, không làm B')
        self.assertEqual(row['key_phrase'], '"sponsor insists", quyết định đã có')

    def test_header_mismatch_stops_the_command(self):
        with open(self.path('attempts.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('question_ref,date\ndomain-people-Q6,2026-12-10\n')
        code, out, err = self.error()
        self.assertEqual(code, 1)
        self.assertIn('tiêu đề cột', err)

    def test_retest_command_is_gone(self):
        code, out, err = self.run_cli('retest', '--list')
        self.assertNotEqual(code, 0)


class CauseCheckTests(unittest.TestCase):
    def row(self, correct, trap='', phrase='', why='', ref='x-Q1', rnd='1'):
        return {'question_ref': ref, 'round': rnd, 'correct': correct, 'trap_type': trap, 'key_phrase': phrase,
                'why_best': why}

    def test_valid_rows_have_no_problem(self):
        rows = [self.row('1'), self.row('0'), self.row('0', 'R2;R3', why='w'), self.row('0', 'R4', 'k', 'w')]
        self.assertEqual(pmp.check_attempt_causes(rows), [])

    def test_problems_are_reported_with_csv_line_numbers(self):
        rows = [self.row('1', 'R1'), self.row('1', why='w'), self.row('0', 'R9'), self.row('0', 'R3;R2'),
                self.row('0', 'R2;R2'), self.row('0', 'R5')]
        lines = [line for line, msg in pmp.check_attempt_causes(rows)]
        self.assertEqual(lines, [2, 3, 4, 5, 6, 7])


class ProjectFilesTests(unittest.TestCase):
    """Rang buoc cua chinh config.json / eco_tasks.csv / plan.csv ma lenh nhap lieu dua vao."""

    def test_schemas_match_database_design(self):
        self.assertNotIn('errors', pmp.SCHEMAS)   # da gop vao attempts.csv
        self.assertEqual(pmp.SCHEMAS['attempts'], ['date', 'session_id', 'round', 'question_ref', 'first_attempt',
                                                   'item_type', 'answer', 'correct', 'trap_type', 'key_phrase',
                                                   'why_best'])
        for gone in ('mocks', 'study_log', 'wellbeing', 'cards', 'card_reviews', 'adjustments'):
            self.assertNotIn(gone, pmp.SCHEMAS)   # da chuyen sang BACKLOG.md

    def test_config_has_keys_used_by_commands(self):
        import json
        with open(os.path.join(ROOT, 'config.json'), encoding='utf-8') as f:
            cfg = json.load(f)
        for key in ('study_start', 'study_end', 'rest_day', 'domain_weights', 'question_target'):
            self.assertIn(key, cfg)


if __name__ == '__main__':
    unittest.main()
