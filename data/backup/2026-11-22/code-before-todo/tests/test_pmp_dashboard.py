"""Test cho pmp_dashboard.py (render ra Markdown) va lenh `pmp.py dashboard`.

Phan render dung du lieu trong bo nho (render la ham thuan tuy); phan CLI dung thu muc tam.
Kiem tra: bang Markdown dung cau truc, moi chuoi tu CSV deu duoc escape (khong tao bang, lien ket hay HTML),
cac muc da bo / them theo yeu cau, nguong lay tu config, khong co du lieu rong "None"/"nan".

Chay: python -I -m unittest discover -s tests -v
"""
import copy
import os
import re
import sys
import tempfile
import shutil
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp_dashboard as dash  # noqa: E402
import pmp  # noqa: E402
import pmp_report  # noqa: E402
import test_pmp_report as tr  # noqa: E402
from test_pmp_inputs import CliTestCase  # noqa: E402

PIPE = re.compile(r'(?<!\\)\|')


def table_problems(page):
    """Moi khoi dong bat dau bang '|' phai la mot bang hop le: dong 2 la dong phan cach, moi dong cung so cot."""
    problems, block = [], []
    for line in page.split('\n') + ['']:
        if line.startswith('|'):
            block.append(line)
            continue
        if block:
            counts = [len(PIPE.findall(x)) for x in block]
            if len(block) < 2 or not re.fullmatch(r'\|( :?-{3}:? \|)+', block[1]):
                problems.append('thieu dong phan cach: %r' % block[:2])
            if len(set(counts)) != 1:
                problems.append('so cot khac nhau %s: %r' % (counts, block[0][:60]))
            block = []
    return problems


def tables(page):
    """Danh sach bang: moi bang la list dong (dong dau la tieu de, bo dong phan cach), moi dong la list o (chua bo escape)."""
    out, block = [], []
    for line in page.split('\n') + ['']:
        if line.startswith('|'):
            block.append([c.strip() for c in PIPE.split(line)[1:-1]])
        elif block:
            out.append(block[:1] + block[2:])
            block = []
    return out


def table_with(page, *header_prefix):
    """Bang dau tien co cac cot tieu de dau tien bang header_prefix."""
    for t in tables(page):
        if t[0][:len(header_prefix)] == list(header_prefix):
            return t
    raise AssertionError('khong co bang co tieu de bat dau bang %r' % (header_prefix,))


def raw_html(page):
    """The HTML chua bi escape (the da escape co dau gach cheo nguoc truoc dau <)."""
    return re.search(r'(?<!\\)<[A-Za-z/!?]', page)


def rich_report(**over):
    tbl = dict(
        attempts=tr.three_domains() + tr.many('2026-12-02', 'PR3', 6, 12) + tr.many('2026-12-03', 'BE3', 5, 12),
        errors=[tr.err('2026-12-14', 'a-Q1', cause=2, trap=1), tr.err('2026-12-13', 'a-Q2', cause=3, trap=4, repeat=1),
                tr.err('2026-12-12', 'a-Q3', cause=1)],
        sets=[tr.sset('domain-people', title='LMS People'), tr.sset('lms-business', title='LMS Business')],
        review_sessions=[tr.sess('domain-people', 1, '2026-12-01', 56), tr.sess('domain-people', 2, '2026-12-05', 68)],
        review_schedule=[tr.sched('domain-people', 2, '2026-12-05', status='done'), tr.sched('domain-people', 3, '2026-12-12', 7)],
    )
    tbl.update(over)
    return tr.report(today='2026-12-15', **tbl)


