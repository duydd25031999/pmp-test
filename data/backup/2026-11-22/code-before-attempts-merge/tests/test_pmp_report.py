"""Test cho `pmp.py report` (tong quan, tien do, heatmap, so loi, on tap ngat quang, ROADMAP, quy tac), logic nam o pmp_report.py.

Dung du lieu trong bo nho (build_report la ham thuan tuy) cho phan tinh toan, va thu muc tam
cho phan CLI. KHONG doc hay ghi data/ that ngoai viec doc config.json, eco_tasks.csv, plan.csv.

Chay: python -I -m unittest discover -s tests -v
"""
import hashlib
import itertools
import json
import os
import sys
import unittest
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp  # noqa: E402
import pmp_report  # noqa: E402
from test_pmp_inputs import CliTestCase, TODAY  # noqa: E402

with open(os.path.join(ROOT, 'config.json'), encoding='utf-8') as _f:
    CFG = json.load(_f)
TASKS = pmp.read_rows(os.path.join(ROOT, 'data', 'eco_tasks.csv'))
PLAN = pmp.read_rows(os.path.join(ROOT, 'data', 'plan.csv'))
_ids = itertools.count(1)


def blank(table):
    return dict.fromkeys(pmp.SCHEMAS[table], '')


def att(d, task, correct, first=1, **kw):
    r = blank('attempts')
    # task_code, domain khong con la cot cua attempts.csv: gan tam vao dong de report() dung thanh questions
    r.update(date=d, correct=str(correct), first_attempt=str(first), round='1' if first else '2',
             item_type='mcq', question_ref='x-Q%d' % next(_ids), task_code=task)
    r.update(kw)
    return r


def questions_from(attempts):
    """Suy ra dong questions.csv tu cac dong attempts do att() tao (domain, task cua tung cau)."""
    seen = {}
    for a in attempts:
        seen.setdefault(a['question_ref'], {'question_ref': a['question_ref'], 'set_id': '', 'q_no': '', 'select_n': '',
                                            'correct_answer': '', 'tags': '', 'domain': a.get('domain', ''),
                                            'task_code': a.get('task_code', '')})
    return list(seen.values())


def many(d, task, n_correct, n_total, **kw):
    return [att(d, task, 1 if i < n_correct else 0, **kw) for i in range(n_total)]


def err(d, ref, task='BE3', cause=1, trap='', repeat=0, d2='', d7='', why='w', action='a'):
    r = blank('errors')
    r.update(attempt_ref=ref, date=d, task_code=task, root_cause=str(cause), trap_type=str(trap),
             key_phrase='k', why_best=why, action=action, repeat=str(repeat), retest_d2=d2, retest_d7=d7)
    return r


def report(today='2026-12-15', plan=None, **tables):
    inp = {
        'cfg': CFG, 'today': date.fromisoformat(today), 'tasks': TASKS,
        'plan': plan if plan is not None else PLAN,
        'attempts': [], 'errors': [],
        'generated_at': '2026-01-01T00:00:00',
    }
    inp.update(tables)
    if 'questions' not in inp:
        inp['questions'] = questions_from(inp['attempts'])
    return pmp_report.build_report(inp)


def three_domains(d='2026-12-01'):
    return many(d, 'PE1', 16, 20) + many(d, 'PR1', 14, 20) + many(d, 'BE1', 18, 20)


class EmptyDataTests(unittest.TestCase):
    def test_everything_reports_insufficient_data_without_errors(self):
        rep = report()
        self.assertEqual(rep['overview']['ri']['status'], 'insufficient_data')
        self.assertIsNone(rep['overview']['ri']['value'])
        self.assertEqual(rep['heatmap']['status'], 'insufficient_data')
        self.assertEqual(rep['priorities'], [])
        self.assertEqual(rep['errors']['status'], 'insufficient_data')
        self.assertEqual(rep['progress']['questions']['status'], 'insufficient_data')
        self.assertEqual(rep['modules_pending'], [])
        self.assertEqual(rep['review_queue']['sets']['status'], 'insufficient_data')
        self.assertEqual(rep['roadmap']['status'], 'ok')              # ROADMAP dung plan.csv nen luon co
        self.assertEqual([c['code'] for c in rep['rule_checks']], ['R1', 'R2', 'G1', 'G2'])
        self.assertNotIn('triggered', [c['status'] for c in rep['rule_checks']])
        for gone in ('mocks', 'habits', 'calibration'):               # da chuyen sang BACKLOG.md
            self.assertNotIn(gone, rep)
        self.assertIn('PMP report 15/12/2026', pmp_report.render_summary(rep))

    def test_before_study_start(self):
        rep = report(today='2026-11-10')
        self.assertIsNone(rep['overview']['day_no'])
        self.assertEqual(rep['overview']['days_left'], 69)
        self.assertIsNone(rep['progress']['today']['planned_min'])
        self.assertIsNone(rep['roadmap']['today'])
        self.assertIsNone(rep['roadmap']['current_phase'])
        self.assertEqual(set(p['status'] for p in rep['roadmap']['phases']), set(['upcoming']))


