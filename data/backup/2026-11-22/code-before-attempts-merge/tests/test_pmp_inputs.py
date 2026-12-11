"""Test cho cac lenh nhap lieu cua pmp.py (error, retest).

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

    def error(self, ref='domain-people-Q6', **kw):
        opts = dict(task='BE3', cause='1', why='Phân tích trước rồi mới nộp CR', action='Đọc lại pmp_cr.md',
                    date=TODAY)
        opts.update(kw)
        args = ['error', '--ref', ref]
        for k, v in opts.items():
            if v is not None:
                args += ['--' + k, str(v)]
        return self.run_cli(*args)


class ErrorTests(CliTestCase):
    def test_error_ok_and_retest_dates(self):
        code, out, err = self.error()
        self.assertEqual(code, 0, err)
        row = self.rows('errors')[0]
        self.assertEqual(row['attempt_ref'], 'domain-people-Q6')
        self.assertEqual(row['task_code'], 'BE3')
        self.assertEqual(row['root_cause'], '1')
        self.assertEqual((row['trap_type'], row['key_phrase'], row['repeat']), ('', '', '0'))
        self.assertEqual((row['retest_d2'], row['retest_d7']), ('', ''))
        self.assertIn('17/12/2026', out)  # D+2
        self.assertIn('22/12/2026', out)  # D+7
        self.assertIn('attempts.csv chưa có dữ liệu', out)

    def test_trap_only_allowed_for_causes_2_3_4(self):
        code, out, err = self.error(cause='1', trap='1')
        self.assertEqual(code, 1)
        self.assertIn('--trap', err)
        self.assertFalse(os.path.exists(self.path('errors.csv')))

    def test_causes_2_3_4_require_key_phrase(self):
        code, out, err = self.error(cause='2')
        self.assertEqual(code, 1)
        self.assertIn('--phrase', err)
        code, out, err = self.error(cause='2', trap='1', phrase='finances')
        self.assertEqual(code, 0, err)
        row = self.rows('errors')[0]
        self.assertEqual((row['trap_type'], row['key_phrase']), ('1', 'finances'))

    def test_cause_2_without_trap_warns(self):
        code, out, err = self.error(cause='3', phrase='sponsor insists')
        self.assertEqual(code, 0, err)
        self.assertIn('chưa chọn --trap', out)

    def test_invalid_task_and_cause(self):
        code, out, err = self.error(task='BE9', cause='7')
        self.assertEqual(code, 1)
        self.assertIn('--task', err)
        self.assertIn('--cause', err)

    def test_repeat_detected_within_seven_days(self):
        self.error(ref='domain-people-Q6', cause='2', trap='1', phrase='a', date='2026-12-10')
        self.error(ref='domain-people-Q9', cause='2', trap='1', phrase='b', date='2026-12-14')
        self.assertEqual([r['repeat'] for r in self.rows('errors')], ['0', '1'])

    def test_repeat_not_flagged_when_older_than_seven_days_or_different_pattern(self):
        self.error(ref='domain-people-Q6', cause='2', trap='1', phrase='a', date='2026-12-01')
        self.error(ref='domain-people-Q9', cause='2', trap='1', phrase='b', date='2026-12-14')
        self.error(ref='domain-people-Q11', cause='2', trap='2', phrase='c', date='2026-12-14')
        self.assertEqual([r['repeat'] for r in self.rows('errors')], ['0', '0', '0'])

    def test_repeat_same_question_again(self):
        self.error(ref='domain-people-Q6', date='2026-12-12')
        self.error(ref='domain-people-Q6', date='2026-12-15', task='PR1', cause='6')
        self.assertEqual([r['repeat'] for r in self.rows('errors')], ['0', '1'])

    def test_repeat_manual_override(self):
        self.error(repeat='1')
        self.assertEqual(self.rows('errors')[0]['repeat'], '1')

    def test_duplicate_same_ref_same_day_rejected_unless_force(self):
        self.error()
        code, out, err = self.error()
        self.assertEqual(code, 1)
        self.assertIn('--force', err)
        code, out, err = self.run_cli('error', '--ref', 'domain-people-Q6', '--task', 'BE3', '--cause', '1',
                                      '--why', 'x', '--action', 'y', '--force')
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.rows('errors')), 2)

    def test_foreign_key_checked_once_attempts_exist(self):
        with open(self.path('attempts.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('question_ref,date\ndomain-people-Q6,2026-12-10\n')
        code, out, err = self.error(ref='domain-people-Q7')
        self.assertEqual(code, 1)
        self.assertIn('attempts.csv', err)
        code, out, err = self.error(ref='domain-people-Q6')
        self.assertEqual(code, 0, err)
        code, out, err = self.run_cli('error', '--ref', 'domain-people-Q8', '--task', 'BE3', '--cause', '1',
                                      '--why', 'x', '--action', 'y', '--force')
        self.assertEqual(code, 0, err)

    def test_text_with_commas_and_quotes_roundtrips(self):
        code, out, err = self.error(why='Đề nói "sponsor", nên làm A, không làm B', action='Đọc lại; ghi chú')
        self.assertEqual(code, 0, err)
        row = self.rows('errors')[0]
        self.assertEqual(row['why_best'], 'Đề nói "sponsor", nên làm A, không làm B')


class RetestTests(CliTestCase):
    def test_record_result_with_backup(self):
        self.error(date='2026-12-10')
        code, out, err = self.run_cli('retest', '--ref', 'domain-people-Q6', '--stage', 'd2', '--result', '1')
        self.assertEqual(code, 0, err)
        row = self.rows('errors')[0]
        self.assertEqual((row['retest_d2'], row['retest_d7']), ('1', ''))
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', TODAY, 'errors.csv')))

    def test_overwrite_needs_force(self):
        self.error(date='2026-12-10')
        self.run_cli('retest', '--ref', 'domain-people-Q6', '--stage', 'd2', '--result', '1')
        code, out, err = self.run_cli('retest', '--ref', 'domain-people-Q6', '--stage', 'd2', '--result', '0')
        self.assertEqual(code, 1)
        self.assertIn('--force', err)
        code, out, err = self.run_cli('retest', '--ref', 'domain-people-Q6', '--stage', 'd2', '--result', '0',
                                      '--force')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.rows('errors')[0]['retest_d2'], '0')

    def test_unknown_ref_and_bad_values(self):
        self.error()
        code, out, err = self.run_cli('retest', '--ref', 'nope', '--stage', 'd2', '--result', '1')
        self.assertEqual(code, 1)
        self.assertIn('không thấy câu', err)
        code, out, err = self.run_cli('retest', '--ref', 'domain-people-Q6', '--stage', 'd3', '--result', '2')
        self.assertEqual(code, 1)
        self.assertIn('--stage', err)
        self.assertIn('--result', err)

    def test_warns_before_due_date(self):
        self.error(date=TODAY)
        code, out, err = self.run_cli('retest', '--ref', 'domain-people-Q6', '--stage', 'd7', '--result', '1')
        self.assertEqual(code, 0, err)
        self.assertIn('chưa đến hạn D7', out)

    def test_list_due_and_upcoming(self):
        self.error(ref='domain-people-Q6', date='2026-12-10')   # D+2 = 12/12 (tre 3 ngay), D+7 = 17/12 (chua den)
        self.error(ref='domain-people-Q9', date=TODAY, task='PR1', cause='6')  # ca hai chua den han
        code, out, err = self.run_cli('retest', '--list')
        self.assertEqual(code, 0, err)
        self.assertIn('domain-people-Q6', out)
        self.assertIn('trễ 3 ngày', out)
        self.assertNotIn('domain-people-Q9', out)
        self.assertIn('Còn 3 lượt', out)

    def test_list_empty(self):
        self.error(date=TODAY)
        code, out, err = self.run_cli('retest', '--list')
        self.assertEqual(code, 0, err)
        self.assertIn('Không có câu lỗi nào đến hạn', out)


class ProjectFilesTests(unittest.TestCase):
    """Rang buoc cua chinh config.json / eco_tasks.csv / plan.csv ma lenh nhap lieu dua vao."""

    def test_schemas_match_database_design(self):
        self.assertEqual(len(pmp.SCHEMAS['errors']), 11)
        self.assertEqual(pmp.SCHEMAS['attempts'], ['date', 'session_id', 'round', 'question_ref', 'first_attempt',
                                                   'item_type', 'answer', 'correct'])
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
