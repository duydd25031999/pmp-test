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
# Lịch ôn tag của test cố định (3 lần: +7, +14), không đọc từ config.json thật: anh đổi lịch ôn thì test không vỡ
CFG['tag_review_gaps_days'] = [7, 14]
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


def err(d, ref, task='BE3', traps='R1', why='w', key='k', first=1):
    """Một lượt làm SAI đã ghi nguyên nhân ngay trong dòng attempts (trap_type R1-R5, key_phrase, why_best)."""
    return att(d, task, 0, first=first, question_ref=ref, trap_type=traps, key_phrase=key, why_best=why)


def report(today='2026-12-15', plan=None, **tables):
    inp = {
        'cfg': CFG, 'today': date.fromisoformat(today), 'tasks': TASKS,
        'plan': plan if plan is not None else PLAN,
        'attempts': [],
        'generated_at': '2026-01-01T00:00:00',
    }
    inp.update(tables)
    if 'questions' not in inp:
        inp['questions'] = questions_from(inp['attempts'])
    return pmp_report.build_report(inp)


def three_domains(d='2026-12-01'):
    return many(d, 'PE1', 16, 20) + many(d, 'PR1', 14, 20) + many(d, 'BE1', 18, 20)


class PhaseGoalsTests(unittest.TestCase):
    """Tiêu chí hoàn thành từng giai đoạn (config.json phase_goals); P6 không có tiêu chí."""

    def goals(self, rep, code):
        return dict((g['key'], g) for g in rep['roadmap']['phases'][int(code[1]) - 1]['goals']['goals'])

    def test_empty_data_meets_nothing_and_focus_is_p1(self):
        rm = report()['roadmap']
        self.assertEqual([p['code'] for p in rm['phases']], ['P1', 'P2', 'P3', 'P4', 'P5', 'P6'])
        for p in rm['phases'][:5]:
            self.assertFalse(p['goals']['all_met'])
            self.assertEqual(p['goals']['met'], 0)
        self.assertIsNone(rm['phases'][5]['goals']['all_met'])                      # P6: không đặt tiêu chí
        self.assertEqual((rm['goal_phase']['code'], rm['goal_phase']['met'], rm['goal_phase']['total']), ('P1', 0, 4))
        self.assertEqual(len(rm['goal_phase']['missing']), 4)

    def test_question_goals_follow_the_target_in_config(self):
        rep = report(attempts=many('2026-12-01', 'PR1', 5, 700))
        self.assertEqual(rep['progress']['questions']['target']['min'], 1000)
        p3 = self.goals(rep, 'P3')['questions']
        self.assertEqual((p3['have'], p3['need'], p3['met']), (700, 700, True))     # 70% của 1000 câu
        p5 = self.goals(rep, 'P5')['questions']
        self.assertEqual((p5['have'], p5['need'], p5['met']), (700, 1000, False))

    def test_p1_counts_full_test_retake_and_tag_reviews(self):
        sets = [{'set_id': 'full-1', 'title': 'Full 1', 'source': 'lms', 'n_questions': '180', 'minutes': '240', 'status': 'active'},
                {'set_id': 'mini', 'title': 'Mini', 'source': 'lms', 'n_questions': '10', 'minutes': '20', 'status': 'active'}]

        def session(sid, set_id, rnd):
            return {'session_id': sid, 'set_id': set_id, 'round': str(rnd), 'date': '2026-12-01', 'scope': 'full',
                    'n_questions': '10', 'n_correct': '5'}
        # a, b, c đã học (hộp 1); d chưa học. Trạng thái "đã ôn" bắt đầu từ hộp 1: học lần 1 = đã ôn 1 lần
        tags = [{'tag_id': t, 'keyword': t.upper(), 'file': '', 'audio': '', 'learned': '0' if t == 'd' else '1',
                 'learned_date': '' if t == 'd' else '2026-11-01', 'qtags': ''} for t in ('a', 'b', 'c', 'd')]

        def review(tag, d):
            return {'tag_id': tag, 'date': d, 'grade': '2'}
        # chỉ bài mini làm 1 lượt: chưa tính bài full; chưa làm lại gì; 3 tag đã học tính là đã ôn, chưa tag nào đến lần 2
        rep = report(sets=sets, review_sessions=[session('mini-r1', 'mini', 1)], tags=tags, tag_reviews=[])
        g = self.goals(rep, 'P1')
        self.assertEqual((g['full_tests']['have'], g['sets_retaken']['have'], g['tags_reviewed']['have'],
                          g['tags_reviewed_twice']['have']), (0, 0, 3, 0))
        self.assertFalse(rep['roadmap']['phases'][0]['goals']['all_met'])
        # bài full lượt 1, bài mini lượt 2; tag a có thêm 1 lần ôn (lần học thứ 2) ➔ P1 đạt đủ
        rep = report(sets=sets, tags=tags, review_sessions=[session('full-1-r1', 'full-1', 1), session('mini-r1', 'mini', 1),
                                                           session('mini-r2', 'mini', 2)],
                     tag_reviews=[review('a', '2026-11-04')])
        g = self.goals(rep, 'P1')
        self.assertTrue(all(x['met'] for x in g.values()))
        self.assertEqual((g['tags_reviewed']['have'], g['tags_reviewed_twice']['have']), (3, 1))
        self.assertTrue(rep['roadmap']['phases'][0]['goals']['all_met'])
        self.assertEqual(rep['roadmap']['goal_phase']['code'], 'P2')                # P1 đạt đủ → chuyển sang P2 theo tiêu chí

    def test_p4_counts_learned_tags_and_acceptable_heatmap_tasks(self):
        tags = [{'tag_id': t, 'keyword': t, 'file': '', 'audio': '', 'learned': l, 'learned_date': '2026-11-01' if l == '1' else '',
                 'qtags': ''} for t, l in (('a', '1'), ('b', '0'), ('c', '1'))]
        rep = report(tags=tags, attempts=many('2026-12-01', 'PR1', 18, 20) + many('2026-12-01', 'PR2', 5, 20))
        g = self.goals(rep, 'P4')
        self.assertEqual((g['all_tags_learned']['have'], g['all_tags_learned']['need']), (2, 3))
        self.assertEqual(g['heatmap_tasks_ok']['have'], 1)                          # PR1 90% đạt; PR2 25% đỏ

    def test_text_summary_names_the_goal_phase(self):
        self.assertIn('Theo tiêu chí hoàn thành: P1 Initial', pmp_report.render_summary(report()))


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
        self.assertIsNone(rep['progress']['today']['milestone'])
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
    def test_plan_has_milestones_only_and_assigns_no_task(self):
        self.assertIn('milestone', PLAN[0])
        self.assertNotIn('focus', PLAN[0])
        for ph in report(today='2026-12-01')['roadmap']['phases']:
            for gone in ('tasks', 'tasks_measured', 'tasks_weak'):
                self.assertNotIn(gone, ph)
        td = report(today='2026-12-12')['roadmap']['today']
        self.assertTrue(td['milestone'].startswith('Tuần 4 (D22-D28)'))            # mỗi tuần một milestone, ở ngày đầu tuần
        self.assertIn('Mock 1 (12/12)', td['milestone'])
        self.assertEqual(td['checkpoint'], 'mock')
        self.assertIsNone(report(today='2026-12-15')['roadmap']['today']['milestone'])
        self.assertEqual([r['date'] for r in PLAN if r['checkpoint'] == 'mock'],
                         ['2026-12-12', '2026-12-27', '2027-01-03', '2027-01-09'])
        weeks = [r for r in PLAN if r['milestone']]
        self.assertEqual(len(weeks), 8)
        self.assertTrue(all(r['milestone'].startswith('Tuần %d ' % (i + 1)) for i, r in enumerate(weeks)))

    def test_questions_pace(self):
        p = report(today='2026-11-25', attempts=many('2026-11-23', 'PR1', 5, 12))['progress']['questions']
        self.assertEqual(p['status'], 'ok')
        self.assertEqual(p['done'], 12)
        self.assertEqual(p['target'], {'min': 1000, 'max': 1000})
        self.assertEqual(p['expected_by_yesterday'], round(1000 * 4 / 52.0, 1))
        self.assertNotIn('burnup', p)

    def test_progress_has_no_study_log_based_blocks(self):
        p = report(today='2026-11-24')['progress']
        for gone in ('spi', 'tasks', 'buffer', 'missed_days_last7'):    # study_log.csv da chuyen sang BACKLOG.md
            self.assertNotIn(gone, p)
        self.assertNotIn('planned_min', p['today'])                     # plan.csv không còn phút kế hoạch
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
    """Module 4: nguyên nhân trả lời sai, đọc thẳng từ các lượt sai trong attempts (không còn bảng errors)."""

    def rows(self):
        return [
            err('2026-12-14', 'a-Q1', task='BE3', traps='R2;R4'),
            err('2026-12-14', 'a-Q2', task='BE3', traps='R4'),
            err('2026-12-13', 'a-Q3', task='PR2', traps='R3'),
            err('2026-12-01', 'a-Q4', task='PR2', traps='R1;R5'),
        ]

    def test_pareto_counts_every_code_of_a_multi_cause_attempt(self):
        e = report(attempts=self.rows())['errors']
        self.assertEqual((e['total'], e['wrong_total']), (4, 4))
        self.assertEqual([(c['code'], c['n']) for c in e['by_cause']],
                         [('R4', 2), ('R1', 1), ('R2', 1), ('R3', 1), ('R5', 1)])
        self.assertEqual(e['by_cause'][0]['pct'], 50.0)
        self.assertEqual(e['by_cause'][0]['label'], 'Bị lừa bởi từ khóa trong câu hỏi')
        self.assertEqual(e['multi_cause']['n'], 2)       # a-Q1 (R2;R4) và a-Q4 (R1;R5)

    def test_groups_comprehension_knowledge_keyword(self):
        g = report(attempts=self.rows())['errors']['groups']
        self.assertEqual((g['comprehension']['n'], g['comprehension']['pct']), (2, 50.0))   # a-Q1 (R2), a-Q4 (R1)
        self.assertEqual((g['knowledge']['n'], g['knowledge']['pct']), (1, 25.0))           # a-Q3 (R3)
        self.assertEqual((g['keyword']['n'], g['keyword']['pct']), (3, 75.0))               # a-Q1, a-Q2, a-Q4
        self.assertEqual(g['keyword']['codes'], ['R4', 'R5'])

    def test_top_tasks_and_domains(self):
        e = report(attempts=self.rows())['errors']
        self.assertEqual([(t['task_code'], t['n']) for t in e['top_tasks']], [('BE3', 2), ('PR2', 2)])
        self.assertEqual(e['by_domain'], {'be': 2, 'process': 2})

    def test_by_set_counts_causes_per_test_and_groups_unknown_refs(self):
        e = report(sets=[sset('a', title='A'), sset('ab', title='AB')], attempts=[
            err('2026-12-14', 'a-Q1', traps='R2;R4'), err('2026-12-14', 'ab-Q1', traps='R3'),
            err('2026-12-14', 'ab-Q2', traps='R3'), err('2026-12-14', 'zzz-Q1', traps='R1')])['errors']
        by = dict((x['set_id'], x) for x in e['by_set'])
        self.assertEqual([x['set_id'] for x in e['by_set']], ['', 'a', 'ab'])           # đề không thuộc bài test nào: set_id rỗng
        self.assertEqual((by['a']['n'], by['a']['causes']['R2'], by['a']['causes']['R4']), (1, 1, 1))
        self.assertEqual((by['ab']['n'], by['ab']['causes']['R3']), (2, 2))               # tiền tố dài nhất thắng
        self.assertEqual(by['']['causes']['R1'], 1)

    def test_analyzed_rate_counts_first_attempts_only(self):
        attempts = self.rows() + [att('2026-12-13', 'PR2', 0, question_ref='b-Q1'),                # sai, chưa phân loại
                                  att('2026-12-13', 'PR2', 0, first=0, question_ref='b-Q2')]      # làm lại, không tính
        e = report(attempts=attempts)['errors']
        self.assertEqual(e['analyzed_rate'], {'status': 'ok', 'wrong_first_attempts': 5, 'logged': 4, 'pct': 80.0})
        self.assertEqual((e['total'], e['wrong_total']), (4, 6))

    def test_retake_attempts_with_causes_are_counted(self):
        e = report(attempts=[err('2026-12-14', 'a-Q1', traps='R3', first=0)])['errors']
        self.assertEqual(e['total'], 1)
        self.assertEqual(e['analyzed_rate']['status'], 'insufficient_data')   # chưa có lượt sai lần đầu

    def test_wrong_attempts_without_causes_are_insufficient(self):
        e = report(attempts=many('2026-12-01', 'PR1', 2, 6))['errors']
        self.assertEqual(e['status'], 'insufficient_data')
        self.assertEqual(e['wrong_total'], 4)
        self.assertIn('trap_type', e['reason'])

    def test_no_wrong_attempts_at_all(self):
        e = report(attempts=many('2026-12-01', 'PR1', 6, 6))['errors']
        self.assertEqual((e['status'], e['wrong_total']), ('insufficient_data', 0))

    def test_cause_columns_on_a_correct_attempt_are_invalid_and_ignored(self):
        bad = att('2026-12-14', 'PR2', 1, question_ref='a-Q9', trap_type='R3', why_best='w')
        rep = report(attempts=[bad] + self.rows())
        self.assertEqual(rep['data_status']['invalid_rows']['attempts_trap_type'], 1)
        self.assertEqual(rep['errors']['total'], 4)

    def test_unknown_code_is_dropped_and_counted(self):
        rep = report(attempts=[err('2026-12-14', 'a-Q1', traps='R9;R2'), err('2026-12-14', 'a-Q2', traps='R7')])
        self.assertEqual(rep['data_status']['invalid_rows']['attempts_trap_type'], 2)
        self.assertEqual([(c['code'], c['n']) for c in rep['errors']['by_cause']], [('R2', 1)])
        self.assertEqual(rep['errors']['total'], 1)   # a-Q2 chỉ có mã lạ nên coi như chưa phân loại

    def test_incomplete_and_missing_key_phrase_are_flagged(self):
        e = report(attempts=[err('2026-12-14', 'a-Q1', traps='R2', why=''), err('2026-12-14', 'a-Q2', traps='R4', key=''),
                             err('2026-12-14', 'a-Q3', traps='R3')])['errors']
        self.assertEqual(e['incomplete_entries'], 1)       # a-Q1 chưa có why_best
        self.assertEqual(e['missing_key_phrase'], 1)       # a-Q2 là R4 nhưng chưa có key_phrase

    def test_obsolete_blocks_are_gone(self):
        e = report(attempts=self.rows())['errors']
        for gone in ('mindset', 'repeat_last7', 'retest', 'trap_breakdown', 'last7_total'):
            self.assertNotIn(gone, e)