class TextHelperTests(unittest.TestCase):
    def test_esc_breaks_nothing_in_markdown(self):
        e = dash.esc
        self.assertEqual(e('a\nb\r\n  c'), 'a b c')
        self.assertEqual(e('a|b'), 'a\\|b')                                  # khong pha bang
        self.assertEqual(e('**x** `y` [l](u) ~~z~~'), '\\*\\*x\\*\\* \\`y\\` \\[l\\](u) \\~\\~z\\~\\~')
        self.assertEqual(e('<script>x</script>'), '\\<script>x\\</script>')    # khong co the HTML
        self.assertEqual(e('<!-- c --> <?x'), '\\<!-- c --> \\<?x')
        self.assertEqual(e('> quote'), '\\> quote')
        self.assertEqual(e('&amp; &#60; &lt;'), '&amp;amp; &amp;#60; &amp;lt;')   # khong thanh thuc the HTML

    def test_esc_keeps_plain_text_readable(self):
        e = dash.esc
        for s in ('Stewardship, Governance & PMBOK 7th Principles', 'study_hall', 'còn <= 2 buffer', 'a > b', 'Project (Dự án)', 'domain-people-Q6'):
            self.assertEqual(e(s), s)
        self.assertEqual(e('_x_ và _y'), '\\_x\\_ và \\_y')                      # _ o ranh gioi tu moi bi escape

    def test_raw_is_not_escaped_again(self):
        self.assertEqual(dash.esc(dash.raw('**b**')), '**b**')
        self.assertEqual(dash.table(['h'], [[dash.raw('**b**')], ['**b**']]).split('\n')[2:], ['| **b** |', '| \\*\\*b\\*\\* |'])

    def test_table_shape_alignment_and_cell_escaping(self):
        out = dash.table(['A', 'B|C', ''], [['1', 'x|y', 3], ['2', '', None]], 'lr')
        lines = out.split('\n')
        self.assertEqual(lines[0], '| A | B\\|C |  |')
        self.assertEqual(lines[1], '| --- | ---: | --- |')                     # cot thieu align -> trai
        self.assertEqual(lines[2], '| 1 | x\\|y | 3 |')
        self.assertEqual(lines[3], '| 2 |  | None |')                          # None phai duoc nguoi goi xu ly truoc
        self.assertEqual(table_problems(out), [])

    def test_tiles_flag_only_when_needed(self):
        out = dash.tiles([('A', '1', 'a', False), ('B', '2', 'b', True)])
        self.assertEqual(out.split('\n')[2], '| **1** | ⚠️ **2** |')
        self.assertEqual(out.split('\n')[3], '| a | b |')