class OverviewTests(unittest.TestCase):
    def test_ri_weighted_from_domain_accuracy(self):
        rep = report(attempts=three_domains())
        ri = rep['overview']['ri']
        self.assertEqual(ri['basis'], 'attempts')
        self.assertEqual(ri['n'], 60)
        self.assertEqual([ri['by_domain'][d]['pct'] for d in ('people', 'process', 'be')], [80.0, 70.0, 90.0])
        self.assertAlmostEqual(ri['value'], 78.5, places=1)  # .33*80 + .41*70 + .26*90
        self.assertEqual(ri['band'], 'green')
        self.assertEqual(rep['overview']['domain_below_warn'], [])

    def test_only_first_attempts_count(self):
        extra = many('2026-12-02', 'PE1', 0, 30, first=0)
        rep = report(attempts=three_domains() + extra)
        self.assertEqual(rep['overview']['ri']['n'], 60)
        self.assertAlmostEqual(rep['overview']['ri']['value'], 78.5, places=1)

    def test_window_is_about_150_split_by_domain_weight_and_keeps_the_latest(self):
        old = many('2026-11-25', 'PE1', 0, 10)
        new = many('2026-12-01', 'PE1', 50, 50) + many('2026-12-01', 'PR1', 50, 50) + many('2026-12-01', 'BE1', 50, 50)
        ri = report(attempts=old + new)['overview']['ri']
        self.assertEqual(ri['window_by_domain'], {'people': 50, 'process': 62, 'be': 39})
        self.assertEqual(ri['by_domain']['people']['n'], 50)   # 10 cau cu sai nam ngoai cua so People
        self.assertEqual(ri['by_domain']['process']['n'], 50)  # chi co 50 cau Process
        self.assertEqual(ri['by_domain']['be']['n'], 39)       # cua so BE chi lay 39 cau moi nhat
        self.assertEqual(ri['n'], 139)
        self.assertEqual(ri['value'], 100.0)

    def test_ri_not_skewed_when_one_domain_was_done_in_a_block(self):
        # People lam xong truoc roi toi 200 cau Process/BE: cua so chung 150 se khong con cau People nao
        rows = (many('2026-11-10', 'PE1', 24, 40) + many('2026-11-20', 'PR1', 70, 100) + many('2026-11-25', 'BE1', 60, 100))
        ri = report(attempts=rows)['overview']['ri']
        self.assertEqual(ri['basis'], 'attempts')
        self.assertEqual((ri['by_domain']['people']['n'], ri['by_domain']['people']['pct']), (40, 60.0))
        self.assertEqual(ri['by_domain']['process']['n'], 62)
        self.assertEqual(ri['by_domain']['be']['n'], 39)

    def test_domain_below_warn_threshold(self):
        rows = many('2026-12-01', 'PE1', 12, 20) + many('2026-12-01', 'PR1', 18, 20) + many('2026-12-01', 'BE1', 18, 20)
        self.assertEqual(report(attempts=rows)['overview']['domain_below_warn'], ['people'])

    def test_ri_has_no_mock_fallback(self):
        o = report(attempts=many('2026-12-01', 'PE1', 5, 5))['overview']     # mocks.csv da bo: mock la bai test trong sets
        self.assertEqual(o['ri']['status'], 'insufficient_data')
        self.assertIsNone(o['ri']['value'])
        self.assertNotIn('latest_mock', o)

    def test_insufficient_names_the_short_domains(self):
        ri = report(attempts=many('2026-12-01', 'PE1', 25, 30))['overview']['ri']
        self.assertEqual(ri['status'], 'insufficient_data')
        self.assertIn('Process', ri['reason'])
        self.assertEqual(ri['by_domain']['people']['pct'], 83.3)  # van bao so lieu domain co du lieu

    def test_ri_delta_against_seven_days_ago(self):
        old = three_domains('2026-12-01')
        new = many('2026-12-14', 'PE1', 20, 20) + many('2026-12-14', 'PR1', 20, 20) + many('2026-12-14', 'BE1', 20, 20)
        o = report(attempts=old + new)['overview']
        self.assertEqual(o['ri_previous_week']['value'], 78.5)
        # 60 cau cu + 60 cau moi: domain = 90, 85, 95 -> .33*90 + .41*85 + .26*95 = 89.25
        self.assertAlmostEqual(o['ri']['value'], 89.25, delta=0.06)
        self.assertAlmostEqual(o['ri_delta_7d'], 10.75, delta=0.11)

    def test_band_thresholds(self):
        rules = CFG['rules']
        self.assertEqual([pmp_report.band_of(v, rules) for v in (80, 75, 74.9, 65, 64.9)],
                         ['green', 'green', 'yellow', 'yellow', 'red'])

    def test_gates_status(self):
        g = report(today='2026-12-17')['overview']['gates']
        self.assertEqual(g['G1']['status'], 'open')
        self.assertEqual(g['G1']['days_to_deadline'], 1)
        self.assertEqual(g['G2']['status'], 'upcoming')
        self.assertEqual(g['G2']['days_to'], 20)
        self.assertEqual(g['days_to_lock_deadline'], 30)
        self.assertEqual(report(today='2026-12-19')['overview']['gates']['G1']['status'], 'closed')
        self.assertEqual(report(today='2027-01-06')['overview']['gates']['G2']['status'], 'today')


class ProgressTests(unittest.TestCase):
    def test_range_expansion_in_plan_focus(self):
        self.assertEqual(pmp_report.expand_task_codes('PE4-PE6 stakeholder, PE7', set(['PE4', 'PE5', 'PE6', 'PE7'])),
                         ['PE4', 'PE5', 'PE6', 'PE7'])
        self.assertEqual(pmp_report.expand_task_codes('30 câu PR1-PR3', set(['PR1', 'PR2', 'PR3'])),
                         ['PR1', 'PR2', 'PR3'])

    def test_every_task_is_planned_in_real_plan(self):
        planned = set()
        for ph in report(today='2026-12-01')['roadmap']['phases']:
            planned |= set(ph['tasks'])
        self.assertEqual(planned, set(t['task_code'] for t in TASKS))

    def test_questions_pace(self):
        p = report(today='2026-11-25', attempts=many('2026-11-23', 'PR1', 5, 12))['progress']['questions']
        self.assertEqual(p['status'], 'ok')
        self.assertEqual(p['done'], 12)
        self.assertEqual(p['target'], {'min': 1200, 'max': 1200})
        self.assertEqual(p['expected_by_yesterday'], round(1200 * 630 / 6485.0, 1))
        self.assertNotIn('burnup', p)

    def test_progress_has_no_study_log_based_blocks(self):
        p = report(today='2026-11-24')['progress']
        for gone in ('spi', 'tasks', 'buffer', 'missed_days_last7'):    # study_log.csv da chuyen sang BACKLOG.md
            self.assertNotIn(gone, p)
        self.assertEqual(p['today']['planned_min'], 90)
        self.assertEqual(p['today']['date'], '2026-11-24')
        self.assertEqual(p['next_checkpoints'][0]['checkpoint'], 'mock')


