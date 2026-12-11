"""Test cho cac lenh nhap lieu cua pmp.py (log, well, error, retest, mock).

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

    def log(self, *extra):
        base = ['log', '--minutes', '60', '--activity', 'questions', '--focus', '4']
        return self.run_cli(*(base + list(extra)))

    def error(self, ref='domain-people-Q6', **kw):
        opts = dict(task='BE3', cause='1', why='Phân tích trước rồi mới nộp CR', action='Đọc lại pmp_cr.md',
                    date=TODAY)
        opts.update(kw)
        args = ['error', '--ref', ref]
        for k, v in opts.items():
            if v is not None:
                args += ['--' + k, str(v)]
        return self.run_cli(*args)


class LogTests(CliTestCase):
    def test_log_creates_file_with_bom_and_header(self):
        code, out, err = self.log('--tasks', 'pr1, PR2')
        self.assertEqual(code, 0, err)
        self.assertTrue(self.raw('study_log.csv').startswith(b'\xef\xbb\xbf'))
        self.assertEqual(self.rows('study_log'), [{
            'date': TODAY, 'minutes': '60', 'activity': 'questions',
            'focus_1to5': '4', 'task_codes': 'PR1;PR2'}])

    def test_second_append_keeps_single_bom_and_no_blank_line(self):
        self.log()
        self.log('--minutes', '30')
        raw = self.raw('study_log.csv')
        self.assertEqual(raw.count(b'\xef\xbb\xbf'), 1)
        self.assertNotIn(b'\n\n', raw)
        self.assertEqual(len(self.rows('study_log')), 2)

    def test_append_after_file_without_trailing_newline(self):
        self.log()
        with open(self.path('study_log.csv'), 'rb') as f:
            data = f.read().rstrip(b'\n')
        with open(self.path('study_log.csv'), 'wb') as f:
            f.write(data)
        self.log('--minutes', '15')
        self.assertEqual([r['minutes'] for r in self.rows('study_log')], ['60', '15'])

    def test_rejects_invalid_values_and_lists_all_errors(self):
        code, out, err = self.run_cli('log', '--minutes', '0', '--activity', 'sleep', '--focus', '6',
                                      '--tasks', 'ZZ9')
        self.assertEqual(code, 1)
        for needle in ('--minutes', '--activity', '--focus', '--tasks'):
            self.assertIn(needle, err)
        self.assertFalse(os.path.exists(self.path('study_log.csv')))

    def test_missing_required_field(self):
        code, out, err = self.run_cli('log', '--minutes', '30', '--focus', '3')
        self.assertEqual(code, 1)
        self.assertIn('thiếu --activity', err)

    def test_rejects_future_date(self):
        code, out, err = self.log('--date', '2026-12-16')
        self.assertEqual(code, 1)
        self.assertIn('tương lai', err)

    def test_rejects_bad_date_format(self):
        code, out, err = self.log('--date', '15/12/2026')
        self.assertEqual(code, 1)
        self.assertIn('YYYY-MM-DD', err)

    def test_dry_run_writes_nothing(self):
        code, out, err = self.log('--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.assertFalse(os.path.exists(self.path('study_log.csv')))

    def test_day_summary_uses_effective_minutes_and_plan(self):
        self.log()  # 60 phut, tap trung 4 -> 48 phut hieu qua
        code, out, err = self.log('--minutes', '30', '--focus', '5')  # +30 -> tong 90, hieu qua 78
        self.assertEqual(code, 0, err)
        self.assertIn('90 phút', out)
        self.assertIn('78 phút', out)
        self.assertIn('kế hoạch 90 phút', out)  # 15/12 la ngay thuong, 90 phut

    def test_warns_outside_study_window(self):
        code, out, err = self.log('--date', '2026-11-01')
        self.assertEqual(code, 0, err)
        self.assertIn('ngoài khoảng ôn', out)

    def test_header_mismatch_refuses_to_write(self):
        with open(self.path('study_log.csv'), 'w', encoding='utf-8') as f:
            f.write('date,minutes\n2026-12-01,10\n')
        code, out, err = self.log()
        self.assertEqual(code, 1)
        self.assertIn('tiêu đề cột', err)
        self.assertEqual(len(self.rows('study_log')), 1)


class WellTests(CliTestCase):
    def well(self, *extra):
        base = ['well', '--sleep', '6.5', '--fatigue', '3', '--work', 'm']
        return self.run_cli(*(base + list(extra)))

    def test_well_ok(self):
        code, out, err = self.well('--note', 'Ngủ  muộn\nvì release')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.rows('wellbeing'), [{
            'date': TODAY, 'sleep_h': '6.5', 'fatigue_1to5': '3', 'work_load': 'M',
            'note': 'Ngủ muộn vì release'}])

    def test_comma_decimal_and_range(self):
        code, out, err = self.run_cli('well', '--sleep', '7,5', '--fatigue', '2', '--work', 'L')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.rows('wellbeing')[0]['sleep_h'], '7.5')
        code, out, err = self.run_cli('well', '--date', '2026-12-14', '--sleep', '30', '--fatigue', '2',
                                      '--work', 'L')
        self.assertEqual(code, 1)
        self.assertIn('--sleep', err)

    def test_invalid_work_load(self):
        code, out, err = self.run_cli('well', '--sleep', '7', '--fatigue', '2', '--work', 'X')
        self.assertEqual(code, 1)
        self.assertIn('--work', err)

    def test_duplicate_date_rejected_then_replace_with_backup(self):
        self.well()
        code, out, err = self.well()
        self.assertEqual(code, 1)
        self.assertIn('--replace', err)
        code, out, err = self.run_cli('well', '--sleep', '5', '--fatigue', '4', '--work', 'H', '--replace')
        self.assertEqual(code, 0, err)
        rows = self.rows('wellbeing')
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['sleep_h'], '5')
        backup = os.path.join(self.tmp, 'data', 'backup', TODAY, 'wellbeing.csv')
        self.assertTrue(os.path.exists(backup))
        with open(backup, encoding='utf-8-sig') as f:
            self.assertIn('6.5', f.read())

    def test_r5_hint(self):
        code, out, err = self.run_cli('well', '--sleep', '5', '--fatigue', '2', '--work', 'L')
        self.assertIn('R5', out)
        code, out, err = self.run_cli('well', '--date', '2026-12-14', '--sleep', '7', '--fatigue', '2',
                                      '--work', 'L')
        self.assertNotIn('R5', out)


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

    def test_mock_id_is_valid_reference(self):
        self.run_cli('mock', '--source', 'lms', '--total', '70', '--people', '70', '--process', '70', '--be', '70')
        code, out, err = self.error(ref='mock-1')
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


class MockTests(CliTestCase):
    def mock(self, *extra, **kw):
        opts = dict(source='study_hall', total='72', people='75', process='70', be='72', date='2026-12-12')
        opts.update(kw)
        args = ['mock']
        for k, v in opts.items():
            args += ['--' + k, str(v)]
        return self.run_cli(*(args + list(extra)))

    def test_mock_ok_with_auto_id_and_optional_blank(self):
        code, out, err = self.mock()
        self.assertEqual(code, 0, err)
        row = self.rows('mocks')[0]
        self.assertEqual(row['mock_id'], 'mock-1')
        self.assertEqual((row['total_pct'], row['people_pct'], row['process_pct'], row['be_pct']),
                         ('72', '75', '70', '72'))
        self.assertEqual((row['predictive_pct'], row['minutes'], row['energy_pre']), ('', '', ''))
        self.assertNotIn('không phải ngày mock', out)  # 12/12 la ngay mock theo plan

    def test_ids_increment_and_full_fields(self):
        self.mock()
        code, out, err = self.mock('--predictive', '80', '--agile', '70.5', '--hybrid', '68', '--minutes', '236',
                                   '--s1', '72', '--s2', '78', '--s3', '85', '--flagged', '14', '--energy', '4',
                                   date='2026-12-14')
        self.assertEqual(code, 0, err)
        rows = self.rows('mocks')
        self.assertEqual([r['mock_id'] for r in rows], ['mock-1', 'mock-2'])
        self.assertEqual((rows[1]['agile_pct'], rows[1]['sec_per_q_s3'], rows[1]['energy_pre']),
                         ('70.5', '85', '4'))
        self.assertIn('không phải ngày mock', out)  # 14/12 khong phai ngay mock

    def test_percent_sign_and_range(self):
        code, out, err = self.mock(total='72%')
        self.assertEqual(code, 0, err)
        code, out, err = self.mock(total='120', people='-3')
        self.assertEqual(code, 1)
        self.assertIn('--total', err)
        self.assertIn('--people', err)

    def test_total_inconsistent_with_domains_warns(self):
        code, out, err = self.mock(total='40', people='90', process='90', be='90')
        self.assertEqual(code, 0, err)
        self.assertIn('lệch', out)

    def test_custom_id_must_be_unique(self):
        self.mock('--id', 'sh-1')
        code, out, err = self.mock('--id', 'sh-1')
        self.assertEqual(code, 1)
        self.assertIn('đã tồn tại', err)

    def test_invalid_source_and_unknown_source_note(self):
        code, out, err = self.mock(source='Study Hall')
        self.assertEqual(code, 1)
        self.assertIn('--source', err)
        code, out, err = self.mock(source='newsite')
        self.assertEqual(code, 0, err)
        self.assertIn('"other"', out)

    def test_missing_domain(self):
        code, out, err = self.run_cli('mock', '--source', 'lms', '--total', '70')
        self.assertEqual(code, 1)
        self.assertIn('thiếu --people', err)


class ProjectFilesTests(unittest.TestCase):
    """Rang buoc cua chinh config.json / eco_tasks.csv / plan.csv ma lenh nhap lieu dua vao."""

    def test_schemas_match_database_design(self):
        self.assertEqual(len(pmp.SCHEMAS['errors']), 11)
        self.assertEqual(pmp.SCHEMAS['mocks'][0], 'mock_id')
        self.assertEqual(pmp.SCHEMAS['study_log'], ['date', 'minutes', 'activity', 'focus_1to5', 'task_codes'])

    def test_config_has_keys_used_by_commands(self):
        import json
        with open(os.path.join(ROOT, 'config.json'), encoding='utf-8') as f:
            cfg = json.load(f)
        for key in ('study_start', 'study_end', 'rest_day', 'sleep_warn_h', 'fatigue_warn',
                    'domain_weights', 'readiness_by_source'):
            self.assertIn(key, cfg)


if __name__ == '__main__':
    unittest.main()