class RenderTests(unittest.TestCase):
    def test_empty_report_renders_with_empty_states(self):
        page = dash.render(tr.report(today='2026-11-23'))
        for needle in ('# Dashboard ôn thi PMP', '## Readiness Index', 'Chưa đủ dữ liệu', '## Các bài test trong question-bank',
                       '## ROADMAP', '## Tiến độ so với kế hoạch', '## Điểm mạnh, điểm yếu', '## Ôn tập ngắt quãng'):
            self.assertIn(needle, page)
        for gone in ('## Mock và sổ lỗi', '## Thói quen và calibration', 'Active Recall'):
            self.assertNotIn(gone, page)
        self.assertEqual(table_problems(page), [])
        self.assertNotIn('None', page)
        self.assertNotIn('nan', page.lower().replace('financ', '').replace('nang', ''))
        self.assertTrue(page.endswith('\n') and not page.endswith('\n\n'))

    def test_before_study_start_has_no_errors(self):
        page = dash.render(tr.report(today='2026-11-10'))
        self.assertEqual(table_problems(page), [])
        self.assertIn('không nằm trong lịch ôn', page)                             # ROADMAP: hom nay chua vao lich
        self.assertEqual(page.count('ℹ️ sắp tới'), 6)                              # ca 6 giai doan con o phia truoc

    def test_rich_report_structure_and_no_raw_html(self):
        page = dash.render(rich_report())
        self.assertEqual(table_problems(page), [])
        self.assertIsNone(raw_html(page))                                         # khong the HTML nao
        self.assertNotIn('![', page)                                             # khong anh
        self.assertNotIn('http', page)                                           # khong tai nguyen ngoai
        for needle in ('## ROADMAP', '### Hôm nay', '### Gợi ý hôm nay', '### Các giai đoạn', '### 3 ngày tới',
                       '### Mốc sắp tới', '### Heatmap 26 task', '### Top điểm cần ôn', '### Độ chính xác theo domain',
                       '### Làm lại cả đề'):
            self.assertIn(needle, page)
        for gone in ('### Burndown', '### Thẻ Active Recall', '### Calibration', '### Thói quen học và sức khỏe'):
            self.assertNotIn(gone, page)                                           # chuyen sang BACKLOG.md
        self.assertNotIn('NaN', page)
        self.assertNotIn('Infinity', page)

    def test_render_is_pure(self):
        rep = rich_report()
        before = copy.deepcopy(rep)
        a = dash.render(rep)
        self.assertEqual(rep, before)
        self.assertEqual(dash.render(rep), a)

    def test_removed_items_are_gone_and_new_ones_present(self):
        for page in (dash.render(rich_report()), dash.render(tr.report())):
            for gone in ('SPI (tiến độ)', 'Task đã chạm', 'Mock gần nhất', 'Việc cần quyết hôm nay', 'Phút học 7 ngày qua',
                         'Cổng G1', 'Chỉ là đề xuất', 'Buffer còn lại', 'Burndown', 'Calibration', 'Thói quen', 'Thẻ Active Recall'):
                self.assertNotIn(gone, page)
            for present in ('Các bài test trong question-bank', 'Phút thi thử trong 7 ngày qua', '## ROADMAP'):
                self.assertIn(present, page)

    # ---- Readiness Index dang {diem}/{nguong}%
    def test_hero_is_score_over_green_threshold(self):
        def ri_page(k):                                   # k/20 dung o moi domain -> RI = 5k
            rows = tr.many('2026-12-01', 'PE1', k, 20) + tr.many('2026-12-01', 'PR1', k, 20) + tr.many('2026-12-01', 'BE1', k, 20)
            return dash.render(tr.report(today='2026-12-15', attempts=rows))
        green = dash.render(tr.report(today='2026-12-15', attempts=tr.three_domains()))
        self.assertIn('### 78,5/75%', green)
        self.assertIn('🟢 Đèn xanh: từ 75% trở lên', green)
        red = ri_page(11)
        self.assertIn('### 55/75%', red)
        self.assertIn('🔴 Đèn đỏ: dưới 65%', red)
        self.assertNotIn('Tạm tính từ', red)                                       # RI khong con tam tinh tu mock
        yellow = ri_page(14)
        self.assertIn('### 70/75%', yellow)
        self.assertIn('🟡 Đèn vàng: từ 65% đến dưới 75%', yellow)
        self.assertIn('### –/75%', dash.render(tr.report()))                      # chua co du lieu

    def test_hero_threshold_comes_from_config_not_from_code(self):
        cfg = copy.deepcopy(tr.CFG)
        cfg['rules']['ri_green_min'] = 80
        rows = tr.three_domains()
        inp = {'cfg': cfg, 'today': tr.date(2026, 12, 15), 'tasks': tr.TASKS, 'plan': tr.PLAN,
               'attempts': rows, 'questions': tr.questions_from(rows), 'errors': [],
               'generated_at': '2026-12-15T07:00:00'}
        page = dash.render(pmp_report.build_report(inp))
        self.assertIn('### 78,5/80%', page)
        self.assertIn('🟡 Đèn vàng: từ 65% đến dưới 80%', page)

    def test_hero_shows_delta_against_seven_days_ago(self):
        old = tr.three_domains('2026-12-01')
        new = tr.many('2026-12-12', 'PE1', 20, 20) + tr.many('2026-12-12', 'PR1', 20, 20) + tr.many('2026-12-12', 'BE1', 20, 20)
        page = dash.render(tr.report(today='2026-12-15', attempts=old + new))
        self.assertRegex(page, r'▲ \+[\d,]+ điểm so với 7 ngày trước')

    # ---- o so: chi con 2
    def test_summary_tiles_are_only_days_left_and_first_attempt_questions(self):
        t = tables(dash.render(rich_report()))[0]
        self.assertEqual(t[0], ['Còn đến kỳ thi', 'Câu lượt đầu'])
        self.assertEqual(len(t), 3)
        self.assertTrue(t[1][0].startswith('**') and t[1][0].endswith('ngày**'))
        self.assertRegex(t[1][1], r'^\*\*\d+/\d+\*\*$')
        self.assertNotIn('Buffer còn lại', dash.render(rich_report()))            # can study_log, da chuyen sang BACKLOG.md

    # ---- bang cac bai test trong question-bank
    def tests_table(self, **over):
        return table_with(dash.render(rich_report(**over)), 'Bài test')

    def test_tests_table_columns_and_values(self):
        t = self.tests_table()
        self.assertEqual(t[0], ['Bài test', 'Số câu đúng/tổng số câu', 'Ngày làm gần nhất', 'Ngày dự định làm tiếp theo'])
        rows = dict((r[0], r) for r in t[1:])
        self.assertEqual(rows['LMS People'][1:], ['68/80', '05/12/2026', '12/12/2026'])       # lan lam gan nhat la luot 2
        self.assertEqual(rows['LMS Business'][1:], ['–', '–', '–'])                            # chua lam lan nao

    def test_tests_table_is_sorted_by_next_planned_date_descending(self):
        sets = [tr.sset('a-1', title='Alpha'), tr.sset('b-1', title='Bravo'), tr.sset('c-1', title='Charlie'),
                tr.sset('d-1', title='Delta'), tr.sset('e-1', title='Echo', status='mastered')]
        sessions = [tr.sess(s, 1, '2026-12-01', 50) for s in ('a-1', 'b-1', 'c-1', 'e-1')]
        sched = [tr.sched('a-1', 2, '2026-12-20'), tr.sched('b-1', 2, '2026-12-12'), tr.sched('c-1', 2, '2026-12-30')]
        t = self.tests_table(sets=sets, review_sessions=sessions, review_schedule=sched)
        self.assertEqual([r[0] for r in t[1:]], ['Charlie', 'Alpha', 'Bravo', 'Delta', 'Echo'])
        self.assertEqual([r[3] for r in t[1:]], ['30/12/2026', '20/12/2026', '12/12/2026', '–', 'đã thuộc'])   # khong co lich: cuoi bang

    def test_tests_table_ties_keep_alphabetical_order(self):
        sets = [tr.sset('z-1', title='Zulu'), tr.sset('m-1', title='Mike')]
        sched = [tr.sched('z-1', 2, '2026-12-20'), tr.sched('m-1', 2, '2026-12-20')]
        t = self.tests_table(sets=sets, review_sessions=[], review_schedule=sched)
        self.assertEqual([r[0] for r in t[1:]], ['Mike', 'Zulu'])

    def test_tests_table_shows_last_round_even_after_many_rounds(self):
        sets = [tr.sset('a-1', title='Alpha')]
        sessions = [tr.sess('a-1', 1, '2026-12-01', 40), tr.sess('a-1', 2, '2026-12-05', 55), tr.sess('a-1', 3, '2026-12-09', 70),
                    tr.sess('a-1', 3, '2026-12-10', 6, n=12, scope='missed_only')]          # luot chi cau sai khong tinh
        t = self.tests_table(sets=sets, review_sessions=sessions, review_schedule=[])
        self.assertEqual(t[1], ['Alpha', '70/80', '09/12/2026', '–'])

    def test_tests_section_without_sets(self):
        page = dash.render(tr.report())
        self.assertIn('## Các bài test trong question-bank', page)
        self.assertIn('chưa có đề nào trong sets.csv', page)

    # ---- phut thi thu 7 ngay qua
    def minutes_table(self, **over):
        return table_with(dash.render(rich_report(**over)), 'Ngày', 'Tổng phút')

    def test_test_minutes_table_per_day_and_per_test(self):
        sets = [tr.sset('domain-people', title='LMS People', minutes=98), tr.sset('lms-process', title='LMS Process', minutes=100)]
        sessions = [tr.sess('domain-people', 1, '2026-12-10', 50), tr.sess('lms-process', 1, '2026-12-10', 40),
                    tr.sess('domain-people', 2, '2026-12-13', 60)]
        page = dash.render(rich_report(sets=sets, review_sessions=sessions, review_schedule=[]))
        t = table_with(page, 'Ngày', 'Tổng phút')
        self.assertEqual(t[0], ['Ngày', 'Tổng phút', 'Các bài test đã làm'])
        self.assertEqual([r[0] for r in t[1:]], ['09/12/2026', '10/12/2026', '11/12/2026', '12/12/2026', '13/12/2026',
                                                 '14/12/2026', '15/12/2026'])             # 7 ngay, ke ca hom nay
        by = dict((r[0], r) for r in t[1:])
        self.assertEqual((by['10/12/2026'][1], by['10/12/2026'][2]), ('198', 'LMS People: 98 phút · LMS Process: 100 phút'))
        self.assertEqual((by['13/12/2026'][1], by['13/12/2026'][2]), ('98', 'LMS People: 98 phút'))
        self.assertEqual(by['11/12/2026'][1:], ['–', ''])                                  # ngay khong lam
        self.assertIn('**Tổng 7 ngày: 296 phút.**', page)
        self.assertNotIn('chưa có phút', page)
        self.assertNotIn('█', page)

    def test_test_minutes_missing_minutes_are_not_counted_as_zero(self):
        sets = [tr.sset('domain-people', title='LMS People', minutes=None), tr.sset('lms-process', title='LMS Process', minutes=90)]
        page = dash.render(rich_report(sets=sets, review_sessions=[tr.sess('domain-people', 1, '2026-12-10', 50),
                                                                   tr.sess('lms-process', 1, '2026-12-12', 60)],
                                       review_schedule=[]))
        by = dict((r[0], r) for r in table_with(page, 'Ngày', 'Tổng phút')[1:])
        self.assertEqual((by['10/12/2026'][1], by['10/12/2026'][2]), ('–', 'LMS People: chưa có phút'))
        self.assertEqual(by['12/12/2026'][1], '90')
        self.assertIn('**Tổng 7 ngày: 90 phút.**', page)
        self.assertIn('1 bài test chưa có số phút', page)

    def test_test_minutes_window_excludes_older_days_and_empty_state(self):
        sets = [tr.sset('domain-people', title='LMS People')]
        page = dash.render(rich_report(sets=sets, review_sessions=[tr.sess('domain-people', 1, '2026-12-08', 50, 90)],
                                       review_schedule=[]))                                 # 7 ngay truoc: ngoai cua so
        self.assertIn('Chưa có bài test nào trong 7 ngày qua.', page)
        self.assertNotIn('08/12/2026', page.split('### Phút thi thử')[1].split('###')[0])

    # ---- cac muc con lai
    def test_heatmap_has_26_rows_with_flag_for_red_and_dash_for_unmeasured(self):
        page = dash.render(tr.report(attempts=tr.many('2026-12-01', 'PR1', 5, 12) + tr.many('2026-12-01', 'PR2', 11, 12)))
        t = table_with(page, 'Domain', 'Task')
        rows = dict((r[1], r) for r in t[1:])
        self.assertEqual(len(rows), 26)
        self.assertEqual(rows['PR1'][4:], ['42%', '🔴 dưới 65%'])
        self.assertEqual(rows['PR2'][4:], ['92%', ''])
        self.assertEqual((rows['PE1'][4], rows['PE1'][5]), ('–', 'chưa đủ 10 câu'))

    def test_domain_table_flags_below_the_configured_warning(self):
        page = dash.render(rich_report(attempts=tr.many('2026-12-01', 'PE1', 15, 30) + tr.many('2026-12-01', 'PR1', 28, 30)
                                       + tr.many('2026-12-01', 'BE1', 27, 30)))
        rows = dict((r[0], r) for r in table_with(page, 'Domain', 'Số câu')[1:])
        self.assertEqual(rows['People'][4], '🟠 dưới ngưỡng')                          # 50% < 70%
        self.assertEqual(rows['Process'][4], '')
        self.assertEqual(sum(int(r[1]) for r in rows.values()), 90)                    # tong = so cau luot dau da lam

    def test_mock_and_error_sections_are_not_in_the_dashboard(self):
        page = dash.render(rich_report())
        for gone in ('Mock và sổ lỗi', 'Điểm các bài mock', 'Sổ lỗi theo nguyên nhân'):
            self.assertNotIn(gone, page)

    def test_review_section_lists_rounds_and_due_status(self):
        page = dash.render(rich_report())
        t = table_with(page, 'Đề')
        self.assertEqual(dict((r[0], r[2]) for r in t[1:])['domain-people'], 'L1 70% → L2 85%')
        self.assertIn('trễ 3 ngày (hạn 12/12)', page)

    def test_every_status_has_icon_and_text(self):
        page = dash.render(rich_report(attempts=tr.many('2026-12-01', 'PE1', 15, 30)))
        for line in page.split('\n'):
            for icon in ('🟢', '🟡', '🟠', '🔴'):
                if icon in line:
                    self.assertRegex(line, icon + r' \S+')                              # co chu di kem bieu tuong

    # ---- chuoi tu CSV khong the pha Markdown
    def test_untrusted_text_is_escaped_everywhere(self):
        evil = '<script>alert(1)</script> | **x** `y` [l](http://e.example) <img src=x onerror=alert(2)>'
        tasks = copy.deepcopy(tr.TASKS)
        tasks[0]['title'] = evil
        plan = [dict(r) for r in tr.PLAN]
        for r in plan:
            if r['date'] == '2026-12-15':
                r['focus'] = evil
            if r['phase'].startswith('P5'):
                r['phase'] = 'P5 ' + evil
        rows = tr.three_domains() + tr.many('2026-12-01', 'PE1', 5, 12)
        inp = {'cfg': tr.CFG, 'today': tr.date(2026, 12, 15), 'tasks': tasks, 'plan': plan,
               'attempts': rows, 'errors': [],
               'sets': [tr.sset('s-1', title=evil)], 'review_sessions': [tr.sess('s-1', 1, '2026-12-14', 50, 90)],
               'review_schedule': [tr.sched('s-1', 2, '2026-12-20')], 'generated_at': '2026-12-15T07:00:00',
               'suggestion': {'date': '2026-12-15', 'sections': [{'title': evil, 'items': [evil]}]}}
        page = dash.render(pmp_report.build_report(inp))
        self.assertEqual(table_problems(page), [])                                       # dau | khong lam vo bang
        self.assertIsNone(raw_html(page))
        self.assertNotIn('[l](', page)                                                  # khong thanh lien ket
        self.assertNotIn('**x**', page.replace('**%s**' % dash.esc(evil), ''))          # chi tieu de in dam do chinh ta viet
        self.assertIn('\\<img src=x', page)                                              # con o dang van ban, da bi vo hieu
        self.assertIn('\\<script>alert(1)\\</script>', page)
        self.assertGreaterEqual(page.count('\\|'), 4)                                    # task, ten de, trong tam, giai doan, goi y
        self.assertIn('### Gợi ý hôm nay', page)

    def test_threshold_labels_are_not_hardcoded_to_a_number_from_code(self):
        cfg = copy.deepcopy(tr.CFG)
        cfg['rules']['domain_warn_pct'] = 33
        inp = {'cfg': cfg, 'today': tr.date(2026, 12, 15), 'tasks': tr.TASKS, 'plan': tr.PLAN,
               'attempts': tr.many('2026-12-01', 'PE1', 15, 30), 'errors': [], 'generated_at': '2026-12-15T07:00:00'}
        page = dash.render(pmp_report.build_report(inp))
        self.assertIn('Mức cảnh báo 33%.', page)
        self.assertNotIn('dưới ngưỡng', page)                                            # 50% > 33%