class HeatmapTests(unittest.TestCase):
    def test_status_by_task_and_insufficient_data(self):
        rows = many('2026-12-01', 'PR1', 6, 12) + many('2026-12-01', 'BE1', 11, 12) + many('2026-12-01', 'PE1', 2, 9)
        h = report(attempts=rows)['heatmap']
        by = dict((t['task_code'], t) for t in h['tasks'])
        self.assertEqual((by['PR1']['pct'], by['PR1']['status']), (50.0, 'red'))
        self.assertEqual((by['BE1']['pct'], by['BE1']['status']), (91.7, 'ok'))
        self.assertEqual((by['PE1']['pct'], by['PE1']['status']), (None, 'insufficient_data'))
        self.assertIn('PE1', h['unmeasured_tasks'])
        self.assertEqual(h['measured_tasks'], 2)

    def test_task_window_is_last_30(self):
        rows = many('2026-12-01', 'PR1', 0, 10) + many('2026-12-02', 'PR1', 30, 30)
        by = dict((t['task_code'], t) for t in report(attempts=rows)['heatmap']['tasks'])
        self.assertEqual(by['PR1']['pct'], 100.0)
        self.assertEqual(by['PR1']['n'], 30)

    def test_priorities_ranked_by_expected_loss(self):
        rows = many('2026-12-01', 'BE1', 6, 12) + many('2026-12-01', 'PR1', 6, 12) + many('2026-12-01', 'PR2', 11, 12)
        pri = report(attempts=rows)['priorities']
        self.assertEqual([x['task_code'] for x in pri], ['PR1', 'BE1', 'PR2'])
        self.assertEqual(pri[0]['rank'], 1)
        self.assertEqual(pri[0]['weight_pct'], 4.1)          # 41% / 10 task
        self.assertEqual(pri[0]['expected_loss_pts'], 2.05)  # 4.1 * 50%
        self.assertEqual(pri[1]['weight_pct'], 3.25)         # 26% / 8 task
        self.assertEqual(pri[1]['expected_loss_pts'], 1.62)  # 3.25 * 50% = 1.625 -> 1.62 (lam tron chan)

    def test_at_most_five_priorities(self):
        rows = []
        for t in ('PR1', 'PR2', 'PR3', 'PR4', 'PR5', 'PR6', 'PR7'):
            rows += many('2026-12-01', t, 6, 12)
        self.assertEqual(len(report(attempts=rows)['priorities']), 5)

    def test_by_item_type_only(self):
        rows = (many('2026-12-01', 'PR1', 5, 10, item_type='mcq') + many('2026-12-01', 'PR2', 9, 10, item_type='multi'))
        h = report(attempts=rows)['heatmap']
        types = dict((x['value'], x['pct']) for x in h['by_item_type'])
        self.assertEqual(types, {'mcq': 50.0, 'multi': 90.0})
        self.assertNotIn('by_approach', h)                 # questions.csv khong con cot approach

    def test_unknown_task_code_is_counted_not_crashing(self):
        rep = report(attempts=many('2026-12-01', 'ZZ9', 1, 3))
        self.assertEqual(rep['data_status']['attempts_unknown_task_code'], 3)

    def test_invalid_rows_are_skipped_and_counted(self):
        bad = att('not-a-date', 'PR1', 1)
        bad2 = att('2026-12-01', 'PR1', 2)
        rep = report(attempts=[bad, bad2] + many('2026-12-01', 'PR1', 1, 1))
        self.assertEqual(rep['data_status']['invalid_rows']['attempts'], 2)


class ErrorTests(unittest.TestCase):
    def rows(self):
        return [
            err('2026-12-14', 'a-Q1', task='BE3', cause=2, trap=1, repeat=0),
            err('2026-12-14', 'a-Q2', task='BE3', cause=2, trap=1, repeat=1),
            err('2026-12-13', 'a-Q3', task='PR2', cause=3, trap=4, repeat=0),
            err('2026-12-01', 'a-Q4', task='PR2', cause=1),
        ]

    def test_pareto_mindset_and_traps(self):
        e = report(errors=self.rows())['errors']
        self.assertEqual(e['total'], 4)
        self.assertEqual([(c['cause'], c['n']) for c in e['by_cause']], [(2, 2), (1, 1), (3, 1)])
        self.assertEqual(e['by_cause'][0]['pct'], 50.0)
        self.assertEqual(e['by_cause'][-1]['cum_pct'], 100.0)
        self.assertEqual(e['mindset']['n'], 3)
        self.assertEqual(e['mindset']['pct'], 75.0)
        self.assertTrue(e['mindset']['flag'])
        self.assertEqual([(t['trap'], t['n']) for t in e['trap_breakdown']], [(1, 2), (4, 1)])

    def test_repeat_rate_last_seven_days(self):
        e = report(errors=self.rows())['errors']
        self.assertEqual(e['last7_total'], 3)  # a-Q4 cu hon 7 ngay
        self.assertEqual(e['repeat_last7']['n'], 1)
        self.assertEqual(e['repeat_last7']['pct'], 33.3)
        self.assertTrue(e['repeat_last7']['flag'])  # 33,3 > 20

    def test_top_tasks_and_domains(self):
        e = report(errors=self.rows())['errors']
        self.assertEqual([(t['task_code'], t['n']) for t in e['top_tasks']], [('BE3', 2), ('PR2', 2)])
        self.assertEqual(e['by_domain'], {'be': 2, 'process': 2})

    def test_analyzed_rate_needs_attempts(self):
        e = report(errors=self.rows())['errors']
        self.assertEqual(e['analyzed_rate']['status'], 'insufficient_data')
        attempts = [att('2026-12-13', 'PR2', 0, question_ref='a-Q3'), att('2026-12-13', 'PR2', 0, question_ref='b-Q1'),
                    att('2026-12-13', 'PR2', 1, question_ref='b-Q2')]
        e = report(errors=self.rows(), attempts=attempts)['errors']
        self.assertEqual(e['analyzed_rate'], {'status': 'ok', 'wrong_first_attempts': 2, 'logged': 1, 'pct': 50.0})

    def test_retest_counts(self):
        rows = [err('2026-12-10', 'a-Q1', d2='1'), err('2026-12-10', 'a-Q2', d2='0', d7=''),
                err('2026-12-10', 'a-Q3'), err('2026-12-14', 'a-Q4')]
        rt = report(errors=rows)['errors']['retest']
        self.assertEqual((rt['d2_recorded'], rt['d2_pass']), (2, 1))
        self.assertEqual(rt['pass_pct'], 50.0)
        self.assertEqual(rt['d2_due'], 1)   # a-Q3: D+2 = 12/12 da den han, chua ghi
        self.assertEqual(rt['d7_due'], 0)   # D+7 = 17/12 chua den

    def test_incomplete_entries_flagged(self):
        e = report(errors=[err('2026-12-14', 'a-Q1', why=''), err('2026-12-14', 'a-Q2')])['errors']
        self.assertEqual(e['incomplete_entries'], 1)