class SummaryTests(unittest.TestCase):
    def test_summary_with_full_data_mentions_each_module(self):
        rep = report(
            attempts=three_domains() + many('2026-12-01', 'PR3', 6, 12) + [err('2026-12-14', 'a-Q1', traps='R2;R4', first=0)])   # lượt làm lại: không đổi RI
        text = pmp_report.render_summary(rep)
        for needle in ('[1 Tổng quan] RI', 'đèn xanh', '[2 Tiến độ] Câu hỏi lượt đầu', '[3 Heatmap]', 'Ưu tiên 1',
                       '[4 Nguyên nhân sai] 1 lượt sai đã phân loại', 'Hiểu đề (R1+R2)', '[5 Ôn tập ngắt quãng]', '[6 ROADMAP]', 'Gợi ý hôm nay: chưa có',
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
        self.seed_attempts()
        self.error(trap='R2,R4', phrase='x')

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
        self.assertNotIn('errors', rep['data_status']['tables'])
        self.assertEqual(rep['errors']['total'], 1)
        self.assertEqual([c['code'] for c in rep['errors']['by_cause']], ['R2', 'R4'])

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
        self.assertEqual(rm['phases'][0]['phase'], 'P1 Initial - Bắt đầu và thử nghiệm')
        self.assertEqual([p['status'] for p in rm['phases']], ['done', 'current'] + ['upcoming'] * 4)
        self.assertEqual(rm['current_phase'], 'P2 Đạt đủ tài liệu ôn tập và heatmap')
        first = rm['phases'][0]
        self.assertEqual((first['start'], first['end'], first['days'], first['day_from'], first['day_to']),
                         ('2026-11-21', '2026-11-27', 7, 1, 7))
        self.assertEqual(sum(p['study_days'] for p in rm['phases']), 52)       # 57 ngày trừ 5 ngày dự phòng
        self.assertEqual((rm['total_days'], rm['day_no']), (57, 11))

    def test_questions_per_phase_and_before_study_start(self):
        rows = many('2026-11-23', 'PR1', 5, 12) + many('2026-11-10', 'PR1', 5, 5)
        rm = report(today='2026-11-25', attempts=rows)['roadmap']
        p1 = rm['phases'][0]
        self.assertEqual(p1['questions']['done'], 12)
        self.assertEqual(p1['questions']['expected'], int(round(1000 * 7 / 52.0)))         # P1: 7 ngày (D1–D7), cả 7 ngày đều là ngày ôn
        self.assertEqual(rm['questions']['before_study_start'], 5)
        self.assertEqual(rm['questions']['done'], 17)

    def test_timeline_covers_every_plan_day_and_week(self):
        tl = report(today='2026-12-15')['roadmap']['timeline']
        self.assertEqual([d['date'] for d in tl['days']], [r['date'] for r in PLAN])        # toàn bộ plan.csv, đúng thứ tự
        self.assertEqual(len(tl['days']), 57)
        self.assertEqual(len(tl['weeks']), 8)                                              # 57 = 8 tuần + 1 ngày lẻ gộp vào tuần cuối
        self.assertEqual((tl['weeks'][0]['start'], tl['weeks'][-1]['end']), ('2026-11-21', '2027-01-16'))
        self.assertEqual(sum(w['day_to'] - w['day_from'] + 1 for w in tl['weeks']), 57)
        self.assertTrue(all(w['milestone'] for w in tl['weeks']))                          # mỗi tuần một milestone
        self.assertEqual([w['status'] for w in tl['weeks']], ['done', 'done', 'done', 'current'] + ['upcoming'] * 4)
        self.assertEqual(sum(1 for d in tl['days'] if d['status'] == 'today'), 1)

    def test_timeline_marks_mocks_gates_buffers_and_lock_deadline(self):
        tl = report(today='2026-12-15')['roadmap']['timeline']
        marks = dict((d['date'], d['marks']) for d in tl['days'] if d['marks'])
        self.assertEqual(marks['2026-12-12'], ['Mock 1'])
        self.assertEqual(marks['2026-12-27'], ['Mock 2'])
        self.assertEqual(marks['2027-01-06'], ['G2'])
        self.assertEqual(marks['2027-01-01'], ['dự phòng'])
        self.assertEqual(marks['2027-01-16'], ['hạn khóa lịch thi'])
        self.assertEqual(sum(1 for m in marks.values() if m == ['dự phòng']), 5)
        self.assertEqual(tl['after_plan'], {'rest_day': '2027-01-17', 'exam_date': '2027-01-18'})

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
                     review_schedule=[sched('domain-people', 2, '2026-12-04')])
        rm = rep['roadmap']
        self.assertEqual(rm['today']['date'], '2026-12-10')
        self.assertEqual([d['date'] for d in rm['next_days']], ['2026-12-11', '2026-12-12', '2026-12-13'])
        self.assertEqual(rm['next_days'][1]['checkpoint'], 'mock')
        self.assertEqual(rm['reviews_due']['sets_due'], ['domain-people'])
        self.assertEqual(rm['reviews_due']['sets_overdue'], ['domain-people'])
        self.assertNotIn('errors_retest_d2', rm['reviews_due'])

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
    """To-do ROADMAP theo tuần (thứ 7 đến thứ 6, theo plan.csv): mục tiêu của tuần và các lần làm lại đề đến hạn; mục tiêu
    tuần trước chưa tích, lịch làm lại đề quá hạn và tag quá hạn là việc QUÁ HẠN. Xong = đã tích hoặc lịch đã `done`."""

    def todo(self, today='2026-12-15', **kw):
        return report(today=today, **kw)['roadmap']['todo']

    def keys(self, td, **flt):
        return [it['key'] for it in td['items'] if all(it[k] == v for k, v in flt.items())]

    def test_window_is_the_current_plan_week_and_comes_from_plan_and_schedule(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-18'), sched('b', 2, '2026-12-19')])
        self.assertEqual((td['from'], td['to'], td['days']), ('2026-12-12', '2026-12-18', 7))          # T7 12/12 đến T6 18/12
        self.assertEqual((td['week']['week'], td['week']['day_from'], td['week']['day_to']), (4, 22, 28))
        self.assertIn('review:a:2', self.keys(td))
        self.assertNotIn('review:b:2', self.keys(td))                                    # hạn 19/12: tuần sau
        cur = [it for it in td['items'] if it['key'] == 'week:2026-12-12'][0]
        self.assertEqual((cur['kind'], cur['done'], cur['overdue'], cur['date']), ('week', False, False, '2026-12-18'))
        self.assertTrue(cur['text'].startswith('Tuần 4 (D22-D28)'))
        self.assertEqual(td['tags_overdue'], [])                                         # chưa có tags.csv

    def test_unticked_goals_of_previous_weeks_and_late_sets_are_overdue(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-10'), sched('c', 3, '2026-12-13', status='done')])
        late = [it for it in td['items'] if it['overdue']]
        self.assertEqual(sorted(it['key'] for it in late), ['review:a:2', 'week:2026-11-21', 'week:2026-11-28', 'week:2026-12-05'])
        days = dict((it['key'], it['days_late']) for it in late)
        self.assertEqual(days, {'week:2026-11-21': 18, 'week:2026-11-28': 11, 'week:2026-12-05': 4, 'review:a:2': 5})
        self.assertEqual(td['overdue'], 4)
        self.assertNotIn('review:c:3', self.keys(td))                                    # đã xong và đã qua hạn thì hết hiện
        self.assertEqual(sorted(it['date'] for it in late), [it['date'] for it in late])

    def test_ticks_close_items_and_only_the_current_weeks_done_items_stay_listed(self):
        ticks = {'week:2026-11-21': '2026-11-27', 'week:2026-12-12': '2026-12-15'}
        td = self.todo(todo_done=ticks)
        self.assertNotIn('week:2026-11-21', self.keys(td))                               # đã xong, tuần đã qua: hết hiện
        self.assertEqual(self.keys(td, done=True), ['week:2026-12-12'])
        self.assertEqual((td['done'], td['open'], td['overdue']), (1, 2, 2))             # tuần 2 và 3 vẫn quá hạn

    def test_review_row_done_is_done_without_a_tick(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-16', status='done'), sched('a', 3, '2026-12-17')])
        by = dict((it['key'], it) for it in td['items'])
        self.assertTrue(by['review:a:2']['done'])
        self.assertFalse(by['review:a:3']['done'])
        self.assertEqual(by['review:a:3']['text'], 'Làm lại đề a lượt 3')

    def test_set_minutes_come_from_sets(self):
        td = self.todo(review_schedule=[sched('a', 2, '2026-12-16')], sets=[sset('a', minutes=45)])
        self.assertEqual([it for it in td['items'] if it['key'] == 'review:a:2'][0]['minutes'], 45)

    def test_last_week_has_eight_days_and_outside_the_plan_there_is_no_week(self):
        td = self.todo(today='2027-01-16')
        self.assertEqual((td['from'], td['to'], td['days'], td['week']['week']), ('2027-01-09', '2027-01-16', 8, 8))
        td = self.todo(today='2026-11-10')                                               # trước ngày bắt đầu ôn
        self.assertIsNone(td['week'])
        self.assertEqual(td['items'], [])

    def test_overdue_tags_come_from_the_tag_review_with_days_late(self):
        tags = [{'tag_id': t, 'keyword': t.upper(), 'file': '', 'audio': '', 'learned': '1', 'learned_date': '2026-12-01',
                 'qtags': ''} for t in ('a', 'b')]
        td = self.todo(tags=tags, tag_reviews=[{'tag_id': 'b', 'date': '2026-12-14', 'grade': '2'}])
        self.assertEqual([(x['tag_id'], x['overdue_days']) for x in td['tags_overdue']], [('a', 7)])    # a: hạn 08/12; b mới ôn

    def test_key_is_safe_inside_an_html_comment(self):
        k = pmp_report.todo_key('review', 'a b-->x"y', 2)
        self.assertEqual(k, 'review:a%20b--%3Ex%22y:2')
        self.assertRegex(k, r'^[A-Za-z0-9_.:%-]+$')
        self.assertEqual(pmp_report.todo_key('week', '2026-12-12'), 'week:2026-12-12')

    def test_todo_is_in_the_text_summary(self):
        self.assertIn('To-do tuần hiện tại (12/12/2026 đến 18/12/2026)', pmp_report.render_summary(report()))


if __name__ == '__main__':
    unittest.main()