class RoadmapRenderTests(unittest.TestCase):
    def page(self, **over):
        return dash.render(rich_report(**over))

    def test_phase_table_has_six_rows_with_status_icons_and_text(self):
        t = table_with(self.page(), 'Giai đoạn')
        self.assertEqual(t[0], ['Giai đoạn', 'Ngày', 'Phút kế hoạch', 'Task trọng tâm', 'Câu lượt đầu (làm / kỳ vọng)', 'Trạng thái'])
        self.assertEqual(len(t) - 1, 6)
        status = dict((r[0], r[5]) for r in t[1:])
        self.assertEqual(status['P1 Process I'], '🟢 đã qua')
        self.assertEqual(status['P4 Mock 1 và vá lỗ hổng'], '🟡 đang chạy')              # hom nay 15/12 nam trong P4
        self.assertEqual(status['P6 Mock cuối và tinh chỉnh'], 'ℹ️ sắp tới')
        self.assertEqual(t[1][1], '21/11–27/11 (D1–D7)')
        self.assertEqual(t[1][2], '930')

    def test_weak_tasks_of_a_phase_are_flagged_from_the_heatmap(self):
        rows = tr.many('2026-12-01', 'PR6', 3, 12) + tr.many('2026-12-01', 'PE2', 11, 12)
        t = table_with(self.page(attempts=rows), 'Giai đoạn')
        by = dict((r[0], r) for r in t[1:])
        self.assertIn('⚠️ yếu: PR6', by['P2 Process II'][3])
        self.assertNotIn('⚠️', by['P1 Process I'][3])
        self.assertIn('16 task', by['P3 People và Business Environment'][3])          # nhieu task thi chi dem so

    def test_today_table_and_due_items(self):
        page = self.page()
        t = table_with(page, 'Ngày', 'Ngày thứ', 'Giai đoạn')
        self.assertEqual((t[1][0], t[1][1]), ('15/12/2026', 'D25/57'))
        self.assertIn('Đề quá hạn: domain-people', page)                                  # lich lan 3 han 12/12 chua lam
        self.assertIn('Ưu tiên theo heatmap:', page)
        self.assertRegex(page, r'Câu lỗi cần làm lại: D\+2 \d+, D\+7 \d+')

    def test_milestones_are_sorted_and_buffers_are_grouped(self):
        t = table_with(self.page(), 'Ngày', 'Còn', 'Mốc')
        dates = [r[0][6:] + r[0][3:5] + r[0][:2] for r in t[1:]]
        self.assertEqual(dates, sorted(dates))
        labels = [r[2] for r in t[1:]]
        self.assertIn('Mock 2', labels)
        self.assertNotIn('Mock 1', labels)
        self.assertIn('Ngày dự phòng còn 3: 25/12, 31/12, 01/01', labels)
        self.assertEqual(sum(1 for x in labels if x.startswith('Ngày dự phòng')), 1)
        self.assertEqual(labels[-1], 'Ngày thi')

    def test_next_three_days_table(self):
        t = table_with(self.page(), 'Ngày', 'Ngày thứ', 'Phút kế hoạch')
        self.assertEqual([r[0] for r in t[1:]], ['16/12/2026', '17/12/2026', '18/12/2026'])
        self.assertEqual(t[1][4], 'G1')

    def test_suggestion_fresh_stale_and_missing(self):
        fresh = {'date': '2026-12-15', 'sections': [{'title': 'Hôm nay', 'items': ['Làm lại đề domain-people', '20 câu PR6']},
                                                   {'title': '', 'items': ['Không đổi kế hoạch']}]}
        page = dash.render(rich_report(suggestion=fresh))
        block = page.split('### Gợi ý hôm nay')[1].split('###')[0]
        self.assertIn('**Hôm nay**', block)
        self.assertIn('- Làm lại đề domain-people', block)
        self.assertIn('- 20 câu PR6', block)
        self.assertIn('- Không đổi kế hoạch', block)
        self.assertNotIn('Chưa có gợi ý', block)
        stale = dict(fresh, date='2026-12-14')
        block = dash.render(rich_report(suggestion=stale)).split('### Gợi ý hôm nay')[1].split('###')[0]
        self.assertIn('đã cũ', block)
        self.assertIn('14/12/2026', block)
        self.assertNotIn('Làm lại đề domain-people', block)
        block = self.page().split('### Gợi ý hôm nay')[1].split('###')[0]
        self.assertIn('Chưa có gợi ý cho hôm nay', block)