class SummaryTests(unittest.TestCase):
    def test_summary_with_full_data_mentions_each_module(self):
        rep = report(
            attempts=three_domains() + many('2026-12-01', 'PR3', 6, 12),
            errors=[err('2026-12-14', 'a-Q1', cause=2, trap=1)])
        text = pmp_report.render_summary(rep)
        for needle in ('[1 Tổng quan] RI', 'đèn xanh', '[2 Tiến độ] Câu hỏi lượt đầu', '[3 Heatmap]', 'Ưu tiên 1',
                       '[4 Sổ lỗi] 1 lỗi', '[5 Ôn tập ngắt quãng]', '[6 ROADMAP]', 'Gợi ý hôm nay: chưa có',
                       'Quy tắc kích hoạt'):
            self.assertIn(needle, text)
        for gone in ('Mock', 'Calibration', 'Thói quen', 'SPI', 'Buffer'):
            self.assertNotIn(gone, text.replace('Mock 1', '').replace('Mock 2', ''))

    def test_number_format_uses_comma(self):
        self.assertEqual(pmp_report.num(0.85, 2), '0,85')
        self.assertEqual(pmp_report.num(78.5), '78,5')
        self.assertEqual(pmp_report.num(None), '–')


def snapshot(root):
    out = {}
    for base, dirs, files in os.walk(os.path.join(root, 'data')):
        for f in files:
            p = os.path.join(base, f)
            with open(p, 'rb') as fh:
                out[os.path.relpath(p, root)] = hashlib.sha1(fh.read()).hexdigest()
    return out


class ReportCliTests(CliTestCase):
    def prepare(self):
        self.error(cause='2', trap='1', phrase='x')

    def test_report_is_read_only_and_writes_json_only_with_flag(self):
        self.prepare()
        before = snapshot(self.tmp)
        code, out, err = self.run_cli('report')
        self.assertEqual(code, 0, err)
        self.assertIn('PMP report 15/12/2026', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'out')))
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        self.assertEqual(snapshot(self.tmp), before)  # data/ khong doi mot byte
        path = os.path.join(self.tmp, 'out', 'report.json')
        with open(path, encoding='utf-8') as f:
            rep = json.load(f)
        for key in ('overview', 'progress', 'heatmap', 'priorities', 'errors', 'review_queue', 'roadmap', 'data_status'):
            self.assertIn(key, rep)
        for gone in ('mocks', 'habits', 'calibration'):
            self.assertNotIn(gone, rep)
        self.assertEqual(rep['data_status']['tables']['errors'], 1)
        self.assertEqual(rep['errors']['total'], 1)

    def test_dry_run_does_not_write_json(self):
        code, out, err = self.run_cli('report', '--json', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'out')))

    def test_custom_out_path(self):
        code, out, err = self.run_cli('report', '--json', '--out', os.path.join('out', 'x', 'r.json'))
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'out', 'x', 'r.json')))

    def test_header_mismatch_in_attempts_stops_report(self):
        with open(self.path('attempts.csv'), 'w', encoding='utf-8') as f:
            f.write('question_ref,date\nx-Q1,2026-12-01\n')
        code, out, err = self.run_cli('report')
        self.assertEqual(code, 1)
        self.assertIn('tiêu đề cột', err)

    def test_works_with_attempts_file_from_import(self):
        header = ','.join(pmp.SCHEMAS['attempts'])
        row = ','.join(['2026-12-10', 'domain-people-r1', '1', 'domain-people-Q1', '1', 'mcq', 'B', '1'])
        with open(self.path('attempts.csv'), 'w', encoding='utf-8-sig') as f:
            f.write(header + '\n' + row + '\n')
        with open(self.path('questions.csv'), 'w', encoding='utf-8-sig') as f:
            f.write(','.join(pmp.SCHEMAS['questions']) + '\n' + 'domain-people-Q1,domain-people,1,1,B,Stakeholder,people,PE1\n')
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        self.assertEqual(rep['progress']['questions']['done'], 1)

    def write_suggestion(self, text):
        os.makedirs(os.path.join(self.tmp, 'out'), exist_ok=True)
        with open(os.path.join(self.tmp, 'out', 'suggestion.md'), 'w', encoding='utf-8') as f:
            f.write(text)

    def suggestion_of_report(self):
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            return json.load(f)['roadmap']['suggestion']

    def test_suggestion_file_is_read_and_fresh_only_on_its_own_date(self):
        self.write_suggestion('date: %s\n## Hôm nay\n- Làm lại đề domain-people\n- 30 câu PR1\n## Review ROADMAP\n- Đúng tiến độ\n' % TODAY)
        sg = self.suggestion_of_report()
        self.assertTrue(sg['fresh'])
        self.assertEqual([x['title'] for x in sg['sections']], ['Hôm nay', 'Review ROADMAP'])
        self.assertEqual(sg['sections'][0]['items'], ['Làm lại đề domain-people', '30 câu PR1'])
        self.write_suggestion('date: 2026-12-14\n- cũ\n')
        sg = self.suggestion_of_report()
        self.assertFalse(sg['fresh'])
        self.assertEqual(sg['sections'][0]['items'], ['cũ'])

    def test_missing_or_malformed_suggestion_is_ignored(self):
        self.assertIsNone(self.suggestion_of_report())
        self.write_suggestion('- không có dòng date\n')
        self.assertIsNone(self.suggestion_of_report())
        self.write_suggestion('date: không-phải-ngày\n- x\n')
        self.assertIsNone(self.suggestion_of_report())

    def test_suggestion_does_not_touch_data(self):
        self.write_suggestion('date: %s\n- x\n' % TODAY)
        before = snapshot(self.tmp)
        self.run_cli('report')
        self.assertEqual(snapshot(self.tmp), before)


