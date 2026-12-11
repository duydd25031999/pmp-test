"""Test cho `pmp.py report` (module 1-5), logic nam o pmp_report.py.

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
    # task_code, domain, approach khong con la cot cua attempts.csv: gan tam vao dong de report() dung thanh questions
    r.update(date=d, correct=str(correct), first_attempt=str(first), round='1' if first else '2',
             item_type='mcq', question_ref='x-Q%d' % next(_ids), task_code=task, approach='agile')
    r.update(kw)
    return r


def questions_from(attempts):
    """Suy ra dong questions.csv tu cac dong attempts do att() tao (domain, task, approach cua tung cau)."""
    seen = {}
    for a in attempts:
        seen.setdefault(a['question_ref'], {'question_ref': a['question_ref'], 'set_id': '', 'q_no': '', 'select_n': '',
                                            'correct_answer': '', 'tags': '', 'domain': a.get('domain', ''),
                                            'task_code': a.get('task_code', ''), 'approach': a.get('approach', '')})
    return list(seen.values())


def many(d, task, n_correct, n_total, **kw):
    return [att(d, task, 1 if i < n_correct else 0, **kw) for i in range(n_total)]


def log(d, minutes, focus, tasks='', activity='questions'):
    r = blank('study_log')
    r.update(date=d, minutes=str(minutes), activity=activity, focus_1to5=str(focus), task_codes=tasks)
    return r


def err(d, ref, task='BE3', cause=1, trap='', repeat=0, d2='', d7='', why='w', action='a'):
    r = blank('errors')
    r.update(attempt_ref=ref, date=d, task_code=task, root_cause=str(cause), trap_type=str(trap),
             key_phrase='k', why_best=why, action=action, repeat=str(repeat), retest_d2=d2, retest_d7=d7)
    return r


def mock(mid, d, total, people, process, be, source='study_hall', **kw):
    r = blank('mocks')
    r.update(mock_id=mid, date=d, source=source, total_pct=str(total), people_pct=str(people),
             process_pct=str(process), be_pct=str(be))
    alias = {'s1': 'sec_per_q_s1', 's2': 'sec_per_q_s2', 's3': 'sec_per_q_s3', 'predictive': 'predictive_pct',
             'agile': 'agile_pct', 'hybrid': 'hybrid_pct', 'energy': 'energy_pre'}
    r.update(dict((alias.get(k, k), str(v)) for k, v in kw.items()))
    return r


def report(today='2026-12-15', plan=None, **tables):
    inp = {
        'cfg': CFG, 'today': date.fromisoformat(today), 'tasks': TASKS,
        'plan': plan if plan is not None else PLAN,
        'study_log': [], 'attempts': [], 'errors': [], 'mocks': [],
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
        self.assertEqual(rep['mocks']['status'], 'insufficient_data')
        self.assertEqual(rep['errors']['status'], 'insufficient_data')
        self.assertEqual(rep['progress']['questions']['status'], 'insufficient_data')
        self.assertEqual(rep['modules_pending'], [])
        self.assertEqual(rep['review_queue']['sets']['status'], 'insufficient_data')
        self.assertEqual(rep['habits']['status'], 'insufficient_data')
        self.assertEqual(rep['calibration']['status'], 'insufficient_data')
        self.assertEqual(len(rep['rule_checks']), 11)
        self.assertNotIn('triggered', [c['status'] for c in rep['rule_checks'] if c['code'] in ('R1', 'R2', 'R4', 'R5', 'R8', 'R9')])
        self.assertIn('PMP report 15/12/2026', pmp_report.render_summary(rep))

    def test_before_study_start(self):
        rep = report(today='2026-11-10')
        self.assertIsNone(rep['overview']['day_no'])
        self.assertEqual(rep['overview']['days_left'], 69)
        self.assertIsNone(rep['progress']['spi']['value'])
        self.assertEqual(rep['progress']['tasks']['burndown'], [])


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

    def test_falls_back_to_latest_mock_when_attempts_too_few(self):
        rep = report(attempts=many('2026-12-01', 'PE1', 5, 5),
                     mocks=[mock('mock-1', '2026-12-12', 68, 70, 60, 80)])
        ri = rep['overview']['ri']
        self.assertEqual(ri['basis'], 'latest_mock')
        self.assertEqual(ri['mock_id'], 'mock-1')
        self.assertAlmostEqual(ri['value'], 68.5, places=1)  # .33*70 + .41*60 + .26*80
        self.assertEqual(ri['band'], 'yellow')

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

    def test_latest_mock_checked_against_source_threshold(self):
        rep = report(mocks=[mock('mock-1', '2026-12-12', 62, 70, 58, 60)])
        lm = rep['overview']['latest_mock']
        self.assertEqual((lm['total_threshold'], lm['domain_floor']), (65, 60))
        self.assertFalse(lm['meets_total'])
        self.assertEqual(lm['domains_below_floor'], ['process'])
        self.assertFalse(lm['meets_floor'])

    def test_unknown_source_uses_other_threshold(self):
        lm = report(mocks=[mock('mock-1', '2026-12-12', 74, 80, 80, 80, source='newsite')])['overview']['latest_mock']
        self.assertEqual(lm['source_rule'], 'other')
        self.assertEqual(lm['total_threshold'], 75)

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
    def test_spi_uses_effective_minutes_through_yesterday(self):
        logs = [log('2026-11-21', 210, 5), log('2026-11-22', 105, 4),
                log('2026-11-25', 500, 5)]  # hom nay: khong tinh vao SPI
        p = report(today='2026-11-25', study_log=logs)['progress']
        self.assertEqual(p['spi']['planned_min_cum'], 600)       # 210 + 210 + 90 + 90
        self.assertEqual(p['spi']['effective_min_cum'], 294.0)   # 210 + 105 * 4 / 5
        self.assertEqual(p['spi']['value'], 0.49)
        self.assertTrue(p['spi']['below_warn'])
        self.assertTrue(p['spi']['behind_over_threshold'])
        self.assertEqual(p['today']['logged_min'], 500)
        self.assertEqual(p['as_of'], '2026-11-24')

    def test_spi_ok_when_on_plan_and_series_has_seven_days(self):
        logs = [log('2026-11-%d' % d, m, 5) for d, m in
                ((21, 210), (22, 210), (23, 90), (24, 90), (25, 90), (26, 90), (27, 90), (28, 210))]
        p = report(today='2026-11-29', study_log=logs)['progress']
        self.assertEqual(p['spi']['value'], 1.0)
        self.assertFalse(p['spi']['below_warn'])
        self.assertEqual(len(p['spi']['series_last7']), 7)
        self.assertEqual(p['spi']['series_last7'][-1]['date'], '2026-11-28')

    def test_study_before_start_date_not_counted(self):
        p = report(today='2026-11-23', study_log=[log('2026-11-10', 300, 5)])['progress']
        self.assertEqual(p['spi']['effective_min_cum'], 0)

    def test_task_coverage_and_behind_tasks(self):
        p = report(today='2026-11-25', study_log=[log('2026-11-21', 60, 4, 'PR1;PR2')])['progress']['tasks']
        self.assertEqual(p['covered'], 2)
        self.assertEqual(p['planned_covered_by_yesterday'], 3)  # PR1, PR2, PR3
        self.assertEqual(p['behind_tasks'], ['PR3'])
        last = p['burndown'][-1]
        self.assertEqual((last['planned_remaining'], last['actual_remaining']), (26 - 4, 24))  # ke hoach den 25/11: PR1-PR4

    def test_range_expansion_in_plan_focus(self):
        self.assertEqual(pmp_report.expand_task_codes('PE4-PE6 stakeholder, PE7', set(['PE4', 'PE5', 'PE6', 'PE7'])),
                         ['PE4', 'PE5', 'PE6', 'PE7'])
        self.assertEqual(pmp_report.expand_task_codes('30 câu PR1-PR3', set(['PR1', 'PR2', 'PR3'])),
                         ['PR1', 'PR2', 'PR3'])

    def test_every_task_is_planned_in_real_plan(self):
        p = report(today='2027-01-16')['progress']['tasks']
        self.assertEqual(p['not_in_plan'], [])

    def test_questions_burnup(self):
        p = report(today='2026-11-25', attempts=many('2026-11-23', 'PR1', 5, 12))['progress']['questions']
        self.assertEqual(p['status'], 'ok')
        self.assertEqual(p['done'], 12)
        self.assertEqual(p['target'], {'min': 1200, 'max': 1200})
        self.assertEqual(p['expected_by_yesterday'], round(1200 * 600 / 6375.0, 1))
        self.assertEqual(p['burnup'][-1]['done'], 12)

    def test_buffer_consumed_by_studying_on_buffer_day(self):
        b = report(today='2026-12-05', study_log=[log('2026-12-04', 60, 3)])['progress']['buffer']
        self.assertEqual((b['total'], b['used_by_study'], b['remaining']), (5, 1, 4))
        self.assertFalse(b['warn_low_before_check_day'])
        self.assertEqual(b['upcoming_dates'], ['2026-12-11', '2026-12-25', '2026-12-31', '2027-01-01'])

    def test_buffer_low_warning_before_d42(self):
        logs = [log(d, 30, 3) for d in ('2026-12-04', '2026-12-11', '2026-12-25')]
        b = report(today='2026-12-30', study_log=logs)['progress']['buffer']
        self.assertEqual(b['remaining'], 2)
        self.assertTrue(b['warn_low_before_check_day'])

    def test_buffer_converted_by_plan_changes(self):
        plan = [dict(r) for r in PLAN]
        for r in plan:
            if r['date'] == '2026-12-04':
                r['is_buffer'] = '0'
        b = report(today='2026-12-05', plan=plan)['progress']['buffer']
        self.assertEqual((b['converted_to_study_days'], b['consumed'], b['remaining']), (1, 1, 4))

    def test_mock_day_is_not_missed_but_flagged_until_logged(self):
        m = [mock('mock-1', '2026-12-12', 70, 70, 70, 70)]
        p = report(today='2026-12-13', mocks=m, study_log=[log('2026-12-11', 30, 3)])['progress']
        self.assertNotIn('2026-12-12', p['missed_days_last7'])
        self.assertEqual(p['mock_days_without_log'], ['2026-12-12'])
        p = report(today='2026-12-13', mocks=m, study_log=[log('2026-12-12', 240, 4, activity='mock')])['progress']
        self.assertEqual(p['mock_days_without_log'], [])
        self.assertEqual(p['spi']['effective_min_cum'], 192.0)  # 240 * 4 / 5 tu `log --activity mock`

    def test_missed_days_and_today_block(self):
        p = report(today='2026-11-24', study_log=[log('2026-11-22', 60, 3)])['progress']
        self.assertEqual(p['missed_days_last7'], ['2026-11-21', '2026-11-23'])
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

    def test_by_approach_and_item_type(self):
        rows = (many('2026-12-01', 'PR1', 5, 10, approach='predictive', item_type='mcq')
                + many('2026-12-01', 'PR2', 9, 10, approach='agile', item_type='multi'))
        h = report(attempts=rows)['heatmap']
        approach = dict((x['value'], x) for x in h['by_approach'])
        self.assertEqual(approach['predictive']['pct'], 50.0)
        self.assertEqual(approach['agile']['pct'], 90.0)
        self.assertEqual(approach['hybrid']['status'], 'insufficient_data')
        types = dict((x['value'], x['pct']) for x in h['by_item_type'])
        self.assertEqual(types, {'mcq': 50.0, 'multi': 90.0})

    def test_unknown_task_code_is_counted_not_crashing(self):
        rep = report(attempts=many('2026-12-01', 'ZZ9', 1, 3))
        self.assertEqual(rep['data_status']['attempts_unknown_task_code'], 3)

    def test_invalid_rows_are_skipped_and_counted(self):
        bad = att('not-a-date', 'PR1', 1)
        bad2 = att('2026-12-01', 'PR1', 2)
        rep = report(attempts=[bad, bad2] + many('2026-12-01', 'PR1', 1, 1))
        self.assertEqual(rep['data_status']['invalid_rows']['attempts'], 2)


class MockTests(unittest.TestCase):
    def test_items_delta_pace_and_time_limit(self):
        rows = [mock('mock-1', '2026-12-12', 60, 60, 60, 60, s1=70, s2=75, s3=85, predictive=70, agile=58, hybrid=56),
                mock('mock-2', '2026-12-20', 71, 70, 72, 71, s1=72, s2=74, s3=76)]
        m = report(today='2026-12-21', mocks=rows)['mocks']
        self.assertEqual(m['count'], 2)
        first, second = m['items']
        self.assertTrue(first['over_time_limit'])  # 85 giay/cau > 80
        self.assertEqual(first['section3_vs_section1_pace'], 1.21)
        self.assertEqual(first['agile_hybrid_vs_predictive_gap'], 13.0)
        self.assertIsNone(first['delta_total_vs_previous'])
        self.assertEqual(second['delta_total_vs_previous'], 11.0)
        self.assertFalse(second['over_time_limit'])
        self.assertIsNone(second['agile_hybrid_vs_predictive_gap'])
        self.assertEqual(m['latest']['mock_id'], 'mock-2')
        self.assertEqual(m['section_accuracy']['status'], 'insufficient_data')
        self.assertEqual(m['time_limit_sec_per_q'], 80.0)

    def test_missing_planned_mock(self):
        m = report(today='2026-12-13')['mocks']
        self.assertEqual(m['missing_planned'], ['2026-12-12'])
        m = report(today='2026-12-13', mocks=[mock('mock-1', '2026-12-12', 70, 70, 70, 70)])['mocks']
        self.assertEqual(m['missing_planned'], [])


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
            study_log=[log('2026-12-14', 90, 4, 'PR3')],
            errors=[err('2026-12-14', 'a-Q1', cause=2, trap=1)],
            mocks=[mock('mock-1', '2026-12-12', 72, 80, 70, 90)])
        text = pmp_report.render_summary(rep)
        for needle in ('[1 Tổng quan] RI', 'đèn xanh', '[2 Tiến độ] SPI', '[3 Heatmap]', 'Ưu tiên 1',
                       '[4 Mock] 1 bài', '[5 Sổ lỗi] 1 lỗi', '[6 Ôn tập ngắt quãng]', '[7 Thói quen]',
                       '[8 Calibration]', 'Quy tắc kích hoạt'):
            self.assertIn(needle, text)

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
        self.log('--tasks', 'PR1')
        self.error(cause='2', trap='1', phrase='x')
        self.run_cli('mock', '--source', 'lms', '--total', '70', '--people', '70', '--process', '70', '--be', '70',
                     '--date', '2026-12-12')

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
        for key in ('overview', 'progress', 'heatmap', 'priorities', 'mocks', 'errors', 'data_status'):
            self.assertIn(key, rep)
        self.assertEqual(rep['data_status']['tables']['errors'], 1)
        self.assertEqual(rep['overview']['latest_mock']['mock_id'], 'mock-1')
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
        row = ','.join(['2026-12-10', 'domain-people-r1', '1', 'domain-people-Q1', '1', 'mcq', 'B', '1', '60', '3', 'none', 'none'])
        with open(self.path('attempts.csv'), 'w', encoding='utf-8-sig') as f:
            f.write(header + '\n' + row + '\n')
        with open(self.path('questions.csv'), 'w', encoding='utf-8-sig') as f:
            f.write(','.join(pmp.SCHEMAS['questions']) + '\n' + 'domain-people-Q1,domain-people,1,1,B,Stakeholder,people,PE1\n')
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        self.assertEqual(rep['progress']['questions']['done'], 1)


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


def card(cid, task='PR5', due='2026-12-10', box=1, ref='', created='2026-12-01', last=''):
    r = blank('cards')
    r.update(card_id=cid, task_code=task, source_ref=ref, origin='manual', created=created, front='f',
             back='b', box=str(box), last_review=last, next_due=due)
    return r


def creview(cid, d, result):
    r = blank('card_reviews')
    r.update(card_id=cid, date=d, result=str(result))
    return r


def well(d, sleep=7, fatigue=2, work='M'):
    r = blank('wellbeing')
    r.update(date=d, sleep_h=str(sleep), fatigue_1to5=str(fatigue), work_load=work)
    return r


def adj(d, rule, approved=1):
    r = blank('adjustments')
    r.update(date=d, rule_code=rule, approved=str(approved))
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
        rep = report(attempts=rows, sets=[sset()], cards=[card('c-1', ref='domain-people-Q1')])
        oc = rep['review_queue']['question_outcomes']
        self.assertEqual(oc['counts'], {'stable': 1, 'learned': 1, 'regressed': 1, 'persistent': 1})
        self.assertEqual(oc['by_set']['domain-people']['persistent'], 1)
        self.assertEqual([p['question_ref'] for p in oc['persistent']], ['domain-people-Q1'])
        self.assertTrue(oc['persistent'][0]['has_card'])
        self.assertEqual(oc['persistent_without_card'], 0)

    def test_persistent_without_card(self):
        rows = [att('2026-12-01', 'BE3', 0, question_ref='x-Q1', round='1'),
                att('2026-12-05', 'BE3', 0, first=0, question_ref='x-Q1', round='2')]
        oc = report(attempts=rows)['review_queue']['question_outcomes']
        self.assertEqual(oc['persistent_without_card'], 1)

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

    def test_cards_due_overdue_retention_and_daily_volume(self):
        cards = [card('c-%d' % i, due='2026-12-01') for i in range(25)] + [card('c-x', due='2026-12-10'),
                                                                           card('c-y', due='2026-12-20', box=3)]
        reviews = [creview('c-x', '2026-12-09', 1), creview('c-x', '2026-12-08', 1), creview('c-1', '2026-12-08', 0),
                   creview('c-2', '2026-11-01', 0)]  # cu hon 14 ngay: khong tinh
        c = report(today='2026-12-10', cards=cards, card_reviews=reviews)['review_queue']['cards']
        self.assertEqual((c['total'], c['due'], c['overdue']), (27, 26, 25))
        self.assertTrue(c['overdue_exceeds_daily_volume'])
        self.assertEqual(c['retention']['reviews'], 3)
        self.assertEqual(c['retention']['pct'], 66.7)
        self.assertTrue(c['retention']['flag'])
        self.assertEqual(c['boxes']['3'], 1)

    def test_no_cards_is_insufficient(self):
        self.assertEqual(report()['review_queue']['cards']['status'], 'insufficient_data')

    def test_confident_wrong_queue(self):
        rows = [att('2026-12-10', 'BE3', 0, question_ref='a-Q1', confidence='5'),
                att('2026-12-10', 'BE3', 0, question_ref='a-Q2', confidence='4'),
                att('2026-12-10', 'BE3', 0, question_ref='a-Q3', confidence='2'),
                att('2026-12-14', 'BE3', 0, question_ref='a-Q4', confidence='5'),
                att('2026-12-10', 'BE3', 1, question_ref='a-Q5', confidence='5')]
        errors = [err('2026-12-10', 'a-Q1', d2='1'), err('2026-12-10', 'a-Q2')]
        cw = report(today='2026-12-15', attempts=rows, errors=errors)['review_queue']['confident_wrong']
        self.assertEqual(cw['confident_wrong_total'], 3)
        by = dict((q['question_ref'], q) for q in cw['queue'])
        self.assertNotIn('a-Q1', by)              # D+2 da lam, D+7 (17/12) chua den han
        self.assertEqual(by['a-Q2']['retest_due'], 'd2')
        self.assertTrue(by['a-Q2']['in_error_log'])
        self.assertFalse(by['a-Q4']['in_error_log'])  # chua co trong so loi
        self.assertEqual(cw['not_in_error_log'], 1)


class HabitsTests(unittest.TestCase):
    def test_active_share_flag_only_from_week_3(self):
        logs = [log('2026-12-08', 60, 3, activity='read'), log('2026-12-09', 60, 3, activity='questions')]
        a = report(today='2026-12-10', study_log=logs)['habits']['study']['active_share']
        self.assertEqual(a['last7_pct'], 50.0)
        self.assertEqual(a['week_now'], 3)
        self.assertTrue(a['flag'])
        a = report(today='2026-11-25', study_log=logs)['habits']['study']['active_share']
        self.assertEqual(a['week_now'], 1)
        self.assertFalse(a['flag'])

    def test_streak_counts_from_today_or_yesterday(self):
        logs = [log('2026-12-%02d' % d, 30, 3) for d in (5, 8, 9)]
        s = report(today='2026-12-10', study_log=logs)['habits']['study']
        self.assertEqual(s['streak_days'], 2)   # chua hoc hom nay: dem tu hom qua
        self.assertEqual(s['longest_streak_days'], 2)
        s = report(today='2026-12-09', study_log=logs)['habits']['study']
        self.assertEqual(s['streak_days'], 2)
        s = report(today='2026-12-12', study_log=logs)['habits']['study']
        self.assertEqual(s['streak_days'], 0)

    def test_weekly_and_last7_totals(self):
        logs = [log('2026-11-21', 100, 5), log('2026-12-08', 60, 2, activity='anki')]
        s = report(today='2026-12-10', study_log=logs)['habits']['study']
        self.assertEqual([w['week'] for w in s['weekly']], [1, 3])
        self.assertEqual(s['last7']['minutes'], 60)
        self.assertEqual(s['last7']['effective_min'], 24.0)
        self.assertEqual(s['total_min'], 160)

    def test_wellbeing_summary_and_fatigue_run(self):
        wb = [well('2026-12-08', sleep=7, fatigue=2), well('2026-12-09', sleep=5, fatigue=4, work='H'),
              well('2026-12-10', sleep=6.5, fatigue=5, work='H')]
        w = report(today='2026-12-10', wellbeing=wb)['habits']['wellbeing']
        self.assertEqual(w['last7']['short_sleep_days'], 1)
        self.assertEqual(w['last7']['high_fatigue_days'], 2)
        self.assertEqual(w['high_fatigue_run_days'], 2)
        self.assertEqual(w['last7']['avg_sleep_h'], 6.17)
        self.assertEqual(w['last7']['work_load_counts'], {'M': 1, 'H': 2})

    def test_stale_fatigue_run_is_not_current(self):
        wb = [well('2026-12-01', fatigue=5), well('2026-12-02', fatigue=5)]
        self.assertEqual(report(today='2026-12-10', wellbeing=wb)['habits']['wellbeing']['high_fatigue_run_days'], 0)


class CalibrationTests(unittest.TestCase):
    def rows(self):
        return many('2026-12-01', 'PR1', 14, 20, confidence='5') + many('2026-12-01', 'PR1', 8, 10, confidence='2')

    def test_matrix_bias_and_brier(self):
        c = report(attempts=self.rows())['calibration']
        self.assertEqual(c['n'], 30)
        self.assertEqual(c['matrix']['confident_wrong'], {'n': 6, 'pct': 20.0})
        self.assertEqual(c['matrix']['confident_right']['n'], 14)
        self.assertEqual(c['matrix']['unsure_wrong']['n'], 2)
        self.assertEqual(c['overconfident_wrong_pct'], 20.0)
        self.assertTrue(c['overconfident_flag'])
        self.assertEqual(c['bias_pts'], 3.3)  # 76.7% tu tin - 73.3% dung
        self.assertFalse(c['bias_flag'])
        self.assertEqual(c['brier'], 0.288)
        self.assertEqual(c['accuracy_pct'], 73.3)
        self.assertEqual([b['n'] for b in c['by_confidence']], [0, 10, 0, 0, 20])

    def test_insufficient_below_minimum(self):
        c = report(attempts=many('2026-12-01', 'PR1', 3, 5, confidence='3'))['calibration']
        self.assertEqual(c['status'], 'insufficient_data')
        self.assertEqual(c['n'], 5)

    def test_rows_without_confidence_are_ignored(self):
        c = report(attempts=self.rows() + many('2026-12-01', 'PR1', 0, 50))['calibration']
        self.assertEqual(c['n'], 30)

    def test_active_recall_effect(self):
        rows = (many('2026-12-01', 'PR1', 6, 12, confidence='3', recall_pre='none')
                + many('2026-12-01', 'PR1', 10, 12, confidence='3', recall_pre='match'))
        a = report(attempts=rows)['calibration']['active_recall']
        self.assertEqual(a['groups']['none']['pct'], 50.0)
        self.assertEqual(a['groups']['match']['pct'], 83.3)
        self.assertEqual(a['effect_pts_vs_no_recall'], 33.3)

    def test_active_recall_effect_needs_both_groups(self):
        rows = many('2026-12-01', 'PR1', 6, 12, confidence='3', recall_pre='none')
        self.assertIsNone(report(attempts=rows)['calibration']['active_recall']['effect_pts_vs_no_recall'])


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

    def test_r3_spi_three_days(self):
        rep = report(today='2026-11-26')  # khong hoc gi trong 3 ngay: SPI = 0
        self.assertIn('R3', codes(rep))
        logs = [log(d, 400, 5, activity='questions') for d in ('2026-11-21', '2026-11-22', '2026-11-23', '2026-11-24', '2026-11-25')]
        self.assertEqual(check(report(today='2026-11-26', study_log=logs), 'R3')['status'], 'clear')
        self.assertEqual(check(report(today='2026-11-22'), 'R3')['status'], 'insufficient_data')

    def test_r4_cards_overdue_over_daily_volume(self):
        many_cards = [card('c-%d' % i, due='2026-12-01') for i in range(25)]
        self.assertIn('R4', codes(report(today='2026-12-10', cards=many_cards)))
        few = [card('c-%d' % i, due='2026-12-01') for i in range(5)]
        self.assertEqual(check(report(today='2026-12-10', cards=few), 'R4')['status'], 'clear')
        self.assertEqual(check(report(), 'R4')['status'], 'insufficient_data')

    def test_r5_sleep_or_fatigue(self):
        self.assertIn('R5', codes(report(today='2026-12-10', wellbeing=[well('2026-12-10', sleep=5.5)])))
        two_days = [well('2026-12-09', fatigue=4), well('2026-12-10', fatigue=5)]
        self.assertIn('R5', codes(report(today='2026-12-10', wellbeing=two_days)))
        one_day = [well('2026-12-09', fatigue=2), well('2026-12-10', fatigue=4)]
        self.assertEqual(check(report(today='2026-12-10', wellbeing=one_day), 'R5')['status'], 'clear')
        self.assertEqual(check(report(today='2026-12-10'), 'R5')['status'], 'insufficient_data')
        stale = [well('2026-12-01', sleep=4)]
        self.assertEqual(check(report(today='2026-12-10', wellbeing=stale), 'R5')['status'], 'insufficient_data')

    def test_r6_one_missed_day_and_r7_three(self):
        logs = [log('2026-11-21', 60, 3), log('2026-11-22', 60, 3)]
        rep = report(today='2026-11-24', study_log=logs)  # bo lo 23/11
        self.assertEqual(codes(rep).count('R6'), 1)
        self.assertEqual(check(rep, 'R7')['status'], 'clear')
        r6 = [t for t in rep['triggered_rules'] if t['code'] == 'R6'][0]
        self.assertEqual(r6['value'], {'date': '2026-11-23', 'planned_min': 90})
        rep = report(today='2026-11-26', study_log=[log('2026-11-21', 60, 3)])  # bo lo 22, 23, 24, 25
        self.assertIn('R7', codes(rep))
        self.assertNotIn('R6', codes(rep))
        self.assertEqual(check(report(today='2026-11-24', study_log=logs + [log('2026-11-23', 60, 3)]), 'R6')['status'], 'clear')

    def test_r8_cannot_be_evaluated_yet(self):
        c = check(report(), 'R8')
        self.assertEqual(c['status'], 'insufficient_data')
        self.assertIn('% đúng theo từng phần', c['detail'])

    def test_r9_agile_hybrid_gap_from_attempts(self):
        rows = (many('2026-12-01', 'PR1', 16, 20, approach='predictive')
                + many('2026-12-01', 'PR2', 10, 20, approach='agile'))
        rep = report(attempts=rows)
        t = [x for x in rep['triggered_rules'] if x['code'] == 'R9'][0]
        self.assertEqual((t['value']['predictive_pct'], t['value']['agile_hybrid_pct'], t['value']['gap_pts']),
                         (80.0, 50.0, 30.0))
        self.assertEqual(t['value']['basis'], 'attempts')
        ok = many('2026-12-01', 'PR1', 16, 20, approach='predictive') + many('2026-12-01', 'PR2', 15, 20, approach='agile')
        self.assertEqual(check(report(attempts=ok), 'R9')['status'], 'clear')

    def test_r9_falls_back_to_mock(self):
        m = mock('mock-1', '2026-12-12', 70, 70, 70, 70, predictive=80, agile=65, hybrid=65)
        t = [x for x in report(mocks=[m])['triggered_rules'] if x['code'] == 'R9'][0]
        self.assertEqual(t['value']['basis'], 'latest_mock')
        self.assertEqual(t['value']['gap_pts'], 15.0)
        self.assertEqual(check(report(), 'R9')['status'], 'insufficient_data')

    def test_g1_states(self):
        low = [mock('mock-1', '2026-12-12', 55, 60, 50, 55)]
        self.assertEqual(check(report(today='2026-12-14', mocks=low), 'G1')['status'], 'not_yet')
        self.assertIn('G1', codes(report(today='2026-12-17', mocks=low)))
        self.assertEqual(check(report(today='2026-12-19', mocks=low), 'G1')['status'], 'expired')
        self.assertEqual(check(report(today='2026-12-17'), 'G1')['status'], 'insufficient_data')
        fine = [mock('mock-1', '2026-12-12', 66, 66, 66, 66)]
        self.assertEqual(check(report(today='2026-12-17', mocks=fine), 'G1')['status'], 'clear')

    def test_g1_clear_when_ri_is_rising(self):
        old = three_domains('2026-12-01')
        new = many('2026-12-14', 'PE1', 20, 20) + many('2026-12-14', 'PR1', 20, 20) + many('2026-12-14', 'BE1', 20, 20)
        rep = report(today='2026-12-17', attempts=old + new, mocks=[mock('mock-1', '2026-12-12', 55, 60, 50, 55)])
        self.assertEqual(check(rep, 'G1')['status'], 'clear')

    def test_g1_action_mentions_free_deadline(self):
        t = [x for x in report(today='2026-12-17', mocks=[mock('mock-1', '2026-12-12', 55, 60, 50, 55)])['triggered_rules']
             if x['code'] == 'G1'][0]
        self.assertIn('2026-12-18', t['action'])
        self.assertEqual(t['days_to_deadline'], 1)

    def test_g2_states(self):
        two_low = [mock('mock-2', '2026-12-20', 60, 66, 66, 66), mock('mock-3', '2027-01-03', 62, 66, 66, 66)]
        self.assertEqual(check(report(today='2027-01-05', mocks=two_low), 'G2')['status'], 'not_yet')
        rep = report(today='2027-01-06', mocks=two_low)
        g2 = [t for t in rep['triggered_rules'] if t['code'] == 'G2'][0]
        self.assertTrue(g2['value']['last_two_mocks_below_threshold'])
        self.assertIn('US$70', g2['action'])
        self.assertEqual(g2['days_to_lock_deadline'], 10)
        floor = [mock('mock-2', '2026-12-20', 70, 70, 70, 70), mock('mock-3', '2027-01-03', 70, 64, 70, 70)]
        t = [x for x in report(today='2027-01-06', mocks=floor)['triggered_rules'] if x['code'] == 'G2'][0]
        self.assertEqual(t['value']['domains_below_floor'], ['people'])
        good = [mock('mock-2', '2026-12-20', 70, 70, 70, 70), mock('mock-3', '2027-01-03', 72, 72, 72, 72)]
        self.assertEqual(check(report(today='2027-01-06', mocks=good), 'G2')['status'], 'clear')
        self.assertEqual(check(report(today='2027-01-17', mocks=two_low), 'G2')['status'], 'expired')
        self.assertEqual(check(report(today='2027-01-06'), 'G2')['status'], 'insufficient_data')

    def test_already_applied_marker(self):
        rows = many('2026-12-01', 'PE1', 15, 30)
        rep = report(today='2026-12-10', attempts=rows, adjustments=[adj('2026-12-08', 'R1')])
        self.assertTrue([t for t in rep['triggered_rules'] if t['code'] == 'R1'][0]['already_applied_last7d'])
        rep = report(today='2026-12-10', attempts=rows, adjustments=[adj('2026-12-08', 'R1', approved=0)])
        self.assertFalse([t for t in rep['triggered_rules'] if t['code'] == 'R1'][0]['already_applied_last7d'])
        rep = report(today='2026-12-20', attempts=rows, adjustments=[adj('2026-12-08', 'R1')])
        self.assertFalse([t for t in rep['triggered_rules'] if t['code'] == 'R1'][0]['already_applied_last7d'])

    def test_every_rule_is_checked_once(self):
        self.assertEqual([c['code'] for c in report()['rule_checks']],
                         ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'G1', 'G2'])


if __name__ == '__main__':
    unittest.main()
