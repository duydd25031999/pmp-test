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


TODO_MARK = re.compile(r'<!--todo:[A-Za-z0-9_.:%-]+-->')


def raw_html(page):
    """The HTML chua bi escape (the da escape co dau gach cheo nguoc truoc dau <). Chi chu thich danh dau to-do do
    dashboard sinh (`<!--todo:KHOA-->`, khoa chi gom ky tu an toan) la hop le."""
    return re.search(r'(?<!\\)<[A-Za-z/!?]', TODO_MARK.sub('', page))


def rich_report(**over):
    tbl = dict(
        attempts=tr.three_domains() + tr.many('2026-12-02', 'PR3', 6, 12) + tr.many('2026-12-03', 'BE3', 5, 12)
        + [tr.err('2026-12-14', 'a-Q1', traps='R2;R4'), tr.err('2026-12-13', 'a-Q2', traps='R3'),
           tr.err('2026-12-12', 'a-Q3', traps='R1')],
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
                       '\n## Gợi ý hôm nay', '\n## ROADMAP', '## Tiến độ so với kế hoạch', '## Điểm mạnh, điểm yếu', '## Thống kê lỗi sai', '## Ôn tập ngắt quãng'):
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
        self.assertIn('Không có việc nào trong khoảng này', page)                   # to-do: 7 ngay toi chua co ngay nao trong plan
        phases = table_with(page, 'Giai đoạn')
        self.assertEqual([r[4] for r in phases[1:]], ['ℹ️ sắp tới'] * 6)            # ca 6 giai doan con o phia truoc
        weeks = table_with(page, 'Tuần', 'Ngày', 'Giai đoạn', 'Milestone')
        self.assertEqual([r[5] for r in weeks[1:]], ['ℹ️ sắp tới'] * 8)             # va ca 8 tuan cua timeline

    def test_rich_report_structure_and_no_raw_html(self):
        page = dash.render(rich_report())
        self.assertEqual(table_problems(page), [])
        self.assertIsNone(raw_html(page))                                         # khong the HTML nao
        self.assertNotIn('![', page)                                             # khong anh
        self.assertNotIn('http', page)                                           # khong tai nguyen ngoai
        for needle in ('\n## Gợi ý hôm nay', '\n## ROADMAP', '### To-do', '### Lưu ý từ số liệu', '### Các giai đoạn',
                       '### Mốc sắp tới', '### Heatmap 26 task', '### Top điểm cần ôn', '### Độ chính xác theo domain',
                       '### Làm lại cả đề'):
            self.assertIn(needle, page)
        # Gợi ý hôm nay là section riêng đứng trước ROADMAP, không còn là mục con của ROADMAP
        self.assertLess(page.index('\n## Gợi ý hôm nay'), page.index('\n## ROADMAP'))
        self.assertNotIn('### Gợi ý hôm nay', page)
        for gone in ('### Hôm nay', '### 3 ngày tới', '### Burndown', '### Thẻ Active Recall', '### Calibration',
                     '### Thói quen học và sức khỏe'):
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
               'attempts': rows, 'questions': tr.questions_from(rows),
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
        self.assertEqual([r[3] for r in t[1:]], ['30/12/2026', '20/12/2026', '12/12/2026', '–', 'đã đủ lượt'])   # khong co lich: cuoi bang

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
        total_row = t[-1]
        rows = dict((r[1], r) for r in t[1:-1])
        self.assertEqual(len(rows), 26)
        self.assertEqual(total_row[0], '**Tổng**')
        self.assertEqual(total_row[3], '**24**')                                       # tong = so cau luot dau da lam (12 + 12)
        self.assertEqual(sum(int(r[3]) for r in t[1:-1]), 24)                          # cot "Số câu" cộng lại đúng bằng tổng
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

    def test_error_stats_section_by_cause_group_set_domain_and_task(self):
        page = dash.render(rich_report(attempts=tr.three_domains() + [
            tr.err('2026-12-14', 'domain-people-Q1', task='PE5', traps='R2;R4'),
            tr.err('2026-12-13', 'domain-people-Q2', task='PE5', traps='R3'),
            tr.err('2026-12-12', 'lms-business-Q1', task='BE3', traps='R2')]))
        self.assertEqual(table_problems(page), [])
        self.assertIn('\n## Thống kê lỗi sai', page)
        by_cause = dict((r[0], r) for r in table_with(page, 'Mã', 'Nguyên nhân')[1:])
        self.assertEqual(sorted(by_cause), ['R1', 'R2', 'R3', 'R4', 'R5'])             # du 5 ma, ke ca ma bang 0
        self.assertEqual((by_cause['R2'][2], by_cause['R2'][3]), ('2', '66,7%'))
        self.assertEqual(by_cause['R1'][2], '0')
        groups = dict((r[0], r) for r in table_with(page, 'Nhóm', 'Mã')[1:])
        self.assertEqual(groups['Hiểu đề'][2], '2')                                      # R2 (2 luot)
        self.assertEqual(groups['Từ khóa'][2], '1')                                      # R4 (1 luot)
        self.assertEqual(groups['Kiến thức'][2], '1')                                    # R3 (1 luot)
        sets = dict((r[0], r) for r in table_with(page, 'Bài test', 'Số lượt')[1:])
        self.assertEqual(sets['domain-people'][1], '2')
        self.assertEqual(sets['lms-business'][1], '1')
        self.assertEqual(sets['domain-people'][3], '1')                                  # cot R2 cua domain-people
        tasks = dict((r[0], r) for r in table_with(page, 'Task', 'Tên task', 'Số lượt')[1:])
        self.assertEqual(tasks['PE5'][2], '2')
        self.assertIn('Còn thiếu', dash.render(rich_report(attempts=[tr.err('2026-12-14', 'a-Q1', traps='R4', key='', why='')])))

    def test_error_stats_section_empty_state_and_escaping(self):
        page = dash.render(rich_report(attempts=tr.many('2026-12-01', 'PE1', 10, 10)))
        self.assertIn('## Thống kê lỗi sai', page)
        self.assertNotIn('Theo nguyên nhân (trap_type)', page)
        self.assertEqual(table_problems(page), [])
        evil = '<b>x</b> | y'
        page = dash.render(rich_report(sets=[tr.sset(evil, title='t')], attempts=[tr.err('2026-12-14', evil + '-Q1', traps='R3')]))
        self.assertEqual(table_problems(page), [])
        self.assertIsNone(raw_html(page))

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
                r['milestone'] = evil
            if r['phase'].startswith('P5'):
                r['phase'] = 'P5 ' + evil
        rows = tr.three_domains() + tr.many('2026-12-01', 'PE1', 5, 12)
        inp = {'cfg': tr.CFG, 'today': tr.date(2026, 12, 15), 'tasks': tasks, 'plan': plan,
               'attempts': rows,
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
        self.assertIn('\n## Gợi ý hôm nay', page)

    def test_threshold_labels_are_not_hardcoded_to_a_number_from_code(self):
        cfg = copy.deepcopy(tr.CFG)
        cfg['rules']['domain_warn_pct'] = 33
        inp = {'cfg': cfg, 'today': tr.date(2026, 12, 15), 'tasks': tr.TASKS, 'plan': tr.PLAN,
               'attempts': tr.many('2026-12-01', 'PE1', 15, 30), 'generated_at': '2026-12-15T07:00:00'}
        page = dash.render(pmp_report.build_report(inp))
        self.assertIn('Mức cảnh báo 33%.', page)
        self.assertNotIn('dưới ngưỡng', page)                                            # 50% > 33%


class RoadmapRenderTests(unittest.TestCase):
    def page(self, **over):
        return dash.render(rich_report(**over))

    def test_phase_table_has_six_rows_with_status_icons_and_text(self):
        t = table_with(self.page(), 'Giai đoạn')
        self.assertEqual(t[0], ['Giai đoạn', 'Ngày', 'Ngày ôn', 'Câu lượt đầu (làm / kỳ vọng)', 'Trạng thái'])
        self.assertEqual(len(t) - 1, 6)
        status = dict((r[0], r[4]) for r in t[1:])
        self.assertEqual(status['P1 Initial - Bắt đầu và thử nghiệm'], '🟢 đã qua')
        self.assertEqual(status['P3 Đạt đủ tài nguyên ôn tập tối thiểu'], '🟡 đang chạy')   # hom nay 15/12 nam trong P3
        self.assertEqual(status['P6 Giai đoạn cuối'], 'ℹ️ sắp tới')
        self.assertEqual(t[1][1], '21/11–27/11 (D1–D7)')
        self.assertEqual(t[1][2], '7')                                                    # D1–D7, không có ngày dự phòng

    def test_daily_plan_items_are_gone_from_the_todo(self):
        todo = self.todo_block(self.page())
        self.assertNotIn('tự chọn việc ôn', todo)                                         # to-do theo tuần, không còn việc từng ngày
        self.assertNotIn('Task trọng tâm', self.page())

    TODO_LINE = re.compile(r'^- \[( |x)\] (.*) <!--todo:([A-Za-z0-9_.:%-]+)-->$')

    def block(self, page, title):
        return page.split('\n### %s' % title)[1].split('\n### ')[0]

    def todo_block(self, page):
        return self.block(page, 'To-do')

    def lines_of(self, block):
        lines = [ln for ln in block.split('\n') if ln.startswith('- [')]
        for ln in lines:
            self.assertRegex(ln, self.TODO_LINE)                                          # mỗi việc: checkbox + khóa ẩn
        return [self.TODO_LINE.match(ln).groups() for ln in lines]

    def todo_lines(self, page):
        return self.lines_of(self.todo_block(page))

    def overdue_lines(self, page):
        return self.lines_of(self.block(page, 'Quá hạn'))

    def test_todo_lists_this_weeks_goal_and_overdue_has_its_own_section(self):
        page = self.page()
        todo = dict((k, (box, text)) for box, text, k in self.todo_lines(page))
        self.assertEqual(list(todo), ['week:2026-12-12'])                                 # tuần 4: 12/12 (T7) đến 18/12 (T6)
        self.assertEqual(todo['week:2026-12-12'][0], ' ')
        self.assertIn('Tuần 4 (D22–D28, 12/12–18/12): hoàn thành P3', todo['week:2026-12-12'][1])
        block = self.todo_block(page)
        self.assertIn('từ 12/12 T7 đến 18/12 T6', block)
        self.assertIn('Tuần này còn **1** việc chưa xong; đã xong 0.', block)
        self.assertIn('đổi `[ ]` thành `[x]`', block)
        # quá hạn: mục tiêu các tuần trước, lịch làm lại đề, kèm số ngày trễ
        late = dict((k, text) for _, text, k in self.overdue_lines(page))
        self.assertEqual(sorted(late), ['review:domain-people:3', 'week:2026-11-21', 'week:2026-11-28', 'week:2026-12-05'])
        self.assertIn('trễ 18 ngày', late['week:2026-11-21'])
        self.assertIn('trễ 4 ngày', late['week:2026-12-05'])
        self.assertIn('trễ 3 ngày', late['review:domain-people:3'])
        self.assertIn('Làm lại đề domain-people lượt 3', late['review:domain-people:3'])
        self.assertNotIn('review:domain-people:2', late)                                  # lần 2 đã xong và đã qua
        over = self.block(page, 'Quá hạn')
        self.assertLess(over.index('**Mục tiêu các tuần trước chưa đạt**'), over.index('**Lịch làm lại đề quá hạn**'))
        self.assertLess(over.index('trễ 18 ngày'), over.index('trễ 4 ngày'))               # trễ nhiều nhất trước

    def test_overdue_tags_list_days_late_without_checkbox(self):
        tags = [{'tag_id': 'a', 'keyword': 'Tag <b>A</b>', 'file': 'k/a.md', 'audio': '', 'learned': '1',
                 'learned_date': '2026-12-01', 'qtags': ''}]
        page = self.page(tags=tags, tag_reviews=[])
        over = self.block(page, 'Quá hạn')
        self.assertIn('**Ôn tag quá hạn**', over)
        self.assertIn('- ⚠️ trễ 7 ngày · Tag \\<b>A\\</b> (lần 2, hạn 08/12)', over)
        self.assertIsNone(raw_html(page))
        self.assertIn('Quá hạn **3** mục tiêu tuần, **1** lần làm lại đề, **1** tag.', over)

    def test_ticked_and_auto_done_items_are_checked_and_past_done_items_disappear(self):
        ticks = {'week:2026-12-12': '2026-12-15', 'week:2026-11-21': '2026-11-27', 'review:domain-people:3': '2026-12-14'}
        page = self.page(todo_done=ticks)
        self.assertEqual(self.todo_lines(page)[0][0], 'x')                                # tuần này đã tích: vẫn hiện, có dấu
        late = dict((k, box) for box, text, k in self.overdue_lines(page))
        self.assertNotIn('week:2026-11-21', late)                                         # tuần đã qua và đã xong: hết hiện
        self.assertNotIn('review:domain-people:3', late)
        done = tr.sched('domain-people', 3, '2026-12-16', status='done')                  # ghi bởi review/import: tự được tích
        pending = tr.sched('domain-process', 2, '2026-12-17')
        page = self.page(review_schedule=[done, pending], sets=[tr.sset('domain-people'), tr.sset('domain-process')])
        items = dict((k, box) for box, text, k in self.todo_lines(page))
        self.assertEqual((items['review:domain-people:3'], items['review:domain-process:2']), ('x', ' '))

    def test_todo_text_from_csv_is_escaped_and_the_key_stays_inside_the_marker(self):
        plan = [dict(r) for r in tr.PLAN]
        for r in plan:
            if r['date'] == '2026-12-12':
                r['milestone'] = 'Tuần 4 (D22-D28): <b>x</b> **y** [l](u) |'
        sets = [tr.sset('a --> b', title='t')]
        page = dash.render(tr.report(today='2026-12-15', plan=plan, sets=sets,
                                     review_schedule=[tr.sched('a --> b', 2, '2026-12-16')]))
        self.assertIsNone(raw_html(page))
        lines = self.todo_lines(page)                                                     # khóa lạ -> %XX, không đóng chú thích sớm
        self.assertIn('review:a%20--%3E%20b:2', [k for _, _, k in lines])
        body = [t for _, t, k in lines if k == 'week:2026-12-12'][0]
        self.assertIn('\\<b>x\\</b> \\*\\*y\\*\\* \\[l\\](u) \\|', body)

    def test_empty_todo_and_nothing_overdue(self):
        page = dash.render(tr.report(today='2026-11-21'))                                 # ngày đầu tiên: có tuần 1, chưa có gì quá hạn
        self.assertEqual([k for _, _, k in self.todo_lines(page)], ['week:2026-11-21'])
        self.assertIn('Không có mục nào quá hạn.', self.block(page, 'Quá hạn'))
        page = dash.render(tr.report(today='2026-11-10'))                                 # trước ngày bắt đầu ôn: không có tuần nào
        self.assertIn('Không có việc nào trong khoảng này', self.todo_block(page))

    def test_notes_keep_rules_and_heatmap_focus(self):
        page = self.page()
        self.assertIn('### Lưu ý từ số liệu', page)
        self.assertIn('Ưu tiên theo heatmap:', page)
        self.assertNotIn('Câu lỗi cần làm lại', page)        # lệnh retest và bảng errors đã bỏ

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

    def test_timeline_tables_cover_the_whole_plan(self):
        page = self.page()
        weeks = table_with(page, 'Tuần', 'Ngày', 'Giai đoạn', 'Milestone')
        self.assertEqual(weeks[0], ['Tuần', 'Ngày', 'Giai đoạn', 'Milestone', 'Mốc trong tuần', 'Trạng thái'])
        self.assertEqual(len(weeks) - 1, 8)
        self.assertEqual(weeks[1][1], '21/11–27/11 (D1–D7)')
        self.assertTrue(weeks[4][3].startswith('hoàn thành P3'))                            # tiền tố 'Tuần N (Dx-Dy):' đã bỏ
        self.assertIn('Mock 1 (12/12)', weeks[4][3])
        self.assertIn('12/12 Mock 1', weeks[4][4])
        self.assertEqual([r[5] for r in weeks[1:]][:3], ['🟢 đã qua'] * 3)
        self.assertEqual(weeks[4][5], '🟡 đang chạy')                                        # hôm nay 15/12 thuộc tuần 4
        self.assertNotIn('**Từng ngày**', page)                                              # bảng từng ngày đã bỏ
        self.assertIn('17/01 CN nghỉ hẳn, 18/01 T2 thi', page)

    def test_goal_table_lists_every_criterion_with_progress_and_state(self):
        page = self.page()
        t = table_with(page, 'Giai đoạn', 'Tiêu chí')
        self.assertEqual(t[0], ['Giai đoạn', 'Tiêu chí', 'Hiện có / Cần', 'Trạng thái'])
        self.assertEqual(len(t) - 1, 4 + 2 + 1 + 2 + 1 + 1)                          # P1..P5 + một dòng cho P6
        self.assertTrue(all(r[3] in ('🟢 đạt', '🟡 chưa đạt', 'ℹ️ theo lịch') for r in t[1:]))
        p3 = [r for r in t[1:] if r[0].startswith('P3')][0]
        self.assertIn('700 câu hỏi', p3[1])
        self.assertIn('Theo tiêu chí, anh đang ở **P1', page)
        self.assertIn('Theo lịch hôm nay thuộc **P3', page)

    def test_suggestion_fresh_stale_and_missing(self):
        def block(page):                                                                  # section Gợi ý hôm nay (## cap 2)
            return page.split('\n## Gợi ý hôm nay')[1].split('\n## ')[0]

        fresh = {'date': '2026-12-15', 'sections': [{'title': 'Hôm nay', 'items': ['Làm lại đề domain-people', '20 câu PR6']},
                                                   {'title': '', 'items': ['Không đổi kế hoạch']}]}
        b = block(dash.render(rich_report(suggestion=fresh)))
        self.assertIn('**Hôm nay**', b)
        self.assertIn('- Làm lại đề domain-people', b)
        self.assertIn('- 20 câu PR6', b)
        self.assertIn('- Không đổi kế hoạch', b)
        self.assertNotIn('Chưa có gợi ý', b)
        stale = dict(fresh, date='2026-12-14')
        b = block(dash.render(rich_report(suggestion=stale)))
        self.assertIn('đã cũ', b)
        self.assertIn('14/12/2026', b)
        self.assertNotIn('Làm lại đề domain-people', b)
        self.assertIn('Chưa có gợi ý cho hôm nay', block(self.page()))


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
        self.seed_attempts()
        self.error(trap='R2,R4', phrase='x')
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

    # ---- to-do: dau tich trong dashboard.md duoc nho lai qua data/todo.csv
    def tick(self, key, checked=True):
        """Doi checkbox cua dong co khoa `key` trong out/dashboard.md (nhu anh tich bang tay) va tra ve dong do."""
        path = os.path.join(self.tmp, 'out', 'dashboard.md')
        with open(path, encoding='utf-8', newline='') as f:
            text = f.read()
        pat = re.compile(r'^- \[[ x]\] (.*<!--todo:%s-->)$' % re.escape(key), re.M)
        self.assertRegex(text, pat)
        new = pat.sub(lambda m: '- [%s] %s' % ('x' if checked else ' ', m.group(1)), text)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(new)

    def box(self, key):
        m = re.search(r'^- \[([ x])\] .*<!--todo:%s-->$' % re.escape(key), self.read_dashboard(), re.M)
        return m.group(1) if m else None

    def todo_rows(self):
        return dict((r['key'], r['done_date']) for r in self.rows('todo')) if os.path.exists(self.path('todo.csv')) else {}

    def test_ticks_are_saved_kept_across_regeneration_and_can_be_removed(self):
        key = 'week:2026-12-12'
        self.run_cli('dashboard')
        self.assertEqual(self.box(key), ' ')
        self.assertFalse(os.path.exists(self.path('todo.csv')))                           # chua tich thi khong tao file
        self.tick(key)
        code, out, err = self.run_cli('dashboard')
        self.assertEqual(code, 0, err)
        self.assertIn('+1 việc đã tích', out)
        self.assertEqual(self.todo_rows(), {key: '2026-12-15'})
        self.assertEqual(self.box(key), 'x')
        os.remove(os.path.join(self.tmp, 'out', 'dashboard.md'))                         # mat file cu van con dau tich
        self.run_cli('dashboard')
        self.assertEqual(self.box(key), 'x')
        self.run_cli('dashboard')                                                         # khong doi gi thi khong ghi lai
        self.assertEqual(self.todo_rows(), {key: '2026-12-15'})
        self.tick(key, checked=False)                                                     # bo tich
        code, out, err = self.run_cli('dashboard')
        self.assertIn('-1 việc bỏ tích', out)
        self.assertEqual(self.todo_rows(), {})
        self.assertEqual(self.box(key), ' ')
        with open(self.path('todo.csv'), encoding='utf-8-sig') as f:
            self.assertEqual(f.read().strip(), 'key,done_date')                           # van dung tieu de

    def test_report_sees_ticks_but_only_dashboard_writes_them(self):
        import json
        self.run_cli('dashboard')
        self.tick('week:2026-12-12')
        code, out, err = self.run_cli('report', '--json')
        self.assertEqual(code, 0, err)
        self.assertFalse(os.path.exists(self.path('todo.csv')))                           # report chi doc data/
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            todo = json.load(f)['roadmap']['todo']
        self.assertEqual(todo['done'], 1)
        self.assertIn('To-do tuần hiện tại', out)
        self.run_cli('dashboard', '--dry-run')
        self.assertFalse(os.path.exists(self.path('todo.csv')))                           # --dry-run cung khong ghi

    def test_review_row_done_by_the_review_command_is_checked_automatically(self):
        self.run_cli('sets', 'add', '--id', 'domain-people', '--title', 'LMS Domain People', '--source', 'lms', '--n', '80', '--minutes', '80')
        self.run_cli('review', '--set', 'domain-people', '--correct', '45', '--date', '2026-12-08')
        self.run_cli('dashboard')
        key = 'review:domain-people:2'
        self.assertEqual(self.rows('review_schedule')[0]['round'], '2')
        self.assertEqual(self.box(key), ' ')                                              # luot 2 dang cho, chua tich
        code, out, err = self.run_cli('review', '--set', 'domain-people', '--correct', '60', '--date', '2026-12-15')
        self.assertEqual(code, 0, err)
        self.run_cli('dashboard')
        self.assertEqual(self.box(key), 'x')                                              # lenh review ghi luot 2 -> tu duoc tich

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