def sset(set_id='domain-people', n=80, status='active', title='LMS People', minutes=80):
    r = blank('sets')
    r.update(set_id=set_id, title=title, source='lms', n_questions=str(n),
             minutes='' if minutes is None else str(minutes), status=status)
    return r


def sess(set_id, rnd, d, correct, n=80, scope='full'):
    r = blank('review_sessions')
    r.update(session_id='%s-r%d' % (set_id, rnd), set_id=set_id, round=str(rnd), date=d, scope=scope,
             n_questions=str(n), n_correct=str(correct))
    return r


def sched(set_id, rnd, due, interval=3, status='pending'):
    r = blank('review_schedule')
    r.update(set_id=set_id, round=str(rnd), due_date=due, interval_days=str(interval), status=status)
    return r


def codes(rep, status='triggered'):
    return [c['code'] for c in rep['rule_checks'] if c['status'] == status]


def check(rep, code):
    return [c for c in rep['rule_checks'] if c['code'] == code][0]


class ReviewQueueTests(unittest.TestCase):
    def test_overdue_set_and_warning(self):
        rep = report(today='2026-12-10', sets=[sset()], review_sessions=[sess('domain-people', 1, '2026-12-01', 60)],
                     review_schedule=[sched('domain-people', 2, '2026-12-04')])
        sb = rep['review_queue']['sets']
        item = sb['items'][0]
        self.assertEqual(sb['status'], 'ok')
        self.assertEqual((item['rounds_done'], item['last_pct'], item['overdue_days']), (1, 75.0, 6))
        self.assertTrue(item['due_today'])
        self.assertTrue(item['overdue_warn'])
        self.assertEqual((sb['due'], sb['overdue'], sb['overdue_warn']), (['domain-people'],) * 3)
        self.assertEqual(item['next']['round'], 2)

    def test_not_due_yet_and_change_between_rounds(self):
        rep = report(today='2026-12-10', sets=[sset()],
                     review_sessions=[sess('domain-people', 1, '2026-12-01', 60), sess('domain-people', 2, '2026-12-05', 68)],
                     review_schedule=[sched('domain-people', 2, '2026-12-05', status='done'),
                                      sched('domain-people', 3, '2026-12-12', interval=7)])
        item = rep['review_queue']['sets']['items'][0]
        self.assertFalse(item['due_today'])
        self.assertEqual(item['overdue_days'], 0)
        self.assertEqual(item['change_vs_previous_round'], 10.0)  # 85% - 75%
        self.assertEqual(rep['review_queue']['sets']['due'], [])

    def test_test_minutes_per_day_for_the_last_seven_days(self):
        # phut cua mot bai test lay tu sets.minutes; moi luot lam du de trong ngay la mot lan
        rep = report(today='2026-12-10', sets=[sset('domain-people', title='LMS People', minutes=98),
                                               sset('lms-process', title='LMS Process', minutes=100),
                                               sset('no-min-1', title='No minutes', minutes=None)],
                     review_sessions=[sess('domain-people', 1, '2026-12-04', 60), sess('lms-process', 1, '2026-12-04', 60),
                                      sess('no-min-1', 1, '2026-12-08', 60),
                                      sess('lms-process', 2, '2026-12-10', 60),
                                      sess('domain-people', 1, '2026-12-03', 60)])               # 6 ngay truoc: ngoai cua so
        m = rep['review_queue']['sets']['minutes_7d']
        self.assertEqual(m['window_days'], 7)
        self.assertEqual([d['date'] for d in m['days']][0::6], ['2026-12-04', '2026-12-10'])   # 04/12 .. 10/12 ke ca hom nay
        by = dict((d['date'], d) for d in m['days'])
        self.assertEqual(by['2026-12-04']['total_min'], 198)
        self.assertEqual([(t['title'], t['minutes']) for t in by['2026-12-04']['tests']], [('LMS People', 98), ('LMS Process', 100)])
        self.assertEqual((by['2026-12-08']['total_min'], by['2026-12-08']['tests_without_minutes']), (0, 1))
        self.assertEqual(by['2026-12-08']['tests'][0]['minutes'], None)                        # chua co phut: khong bia thanh 0
        self.assertEqual(by['2026-12-06']['tests'], [])
        self.assertEqual(m['total_min'], 298)

    def test_test_minutes_count_each_full_session_and_skip_missed_only(self):
        s1, s2 = sess('domain-people', 1, '2026-12-10', 60), sess('domain-people', 2, '2026-12-10', 70)
        s3 = sess('domain-people', 2, '2026-12-10', 8, n=12, scope='missed_only')
        m = report(today='2026-12-10', sets=[sset(minutes=90)], review_sessions=[s1, s2, s3])['review_queue']['sets']['minutes_7d']
        self.assertEqual((m['days'][-1]['total_min'], m['days'][-1]['tests'][0]['sessions']), (180, 2))

    def test_test_minutes_present_even_without_sets(self):
        m = report()['review_queue']['sets']['minutes_7d']
        self.assertEqual((len(m['days']), m['total_min']), (7, 0))

    def test_not_started_and_mastered(self):
        rep = report(sets=[sset('a-1'), sset('b-1', status='mastered')])
        sb = rep['review_queue']['sets']
        self.assertEqual(sb['not_started'], ['a-1'])
        self.assertEqual(sb['mastered'], ['b-1'])

    def test_missed_only_sessions_do_not_count_as_rounds(self):
        rep = report(sets=[sset()], review_sessions=[sess('domain-people', 1, '2026-12-01', 60),
                                                     sess('domain-people', 1, '2026-12-02', 8, n=12, scope='missed_only')])
        self.assertEqual(rep['review_queue']['sets']['items'][0]['rounds_done'], 1)

    def test_question_outcomes_across_rounds(self):
        def two(ref, first, second, task='BE3'):
            return [att('2026-12-01', task, first, question_ref=ref, round='1'),
                    att('2026-12-05', task, second, first=0, question_ref=ref, round='2')]
        rows = (two('domain-people-Q1', 0, 0) + two('domain-people-Q2', 1, 0) + two('domain-people-Q3', 0, 1)
                + two('domain-people-Q4', 1, 1) + [att('2026-12-01', 'BE3', 0, question_ref='domain-people-Q5')])
        rep = report(attempts=rows, sets=[sset()])
        oc = rep['review_queue']['question_outcomes']
        self.assertEqual(oc['counts'], {'stable': 1, 'learned': 1, 'regressed': 1, 'persistent': 1})
        self.assertEqual(oc['by_set']['domain-people']['persistent'], 1)
        self.assertEqual([p['question_ref'] for p in oc['persistent']], ['domain-people-Q1'])
        self.assertNotIn('has_card', oc['persistent'][0])       # the Active Recall da chuyen sang BACKLOG.md
        self.assertNotIn('persistent_without_card', oc)

    def test_persistent_shows_answer_history_and_whether_the_same_wrong_option_was_chosen(self):
        def two(ref, a1, a2):
            return [att('2026-12-01', 'BE3', 0, question_ref=ref, round='1', answer=a1),
                    att('2026-12-05', 'BE3', 0, first=0, question_ref=ref, round='2', answer=a2)]
        rows = two('x-Q1', 'C', 'C') + two('x-Q2', 'C', 'D') + two('x-Q3', '', 'D') + two('x-Q4', 'B;D', 'B;D')
        oc = report(attempts=rows)['review_queue']['question_outcomes']
        got = dict((p['question_ref'], p) for p in oc['persistent'])
        self.assertEqual([got[k]['same_wrong_answer'] for k in ('x-Q1', 'x-Q2', 'x-Q3', 'x-Q4')],
                         [True, False, None, True])               # None = chua biet dap an luot nao do
        self.assertEqual(got['x-Q2']['answers'], ['C', 'D'])
        self.assertEqual(oc['persistent_same_wrong_answer'], 2)

    def test_longer_history_learned_when_last_two_are_right(self):
        rows = [att('2026-12-01', 'BE3', 0, question_ref='x-Q1', round='1'),
                att('2026-12-05', 'BE3', 1, first=0, question_ref='x-Q1', round='2'),
                att('2026-12-12', 'BE3', 1, first=0, question_ref='x-Q1', round='3')]
        oc = report(attempts=rows)['review_queue']['question_outcomes']
        self.assertEqual(oc['counts']['learned'], 1)

    def test_review_queue_has_only_sets_and_question_outcomes(self):
        rq = report()['review_queue']
        self.assertEqual(sorted(k for k in rq if k != 'status'), ['question_outcomes', 'sets'])


