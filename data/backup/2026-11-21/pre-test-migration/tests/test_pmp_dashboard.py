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
        attempts=tr.three_domains() + tr.many('2026-12-02', 'PR3', 6, 12, approach='predictive', confidence='4', recall_pre='match')
        + tr.many('2026-12-03', 'BE3', 5, 12, approach='agile', confidence='5', recall_pre='none'),
        study_log=[tr.log('2026-12-14', 90, 4, 'PR3'), tr.log('2026-12-13', 60, 3, 'PE1', activity='read')],
        errors=[tr.err('2026-12-14', 'a-Q1', cause=2, trap=1), tr.err('2026-12-13', 'a-Q2', cause=3, trap=4, repeat=1),
                tr.err('2026-12-12', 'a-Q3', cause=1)],
        mocks=[tr.mock('mock-1', '2026-12-12', 63, 66, 58, 70, sec_per_q_s1=70, sec_per_q_s2=76, sec_per_q_s3=84)],
        wellbeing=[tr.well('2026-12-14', sleep=5, fatigue=4), tr.well('2026-12-15', sleep=5.5, fatigue=5)],
        sets=[tr.sset('lms-people', title='LMS People'), tr.sset('lms-business', title='LMS Business')],
        review_sessions=[tr.sess('lms-people', 1, '2026-12-01', 56), tr.sess('lms-people', 2, '2026-12-05', 68)],
        review_schedule=[tr.sched('lms-people', 2, '2026-12-05', status='done'), tr.sched('lms-people', 3, '2026-12-12', 7)],
        cards=[tr.card('c-%d' % i, due='2026-12-10', box=i % 5 + 1) for i in range(1, 6)],
        card_reviews=[tr.creview('c-1', '2026-12-14', 1), tr.creview('c-2', '2026-12-14', 0)],
        adjustments=[tr.adj('2026-12-12', 'R1')],
    )
    tbl.update(over)
    return tr.report(today='2026-12-15', **tbl)


def with_minutes(set_id, rnd, d, correct, minutes, n=80, scope='full'):
    s = tr.sess(set_id, rnd, d, correct, n=n, scope=scope)
    s['minutes'] = '' if minutes is None else str(minutes)
    return s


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
        for s in ('Stewardship, Governance & PMBOK 7th Principles', 'study_hall', 'còn <= 2 buffer', 'a > b', 'Project (Dự án)', 'lms-people-Q6'):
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

    def test_bar(self):
        self.assertEqual(dash.bar(0), '`░░░░░░░░░░`')
        self.assertEqual(dash.bar(50), '`█████░░░░░`')
        self.assertEqual(dash.bar(100), '`██████████`')
        self.assertEqual(dash.bar(250), '`██████████`')                         # chan o 100%
        self.assertEqual(dash.bar(-5), '`░░░░░░░░░░`')
        self.assertEqual(dash.bar(30, 60, 4), '`██░░`')
        self.assertEqual((dash.bar(None), dash.bar(5, 0)), ('', ''))

    def test_spark_scale_gaps_and_downsampling(self):
        self.assertEqual(dash.spark([0, 2, 8]), '`▁▃█`')
        self.assertEqual(dash.spark([0, 26], 0, 26), '`▁█`')                      # thang co dinh: 26 la dinh
        self.assertEqual(dash.spark([5, 5, 5]), '`▁▁▁`')                          # phang khong chia cho 0
        self.assertEqual(dash.spark([1, None, 3], 0, 4), '`▃·▆`')
        self.assertEqual(dash.spark([None, None]), '')
        long = dash.spark(list(range(100)), width=10)
        self.assertEqual(len(long), 12)                                          # 10 ky tu + 2 dau backtick
        self.assertTrue(long.endswith('█`') and long.startswith('`▁'))           # giu ca diem dau va diem cuoi

    def test_tiles_flag_only_when_needed(self):
        out = dash.tiles([('A', '1', 'a', False), ('B', '2', 'b', True)])
        self.assertEqual(out.split('\n')[2], '| **1** | ⚠️ **2** |')
        self.assertEqual(out.split('\n')[3], '| a | b |')