class DashboardCliTests(CliTestCase):
    def snapshot(self):
        out = {}
        for base, _, files in os.walk(os.path.join(self.tmp, 'data')):
            for f in files:
                p = os.path.join(base, f)
                with open(p, 'rb') as fh:
                    out[p] = fh.read()
        return out

    def read_dashboard(self, *parts):
        with open(os.path.join(self.tmp, *(parts or ('out', 'dashboard.md'))), encoding='utf-8') as f:
            return f.read()

    def test_writes_single_markdown_file_and_leaves_data_untouched(self):
        self.error(cause='2', trap='1', phrase='x')
        before = self.snapshot()
        code, out, err = self.run_cli('dashboard')
        self.assertEqual(code, 0, err)
        self.assertIn('dashboard.md', out)
        self.assertEqual(self.snapshot(), before)
        page = self.read_dashboard()
        self.assertTrue(page.startswith('# Dashboard ôn thi PMP'))
        self.assertIn('## ROADMAP', page)
        self.assertEqual(table_problems(page), [])
        self.assertEqual(sorted(os.listdir(os.path.join(self.tmp, 'out'))), ['dashboard.md'])        # khong con .tmp, khong con .html

    def test_dry_run_and_custom_out(self):
        code, out, err = self.run_cli('dashboard', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertIn('[dry-run]', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'out')))
        code, out, err = self.run_cli('dashboard', '--out', os.path.join('out', 'x', 'd.md'))
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'out', 'x', 'd.md')))

    def test_absolute_out_path_outside_the_project(self):
        other = tempfile.mkdtemp(prefix='pmp-out-')
        try:
            target = os.path.join(other, 'sub', 'dash.md')
            code, out, err = self.run_cli('dashboard', '--out', target)
            self.assertEqual(code, 0, err)
            self.assertTrue(os.path.exists(target))
            self.assertFalse(os.path.exists(os.path.join(self.tmp, 'out')))
        finally:
            shutil.rmtree(other, ignore_errors=True)

    def test_stops_on_malformed_data_file(self):
        with open(self.path('attempts.csv'), 'w', encoding='utf-8') as f:
            f.write('question_ref,date\nx-Q1,2026-12-01\n')
        code, out, err = self.run_cli('dashboard')
        self.assertEqual(code, 1)
        self.assertIn('tiêu đề cột', err)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'out', 'dashboard.md')))

    def write_attempts(self):
        """12 cau lan dau moi domain (9 dung o People, 7 o Process, 8 o BE) vao attempts.csv va questions.csv cua thu muc tam."""
        att, qs = [], []
        for dom, task, ok in (('people', 'PE1', 9), ('process', 'PR1', 7), ('be', 'BE1', 8)):
            for i in range(12):
                ref = 'x-%s-Q%d' % (dom, i + 1)
                att.append(['2026-12-10', '', '1', ref, '1', 'mcq', '', '1' if i < ok else '0'])
                qs.append([ref, '', '', '', '', '', dom, task])
        for name, rows, schema in (('attempts', att, pmp.SCHEMAS['attempts']), ('questions', qs, pmp.SCHEMAS['questions'])):
            with open(self.path(name + '.csv'), 'w', encoding='utf-8-sig', newline='') as f:
                f.write(','.join(schema) + '\n' + '\n'.join(','.join(r) for r in rows) + '\n')

    def test_dashboard_and_report_agree_on_ri(self):
        self.write_attempts()
        code, out, err = self.run_cli('report', '--json')
        import json
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            value = json.load(f)['overview']['ri']['value']
        self.run_cli('dashboard')
        self.assertIn('### %s/75%%' % dash.num(value, 1), self.read_dashboard())

    def test_lms_sets_and_minutes_flow_into_the_dashboard(self):
        self.run_cli('sets', 'add', '--id', 'domain-people', '--title', 'LMS Domain People', '--source', 'lms', '--n', '80', '--minutes', '80')
        self.run_cli('review', '--set', 'domain-people', '--correct', '45', '--date', '2026-12-14')
        self.run_cli('dashboard')
        page = self.read_dashboard()
        row = table_with(page, 'Bài test')[1]
        self.assertEqual(row[:3], ['LMS Domain People', '45/80', '14/12/2026'])
        self.assertRegex(row[3], r'^\d\d/\d\d/\d{4}$')                                   # ngay lam lai do script xep
        by = dict((r[0], r) for r in table_with(page, 'Ngày', 'Tổng phút')[1:])
        self.assertEqual((by['14/12/2026'][1], by['14/12/2026'][2]), ('80', 'LMS Domain People: 80 phút'))

    def test_suggestion_file_is_embedded_when_it_is_for_today(self):
        os.makedirs(os.path.join(self.tmp, 'out'))
        path = os.path.join(self.tmp, 'out', 'suggestion.md')
        with open(path, 'w', encoding='utf-8') as f:
            f.write('date: 2026-12-15\n## Hôm nay\n- Làm lại đề domain-people\n')
        self.run_cli('dashboard')
        self.assertIn('- Làm lại đề domain-people', self.read_dashboard())
        with open(path, 'w', encoding='utf-8') as f:
            f.write('date: 2026-12-14\n- noi dung cu xyz\n')
        self.run_cli('dashboard')
        page = self.read_dashboard()
        self.assertIn('đã cũ', page)
        self.assertNotIn('noi dung cu xyz', page)


if __name__ == '__main__':
    unittest.main()