class RuleTests(unittest.TestCase):
    def test_r1_domain_below_65(self):
        rep = report(attempts=many('2026-12-01', 'PE1', 15, 30))
        self.assertIn('R1', codes(rep))
        r1_ = [t for t in rep['triggered_rules'] if t['code'] == 'R1'][0]
        self.assertEqual(r1_['domains'], ['people'])
        self.assertEqual(r1_['value'], {'people': 50.0})
        self.assertIn('50% thời gian', r1_['action'])
        self.assertEqual(check(report(attempts=many('2026-12-01', 'PE1', 24, 30)), 'R1')['status'], 'clear')
        self.assertEqual(check(report(), 'R1')['status'], 'insufficient_data')

    def test_r2_task_below_60(self):
        rep = report(attempts=many('2026-12-01', 'PR1', 6, 12) + many('2026-12-01', 'PR2', 9, 12))
        t = [x for x in rep['triggered_rules'] if x['code'] == 'R2'][0]
        self.assertEqual(t['tasks'], ['PR1'])  # 50% < 60%; PR2 = 75%
        self.assertEqual(check(report(attempts=many('2026-12-01', 'PR1', 9, 12)), 'R2')['status'], 'clear')

    def test_g1_states(self):
        low = many('2026-12-01', 'PE1', 10, 20) + many('2026-12-01', 'PR1', 10, 20) + many('2026-12-01', 'BE1', 10, 20)   # RI 50
        self.assertEqual(check(report(today='2026-12-14', attempts=low), 'G1')['status'], 'not_yet')
        self.assertIn('G1', codes(report(today='2026-12-17', attempts=low)))
        self.assertEqual(check(report(today='2026-12-19', attempts=low), 'G1')['status'], 'expired')
        self.assertEqual(check(report(today='2026-12-17'), 'G1')['status'], 'insufficient_data')
        self.assertEqual(check(report(today='2026-12-17', attempts=three_domains()), 'G1')['status'], 'clear')   # RI 78,5

    def test_g1_clear_when_ri_is_rising(self):
        old = many('2026-12-01', 'PE1', 4, 20) + many('2026-12-01', 'PR1', 4, 20) + many('2026-12-01', 'BE1', 4, 20)
        new = many('2026-12-14', 'PE1', 15, 20) + many('2026-12-14', 'PR1', 15, 20) + many('2026-12-14', 'BE1', 15, 20)
        rep = report(today='2026-12-17', attempts=old + new)
        self.assertLess(rep['overview']['ri']['value'], 60)       # van duoi 60% nhung dang tang so voi 7 ngay truoc
        self.assertGreater(rep['overview']['ri_delta_7d'], 0)
        self.assertEqual(check(rep, 'G1')['status'], 'clear')

    def test_g1_action_mentions_free_deadline(self):
        low = many('2026-12-01', 'PE1', 10, 20) + many('2026-12-01', 'PR1', 10, 20) + many('2026-12-01', 'BE1', 10, 20)
        t = [x for x in report(today='2026-12-17', attempts=low)['triggered_rules'] if x['code'] == 'G1'][0]
        self.assertIn('2026-12-18', t['action'])
        self.assertEqual(t['days_to_deadline'], 1)

    def test_g2_states(self):
        low = many('2026-12-01', 'PE1', 12, 20) + many('2026-12-01', 'PR1', 12, 20) + many('2026-12-01', 'BE1', 12, 20)   # RI 60
        self.assertEqual(check(report(today='2027-01-05', attempts=low), 'G2')['status'], 'not_yet')
        g2 = [t for t in report(today='2027-01-06', attempts=low)['triggered_rules'] if t['code'] == 'G2'][0]
        self.assertTrue(g2['value']['ri_below_yellow'])
        self.assertIn('US$70', g2['action'])
        self.assertEqual(g2['days_to_lock_deadline'], 10)
        floor = many('2026-12-01', 'PE1', 12, 20) + many('2026-12-01', 'PR1', 19, 20) + many('2026-12-01', 'BE1', 19, 20)
        t = [x for x in report(today='2027-01-06', attempts=floor)['triggered_rules'] if x['code'] == 'G2'][0]
        self.assertFalse(t['value']['ri_below_yellow'])               # RI 83,5 nhung People 60% duoi san 65%
        self.assertEqual(t['value']['domains_below_floor'], ['people'])
        self.assertEqual(check(report(today='2027-01-06', attempts=three_domains()), 'G2')['status'], 'clear')
        self.assertEqual(check(report(today='2027-01-17', attempts=low), 'G2')['status'], 'expired')
        self.assertEqual(check(report(today='2027-01-06'), 'G2')['status'], 'insufficient_data')

    def test_every_rule_is_checked_once(self):
        self.assertEqual([c['code'] for c in report()['rule_checks']], ['R1', 'R2', 'G1', 'G2'])
        for gone in ('R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9'):         # chuyen sang BACKLOG.md (R9 bo)
            self.assertNotIn(gone, pmp_report.RULE_TEXT)