class RenderTests(unittest.TestCase):
    def test_empty_report_renders_with_empty_states(self):
        page = dash.render(tr.report(today='2026-11-23'))
        for needle in ('# Dashboard ôn thi PMP', '## Readiness Index', 'Chưa đủ dữ liệu', '## Các bài test trong question-bank',
                       '## Tiến độ so với kế hoạch', '## Điểm mạnh, điểm yếu', '## Mock và sổ lỗi',
                       '## Ôn tập ngắt quãng và Active Recall', '## Thói quen và calibration'):
            self.assertIn(needle, page)
        self.assertEqual(table_problems(page), [])
        self.assertNotIn('None', page)
        self.assertNotIn('nan', page.lower().replace('financ', '').replace('nang', ''))
        self.assertTrue(page.endswith('\n') and not page.endswith('\n\n'))

    def test_before_study_start_has_no_errors(self):
        page = dash.render(tr.report(today='2026-11-10'))
        self.assertEqual(table_problems(page), [])
        self.assertIn('Chưa đến ngày bắt đầu ôn', page)

    def test_rich_report_structure_and_no_raw_html(self):
        page = dash.render(rich_report())
        self.assertEqual(table_problems(page), [])
        self.assertIsNone(raw_html(page))                                         # khong the HTML nao
        self.assertNotIn('![', page)                                             # khong anh
        self.assertNotIn('http', page)                                           # khong tai nguyen ngoai
        for needle in ('### Burndown 26 task', '### Câu hỏi lượt đầu', '### Heatmap 26 task', '### Top điểm cần ôn',
                       '### Độ chính xác theo domain', '### Điểm các bài mock', '### Sổ lỗi theo nguyên nhân',
                       '### Làm lại cả đề', '### Thẻ Active Recall', '### Calibration', '### Thói quen học và sức khỏe'):
            self.assertIn(needle, page)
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
                         'Cổng G1', 'Chỉ là đề xuất'):
                self.assertNotIn(gone, page)
            for present in ('Các bài test trong question-bank', 'Phút thi thử trong 7 ngày qua'):
                self.assertIn(present, page)

    # ---- Readiness Index dang {diem}/{nguong}%
    def test_hero_is_score_over_green_threshold(self):
        green = dash.render(tr.report(today='2026-12-15', attempts=tr.three_domains()))
        self.assertIn('### 78,5/75%', green)
        self.assertIn('🟢 Đèn xanh: từ 75% trở lên', green)
        red = dash.render(tr.report(today='2026-12-15', mocks=[tr.mock('mock-1', '2026-12-12', 55, 55, 55, 55)]))
        self.assertIn('### 55/75%', red)
        self.assertIn('🔴 Đèn đỏ: dưới 65%', red)
        self.assertIn('Tạm tính từ mock-1', red)
        yellow = dash.render(tr.report(today='2026-12-15', mocks=[tr.mock('mock-1', '2026-12-12', 70, 70, 70, 70)]))
        self.assertIn('### 70/75%', yellow)
        self.assertIn('🟡 Đèn vàng: từ 65% đến dưới 75%', yellow)
        self.assertIn('### –/75%', dash.render(tr.report()))                      # chua co du lieu

    def test_hero_threshold_comes_from_config_not_from_code(self):
        cfg = copy.deepcopy(tr.CFG)
        cfg['rules']['ri_green_min'] = 80
        inp = {'cfg': cfg, 'today': tr.date(2026, 12, 15), 'tasks': tr.TASKS, 'plan': tr.PLAN, 'study_log': [],
               'attempts': tr.three_domains(), 'errors': [], 'mocks': [], 'generated_at': '2026-12-15T07:00:00'}
        page = dash.render(pmp_report.build_report(inp))
        self.assertIn('### 78,5/80%', page)
        self.assertIn('🟡 Đèn vàng: từ 65% đến dưới 80%', page)

    def test_hero_shows_delta_against_seven_days_ago(self):
        old = tr.three_domains('2026-12-01')
        new = tr.many('2026-12-12', 'PE1', 20, 20) + tr.many('2026-12-12', 'PR1', 20, 20) + tr.many('2026-12-12', 'BE1', 20, 20)
        page = dash.render(tr.report(today='2026-12-15', attempts=old + new))
        self.assertRegex(page, r'▲ \+[\d,]+ điểm so với 7 ngày trước')

    # ---- o so: chi con 3
    def test_summary_tiles_are_only_days_left_first_attempt_questions_and_buffer(self):
        t = tables(dash.render(rich_report()))[0]
        self.assertEqual(t[0], ['Còn đến kỳ thi', 'Câu lượt đầu', 'Buffer còn lại'])
        self.assertEqual(len(t), 3)
        self.assertTrue(t[1][0].startswith('**') and t[1][0].endswith('ngày**'))
        self.assertRegex(t[1][2], r'^\*\*\d+/\d+\*\*$')

    def test_buffer_tile_is_flagged_when_low(self):
        page = dash.render(tr.report(today='2026-12-15'))
        buffer_cell = tables(page)[0][1][2]
        self.assertEqual(buffer_cell.startswith('⚠️'), tr.report(today='2026-12-15')['progress']['buffer']['warn_low_before_check_day'])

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
        return table_with(dash.render(rich_report(**over)), 'Ngày')

    def test_test_minutes_table_per_day_and_per_test(self):
        sets = [tr.sset('lms-people', title='LMS People'), tr.sset('lms-process', title='LMS Process')]
        sessions = [with_minutes('lms-people', 1, '2026-12-10', 50, 98), with_minutes('lms-process', 1, '2026-12-10', 40, 100),
                    with_minutes('lms-people', 2, '2026-12-13', 60, 85)]
        page = dash.render(rich_report(sets=sets, review_sessions=sessions, review_schedule=[]))
        t = table_with(page, 'Ngày')
        self.assertEqual(t[0], ['Ngày', 'Tổng phút', '', 'Từng bài test'])
        self.assertEqual([r[0] for r in t[1:]], ['09/12/2026', '10/12/2026', '11/12/2026', '12/12/2026', '13/12/2026',
                                                 '14/12/2026', '15/12/2026'])             # 7 ngay, ke ca hom nay
        by = dict((r[0], r) for r in t[1:])
        self.assertEqual((by['10/12/2026'][1], by['10/12/2026'][3]), ('198', 'LMS People: 98 phút · LMS Process: 100 phút'))
        self.assertEqual((by['13/12/2026'][1], by['13/12/2026'][3]), ('85', 'LMS People: 85 phút'))
        self.assertEqual(by['11/12/2026'][1:], ['–', '', ''])                              # ngay khong lam
        self.assertTrue(by['10/12/2026'][2].startswith('`██████████`'))                   # ngay nhieu nhat = thanh day
        self.assertTrue(by['13/12/2026'][2].startswith('`████'))
        self.assertIn('**Tổng 7 ngày: 283 phút.**', page)
        self.assertNotIn('chưa ghi phút', page)

    def test_test_minutes_missing_minutes_are_not_counted_as_zero(self):
        sets = [tr.sset('lms-people', title='LMS People')]
        page = dash.render(rich_report(sets=sets, review_sessions=[with_minutes('lms-people', 1, '2026-12-10', 50, None),
                                                                   with_minutes('lms-people', 2, '2026-12-12', 60, 90)],
                                       review_schedule=[]))
        by = dict((r[0], r) for r in table_with(page, 'Ngày')[1:])
        self.assertEqual((by['10/12/2026'][1], by['10/12/2026'][3]), ('–', 'LMS People: chưa ghi phút'))
        self.assertEqual(by['12/12/2026'][1], '90')
        self.assertIn('**Tổng 7 ngày: 90 phút.**', page)
        self.assertIn('1 lượt chưa ghi phút nên không vào tổng', page)

    def test_test_minutes_window_excludes_older_days_and_empty_state(self):
        sets = [tr.sset('lms-people', title='LMS People')]
        page = dash.render(rich_report(sets=sets, review_sessions=[with_minutes('lms-people', 1, '2026-12-08', 50, 90)],
                                       review_schedule=[]))                                 # 7 ngay truoc: ngoai cua so
        self.assertIn('Chưa có bài test nào trong 7 ngày qua.', page)
        self.assertNotIn('08/12/2026', page.split('### Phút thi thử')[1].split('###')[0])

    # ---- cac muc con lai
    def test_heatmap_has_26_rows_with_flag_for_red_and_dash_for_unmeasured(self):
        page = dash.render(tr.report(attempts=tr.many('2026-12-01', 'PR1', 5, 12) + tr.many('2026-12-01', 'PR2', 11, 12)))
        t = table_with(page, 'Domain', 'Task')
        rows = dict((r[1], r) for r in t[1:])
        self.assertEqual(len(rows), 26)
        self.assertEqual(rows['PR1'][5:], ['42%', '🔴 dưới 65%'])
        self.assertEqual(rows['PR2'][5:], ['92%', ''])
        self.assertEqual((rows['PE1'][4], rows['PE1'][5], rows['PE1'][6]), ('', '–', 'chưa đủ 10 câu'))
        self.assertTrue(rows['PR2'][4].startswith('`█████████'))

    def test_domain_table_flags_below_the_configured_warning(self):
        page = dash.render(rich_report(attempts=tr.many('2026-12-01', 'PE1', 15, 30) + tr.many('2026-12-01', 'PR1', 28, 30)
                                       + tr.many('2026-12-01', 'BE1', 27, 30)))
        rows = dict((r[0], r) for r in table_with(page, 'Domain', 'Số câu')[1:])
        self.assertEqual(rows['People'][5], '🟠 dưới ngưỡng')                          # 50% < 70%
        self.assertEqual(rows['Process'][5], '')

    def test_mock_table_uses_threshold_of_the_source(self):
        page = dash.render(rich_report())
        t = table_with(page, 'Mã')
        self.assertEqual(t[1][:4], ['mock-1', '12/12/2026', 'study_hall', '63%'])
        self.assertEqual(t[1][-1], '🟠 chưa đạt')                                       # 63 < 65 (Study Hall)
        for d in ('12/12/2026', '20/12/2026', '03/01/2027', '09/01/2027'):
            self.assertIn(d, page)                                                      # ngay mock theo ke hoach
        self.assertIn('65% tổng', page)

    def test_error_log_table_and_mindset_chip(self):
        page = dash.render(rich_report())
        t = table_with(page, 'Nguyên nhân')
        self.assertEqual(len(t) - 1, 3)                                                  # chi cac nguyen nhan da co loi
        self.assertIn('Nhóm ②③④', page)
        self.assertIn('Loại bẫy trong nhóm ②③④', page)

    def test_review_section_lists_rounds_and_due_status(self):
        page = dash.render(rich_report())
        t = table_with(page, 'Đề')
        self.assertEqual(dict((r[0], r[2]) for r in t[1:])['lms-people'], 'L1 70% → L2 85%')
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
        rows = tr.three_domains() + tr.many('2026-12-01', 'PE1', 5, 12)
        inp = {'cfg': tr.CFG, 'today': tr.date(2026, 12, 15), 'tasks': tasks, 'plan': tr.PLAN,
               'study_log': [], 'attempts': rows, 'errors': [],
               'mocks': [tr.mock(evil, '2026-12-12', 60, 60, 60, 60, source=evil)],
               'sets': [tr.sset('s-1', title=evil)], 'review_sessions': [with_minutes('s-1', 1, '2026-12-14', 50, 90)],
               'review_schedule': [tr.sched('s-1', 2, '2026-12-20')], 'generated_at': '2026-12-15T07:00:00'}
        page = dash.render(pmp_report.build_report(inp))
        self.assertEqual(table_problems(page), [])                                       # dau | khong lam vo bang
        self.assertIsNone(raw_html(page))
        self.assertNotIn('[l](', page)                                                  # khong thanh lien ket
        self.assertNotIn('**x**', page)
        self.assertIn('\\<img src=x', page)                                              # con o dang van ban, da bi vo hieu
        self.assertIn('\\<script>alert(1)\\</script>', page)
        self.assertGreaterEqual(page.count('\\|'), 4)                                    # task, mock, nguon, ten de, phut

    def test_threshold_labels_are_not_hardcoded_to_a_number_from_code(self):
        cfg = copy.deepcopy(tr.CFG)
        cfg['rules']['domain_warn_pct'] = 33
        inp = {'cfg': cfg, 'today': tr.date(2026, 12, 15), 'tasks': tr.TASKS, 'plan': tr.PLAN, 'study_log': [],
               'attempts': tr.many('2026-12-01', 'PE1', 15, 30), 'errors': [], 'mocks': [], 'generated_at': '2026-12-15T07:00:00'}
        page = dash.render(pmp_report.build_report(inp))
        self.assertIn('Mức cảnh báo 33%.', page)
        self.assertNotIn('dưới ngưỡng', page)                                            # 50% > 33%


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
        self.log('--tasks', 'PR1')
        self.error(cause='2', trap='1', phrase='x')
        self.run_cli('mock', '--source', 'lms', '--total', '70', '--people', '70', '--process', '70', '--be', '70', '--date', '2026-12-12')
        before = self.snapshot()
        code, out, err = self.run_cli('dashboard')
        self.assertEqual(code, 0, err)
        self.assertIn('dashboard.md', out)
        self.assertEqual(self.snapshot(), before)
        page = self.read_dashboard()
        self.assertTrue(page.startswith('# Dashboard ôn thi PMP'))
        self.assertIn('mock-1', page)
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

    def test_dashboard_and_report_agree_on_ri(self):
        self.run_cli('mock', '--source', 'lms', '--total', '70', '--people', '70', '--process', '70', '--be', '70', '--date', '2026-12-12')
        code, out, err = self.run_cli('report', '--json')
        import json
        with open(os.path.join(self.tmp, 'out', 'report.json'), encoding='utf-8') as f:
            value = json.load(f)['overview']['ri']['value']
        self.run_cli('dashboard')
        self.assertIn('### %s/75%%' % dash.num(value, 1), self.read_dashboard())

    def test_lms_sets_and_minutes_flow_into_the_dashboard(self):
        self.run_cli('sets', 'add', '--id', 'lms-people', '--title', 'LMS Domain People', '--source', 'lms', '--domain', 'people', '--n', '80')
        self.run_cli('review', '--set', 'lms-people', '--correct', '45', '--minutes', '98', '--date', '2026-12-14')
        self.run_cli('dashboard')
        page = self.read_dashboard()
        row = table_with(page, 'Bài test')[1]
        self.assertEqual(row[:3], ['LMS Domain People', '45/80', '14/12/2026'])
        self.assertRegex(row[3], r'^\d\d/\d\d/\d{4}$')                                   # ngay lam lai do script xep
        by = dict((r[0], r) for r in table_with(page, 'Ngày')[1:])
        self.assertEqual((by['14/12/2026'][1], by['14/12/2026'][3]), ('98', 'LMS Domain People: 98 phút'))


if __name__ == '__main__':
    unittest.main()