class RoadmapTests(unittest.TestCase):
    def test_phases_follow_the_plan_and_status_by_date(self):
        rm = report(today='2026-12-01')['roadmap']
        self.assertEqual(rm['status'], 'ok')
        self.assertEqual(len(rm['phases']), 6)
        self.assertEqual(rm['phases'][0]['phase'], 'P1 Process I')
        self.assertEqual([p['status'] for p in rm['phases']], ['done', 'current'] + ['upcoming'] * 4)
        self.assertEqual(rm['current_phase'], 'P2 Process II')
        first = rm['phases'][0]
        self.assertEqual((first['start'], first['end'], first['days'], first['day_from'], first['day_to']),
                         ('2026-11-21', '2026-11-27', 7, 1, 7))
        self.assertEqual(sum(p['planned_min'] for p in rm['phases']), 6485)
        self.assertEqual((rm['total_days'], rm['day_no']), (57, 11))

    def test_phase_tasks_weak_and_measured_come_from_the_heatmap(self):
        rm = report(today='2026-12-01', attempts=many('2026-11-30', 'PR6', 3, 12))['roadmap']
        p2 = rm['phases'][1]
        self.assertIn('PR6', p2['tasks'])
        self.assertEqual(p2['tasks_measured'], ['PR6'])
        self.assertEqual(p2['tasks_weak'], ['PR6'])               # 25% < 65%
        self.assertEqual(rm['phases'][0]['tasks_measured'], [])

    def test_questions_per_phase_and_before_study_start(self):
        rows = many('2026-11-23', 'PR1', 5, 12) + many('2026-11-10', 'PR1', 5, 5)
        rm = report(today='2026-11-25', attempts=rows)['roadmap']
        p1 = rm['phases'][0]
        self.assertEqual(p1['questions']['done'], 12)
        self.assertEqual(p1['questions']['expected'], int(round(1200 * 930 / 6485.0)))
        self.assertEqual(rm['questions']['before_study_start'], 5)
        self.assertEqual(rm['questions']['done'], 17)

    def test_milestones_are_upcoming_only_sorted_and_numbered(self):
        rm = report(today='2026-12-17')['roadmap']
        dates = [m['date'] for m in rm['milestones']]
        self.assertEqual(dates, sorted(dates))
        self.assertTrue(all(d >= '2026-12-17' for d in dates))
        labels = [m['label'] for m in rm['milestones']]
        self.assertIn('Mock 2', labels)
        self.assertNotIn('Mock 1', labels)                       # 12/12 da qua
        g1 = [m for m in rm['milestones'] if m['label'].startswith('G1')][0]
        self.assertEqual((g1['date'], g1['days_to']), ('2026-12-17', 0))   # cong dang mo: tinh tu hom nay
        self.assertEqual(rm['milestones'][-1]['kind'], 'exam')

    def test_today_next_days_and_reviews_due(self):
        rep = report(today='2026-12-10', sets=[sset()], review_sessions=[sess('domain-people', 1, '2026-12-01', 60)],
                     review_schedule=[sched('domain-people', 2, '2026-12-04')], errors=[err('2026-12-07', 'a-Q1')])
        rm = rep['roadmap']
        self.assertEqual(rm['today']['date'], '2026-12-10')
        self.assertEqual([d['date'] for d in rm['next_days']], ['2026-12-11', '2026-12-12', '2026-12-13'])
        self.assertEqual(rm['next_days'][1]['checkpoint'], 'mock')
        self.assertEqual(rm['reviews_due']['sets_due'], ['domain-people'])
        self.assertEqual(rm['reviews_due']['sets_overdue'], ['domain-people'])
        self.assertEqual((rm['reviews_due']['errors_retest_d2'], rm['reviews_due']['errors_retest_d7']), (1, 0))

    def test_focus_now_and_triggered_rules_follow_the_dashboard(self):
        rep = report(attempts=many('2026-12-01', 'PR1', 3, 12) + many('2026-12-01', 'PR2', 9, 12))
        rm = rep['roadmap']
        self.assertEqual([x['task_code'] for x in rm['focus_now']], ['PR1', 'PR2'])
        self.assertIn('R2', rm['rules_triggered'])

    def test_suggestion_passthrough_marks_freshness(self):
        sug = {'date': '2026-12-15', 'sections': [{'title': 'Hôm nay', 'items': ['x']}]}
        self.assertTrue(report(suggestion=sug)['roadmap']['suggestion']['fresh'])
        self.assertFalse(report(today='2026-12-16', suggestion=sug)['roadmap']['suggestion']['fresh'])
        self.assertIsNone(report()['roadmap']['suggestion'])

    def test_empty_plan_is_insufficient(self):
        self.assertEqual(report(plan=[])['roadmap']['status'], 'insufficient_data')


class TodoTests(unittest.TestCase):
    """To-do 7 ngay cua ROADMAP: tu plan.csv va review_schedule.csv, kem viec qua han, xong = da tich hoac lich da `done`."""

    def todo(self, today='2026-12-15', **kw):
        return report(today=today, **kw)['roadmap']['todo']

    def keys(self, td, **flt):
        return [it['key'] for it in td['items'] if all(it[k] == v for k, v in flt.items())]

    def test_window_is_today_plus_six_days_and_comes_from_plan_and_schedule(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-21'), sched('b', 2, '2026-12-22')])
        self.assertEqual((td['from'], td['to'], td['days']), ('2026-12-15', '2026-12-21', 7))
        in_window = [r['date'] for r in PLAN if '2026-12-15' <= r['date'] <= '2026-12-21' and r['planned_min'] != '0']
        got = [it['date'] for it in td['items'] if not it['overdue'] and it['kind'] == 'plan']
        self.assertEqual(got, in_window)
        self.assertIn('review:a:2', self.keys(td))
        self.assertNotIn('review:b:2', self.keys(td))                                   # han 22/12: ngoai 7 ngay
        first = [it for it in td['items'] if it['key'] == 'plan:2026-12-15'][0]
        self.assertEqual((first['kind'], first['minutes'], first['day_no'], first['done'], first['overdue']),
                         ('plan', 90, 25, False, False))

    def test_overdue_work_is_listed_until_it_is_done(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-10'), sched('c', 3, '2026-12-13', status='done')])
        late = [it for it in td['items'] if it['overdue']]
        past_plan = [r for r in PLAN if r['date'] < '2026-12-15' and r['planned_min'] != '0']
        self.assertEqual(len(late), len(past_plan) + 1)                                 # moi ngay plan da qua chua tich + de a
        a = [it for it in late if it['key'] == 'review:a:2'][0]
        self.assertEqual(a['days_late'], 5)
        self.assertEqual(td['overdue'], len(late))
        self.assertNotIn('review:c:3', self.keys(td))                                    # da xong va da qua han thi het hien
        self.assertEqual(sorted(it['date'] for it in late), [it['date'] for it in late])  # qua han xep theo ngay, cu truoc

    def test_ticks_close_items_and_only_todays_and_future_done_items_stay_listed(self):
        ticks = {'plan:2026-12-01': '2026-12-01', 'plan:2026-12-15': '2026-12-15', 'plan:2026-12-16': '2026-12-15'}
        td = self.todo(todo_done=ticks)
        self.assertNotIn('plan:2026-12-01', self.keys(td))                              # da xong, da qua: het hien
        done = self.keys(td, done=True)
        self.assertEqual(sorted(done), ['plan:2026-12-15', 'plan:2026-12-16'])
        self.assertEqual((td['done'], td['open']), (2, len(td['items']) - 2))

    def test_review_row_done_is_done_without_a_tick(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-16', status='done'), sched('a', 3, '2026-12-20')])
        by = dict((it['key'], it) for it in td['items'])
        self.assertTrue(by['review:a:2']['done'])
        self.assertFalse(by['review:a:3']['done'])
        self.assertEqual(by['review:a:3']['text'], 'Làm lại đề a lượt 3')

    def test_set_minutes_come_from_sets(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-16')], sets=[sset('a', minutes=45)])
        self.assertEqual([it for it in td['items'] if it['key'] == 'review:a:2'][0]['minutes'], 45)

    def test_zero_minute_buffer_days_are_not_work(self):
        td = self.todo(today='2026-12-24')                                                # 25/12 va 31/12 la ngay du phong 0 phut
        self.assertNotIn('plan:2026-12-25', self.keys(td))
        self.assertIn('plan:2026-12-24', self.keys(td))

    def test_buffer_day_with_minutes_is_work_and_flagged(self):
        td = self.todo(today='2026-12-04')                                                # 04/12 da dung de bu: 50 phut
        it = [x for x in td['items'] if x['key'] == 'plan:2026-12-04'][0]
        self.assertEqual((it['minutes'], it['is_buffer']), (50, True))

    def test_window_length_comes_from_config(self):
        cfg = dict(CFG, todo_window_days=3)
        inp = {'cfg': cfg, 'today': date(2026, 12, 15), 'tasks': TASKS, 'plan': PLAN, 'attempts': [], 'errors': [],
               'questions': [], 'generated_at': '2026-01-01T00:00:00'}
        td = pmp_report.build_report(inp)['roadmap']['todo']
        self.assertEqual((td['to'], td['days']), ('2026-12-17', 3))

    def test_key_is_safe_inside_an_html_comment(self):
        k = pmp_report.todo_key('review', 'a b-->x"y', 2)
        self.assertEqual(k, 'review:a%20b--%3Ex%22y:2')
        self.assertRegex(k, r'^[A-Za-z0-9_.:%-]+$')
        self.assertEqual(pmp_report.todo_key('plan', '2026-12-15'), 'plan:2026-12-15')

    def test_todo_is_in_the_text_summary(self):
        self.assertIn('To-do 7 ngày tới (15/12/2026 đến 21/12/2026)', pmp_report.render_summary(report()))


if __name__ == '__main__':
    unittest.main()
