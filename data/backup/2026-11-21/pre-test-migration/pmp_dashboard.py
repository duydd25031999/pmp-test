"""pmp_dashboard.py - sinh out/dashboard.md tu report (pmp_report.build_report).

Ham thuan tuy: render(rep) -> chuoi Markdown. Khong doc/ghi file, khong goi mang.
Mot file .md duy nhat, doc duoc bang bat ky trinh xem Markdown hay trinh soan thao van ban.

Cach trinh bay (khong co SVG/CSS/JS nen khong co bieu do ve):
  - bieu do duoc thay bang BANG SO LIEU; xu huong dai la sparkline Unicode (▁▂▃▄▅▆▇█), do lon la thanh khoi (█░)
  - trang thai luon di kem bieu tuong (emoji) va chu, khong bao gio chi co mot dau hieu
  - moi chuoi lay tu CSV (ten de, tieu de task, nguon...) di qua esc(): khong the tao bang, in dam, lien ket hay the HTML
    (chuoi do chinh ta viet va cho phep bao Markdown thi boc bang raw())
  - nguong va so dich lay tu report (tuc config.json), khong hard-code
"""
import re

from pmp_report import DOMAIN_LABEL, DOMAINS, num

SPARK = '▁▂▃▄▅▆▇█'
ICON = {'good': '🟢', 'warning': '🟡', 'serious': '🟠', 'critical': '🔴', 'info': 'ℹ️'}


# ------------------------------------------------------------------ van ban
class Raw(str):
    """Chuoi Markdown do chinh ta viet; esc() giu nguyen."""


def raw(s):
    return Raw(s)


def esc(s):
    """Escape chuoi lay tu du lieu (CSV) cho Markdown, ke ca trong o bang. Chi escape cai that su pha Markdown:
    xuong dong -> dau cach; \\ ` * [ ] | ~ luon; _ khi dung o ranh gioi tu (study_hall giu nguyen); < khi co the mo the HTML
    (`<=` giu nguyen); > o dau chuoi; &ten; va &#so; (thanh thuc the HTML)."""
    if isinstance(s, Raw):
        return str(s)
    s = re.sub(r'\s+', ' ', str(s)).strip()
    s = re.sub(r'([\\`*\[\]|~])', r'\\\1', s)
    s = re.sub(r'(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])', r'\\_', s)
    s = re.sub(r'<(?=[A-Za-z/!?])', r'\\<', s)
    s = re.sub(r'^>', r'\\>', s)
    return re.sub(r'&(#?\w+;)', r'&amp;\1', s)


def dm(iso):
    return '%s/%s' % (iso[8:10], iso[5:7])


def dmy(iso):
    return '%s/%s/%s' % (iso[8:10], iso[5:7], iso[0:4])


def pct_s(v, digits=1):
    return '–' if v is None else num(v, digits) + '%'


def table(headers, rows, align=''):
    """Bang Markdown. Moi o di qua esc(); align: moi ky tu mot cot, 'l' (mac dinh), 'r' hoac 'c'."""
    align = (align + 'l' * len(headers))[:len(headers)]
    sep = {'l': '---', 'r': '---:', 'c': ':---:'}
    lines = ['| ' + ' | '.join(esc(h) for h in headers) + ' |', '| ' + ' | '.join(sep[a] for a in align) + ' |']
    for r in rows:
        lines.append('| ' + ' | '.join(esc(c) for c in r) + ' |')
    return '\n'.join(lines)


def tiles(items):
    """items: [(nhan, gia_tri, ghi_chu, can_chu_y)] -> bang: nhan / gia tri in dam / ghi chu."""
    values = [raw(('⚠️ ' if i[3] else '') + '**%s**' % esc(i[1])) for i in items]
    return table([i[0] for i in items], [values, [i[2] for i in items]])


def bar(value, vmax=100.0, width=10):
    """Thanh khoi trong dau backtick de thang hang (rong khi chua co gia tri)."""
    if value is None or not vmax:
        return ''
    k = int(round(width * max(0.0, min(float(value), float(vmax))) / float(vmax)))
    return raw('`%s%s`' % ('█' * k, '░' * (width - k)))


def spark(vals, lo=None, hi=None, width=28):
    """Duong xu huong dang chu: lay mau deu khi dai hon `width` (luon giu diem cuoi); None -> dau cham giua."""
    pts = list(vals)
    if len(pts) > width:
        pts = [pts[int(round(i * (len(pts) - 1) / float(width - 1)))] for i in range(width)]
    known = [v for v in pts if v is not None]
    if not known:
        return ''
    lo = min(known) if lo is None else lo
    hi = max(known) if hi is None else hi
    span = float(hi - lo) or 1.0
    chars = ''.join('·' if v is None else SPARK[max(0, min(len(SPARK) - 1, int(round((v - lo) / span * (len(SPARK) - 1)))))]
                    for v in pts)
    return raw('`%s`' % chars)


def chip(kind, text):
    return raw('%s %s' % (ICON[kind], esc(text)))


def note(text):
    """Dong chu thich nghieng. `text` la van ban chinh ta viet hoac ly do do report sinh ra (khong chua chuoi tu CSV);
    muon dua chuoi tu CSV vao day thi phai di qua esc() truoc."""
    return '_%s_' % text


def empty(reason):
    return note(reason)


def section(title, *blocks):
    return '\n\n'.join(['## %s' % title] + [b for b in blocks if b])


def sub(title, desc, *blocks):
    head = '### %s' % title
    return '\n\n'.join([head] + ([note(desc)] if desc else []) + [b for b in blocks if b])


# ---------------------------------------------------------------- thanh phan
def build_head(rep):
    o = rep['overview']
    return '# Dashboard ôn thi PMP\n\n%s · còn %d ngày đến kỳ thi %s' % (dmy(o['today']), o['days_left'], dmy(o['exam_date']))


def build_hero(rep):
    """Readiness Index dang {diem hien tai}/{nguong den xanh}%."""
    o = rep['overview']
    ri = o['ri']
    bands = o['ri_bands']
    value = ri.get('value')
    light = o.get('light')
    target = num(bands['green_min'], 0)
    lines = ['## Readiness Index', '### %s/%s%%' % ('–' if value is None else num(value, 1), target),
             note('Điểm hiện tại trên ngưỡng đèn xanh %s%%.' % target)]
    label = {'green': ('good', 'Đèn xanh: từ %s%% trở lên' % target),
             'yellow': ('warning', 'Đèn vàng: từ %s%% đến dưới %s%%' % (num(bands['yellow_min'], 0), target)),
             'red': ('critical', 'Đèn đỏ: dưới %s%%' % num(bands['yellow_min'], 0))}.get(light)
    if label:
        lines.append(str(chip(*label)))
    if value is None:
        lines.append('Chưa đủ dữ liệu: %s' % esc(ri.get('reason', '')))
    else:
        basis = ('Trên %d câu lượt đầu gần nhất.' % ri['n']) if ri['basis'] == 'attempts' \
            else 'Tạm tính từ %s vì chưa đủ câu lẻ theo domain.' % ri.get('mock_id', 'bài mock gần nhất')
        lines.append(esc(basis))
    d = o.get('ri_delta_7d')
    if d is not None:
        lines.append('%s %s điểm so với 7 ngày trước' % ('▲' if d > 0 else ('▼' if d < 0 else '■'),
                                                          ('+' if d > 0 else '') + num(d, 1)))
    return '\n\n'.join(lines)


def build_tiles(rep):
    o, p = rep['overview'], rep['progress']
    where = 'D%s/57 · %s' % (o['day_no'], o['phase']) if o['day_no'] else 'chưa vào lịch ôn'
    q = p['questions']
    if q.get('status') == 'ok':
        qd = ('Câu lượt đầu', str(q['done']), 'mục tiêu %d–%d · nên đạt %s'
              % (q['target']['min'], q['target']['max'], num(q['expected_by_yesterday'], 0)), False)
    else:
        qd = ('Câu lượt đầu', '–', 'chưa có attempts.csv', False)
    b = p['buffer']
    return tiles([('Còn đến kỳ thi', '%d ngày' % o['days_left'], '%s · %s' % (dmy(o['exam_date']), where), False), qd,
                  ('Buffer còn lại', '%d/%d' % (b['remaining'], b['total']), b['rule'], b['warn_low_before_check_day'])])


def build_tests(rep):
    """Cac bai test trong question-bank: ten, so cau dung/tong cua lan lam gan nhat, ngay lam gan nhat, ngay du dinh tiep theo.
    Sap giam dan theo ngay du dinh tiep theo (xa nhat truoc); de chua co lich xuong cuoi."""
    sb = rep['review_queue']['sets']
    desc = 'Số câu đúng/tổng ở lần làm gần nhất. Sắp theo ngày dự định làm tiếp theo, xa nhất trước.'
    if sb['status'] != 'ok':
        return section('Các bài test trong question-bank', empty(sb.get('reason', 'Chưa có đề nào.')))
    items = sorted(sb['items'], key=lambda x: x['title'])
    items = sorted(items, key=lambda x: x['next']['due_date'] if x['next'] else '', reverse=True)
    rows = []
    for x in items:
        last = x['rounds'][-1] if x['rounds'] else None
        if x['next']:
            nxt = dmy(x['next']['due_date'])
        else:
            nxt = 'đã thuộc' if x['status'] == 'mastered' else '–'
        rows.append([x['title'] or x['set_id'], '%d/%d' % (last['correct'], last['n']) if last else '–',
                     dmy(last['date']) if last else '–', nxt])
    return section('Các bài test trong question-bank', note(desc),
                   table(['Bài test', 'Số câu đúng/tổng số câu', 'Ngày làm gần nhất', 'Ngày dự định làm tiếp theo'], rows))


def build_test_minutes(rep):
    """Phut thi thu trong 7 ngay qua: tong thoi gian cua tung bai test trong moi ngay lam."""
    m = rep['review_queue']['sets']['minutes_7d']
    days = m['days']
    title = 'Phút thi thử trong %d ngày qua' % m['window_days']
    desc = 'Tổng thời gian làm từng bài test trong mỗi ngày làm, tính cả hôm nay.'
    if not any(d['tests'] for d in days):
        return sub(title, desc, empty('Chưa có bài test nào trong %d ngày qua.' % m['window_days']))
    peak = max([d['total_min'] for d in days] + [1])
    rows, missing = [], 0
    for d in days:
        if not d['tests']:
            rows.append([dmy(d['date']), '–', '', ''])
            continue
        missing += d['tests_without_minutes']
        total = d['total_min'] if len(d['tests']) > d['tests_without_minutes'] else None
        detail = ' · '.join('%s: %s' % (t['title'], '%d phút' % t['minutes'] if t['minutes'] is not None else 'chưa ghi phút')
                            for t in d['tests'])
        rows.append([dmy(d['date']), '–' if total is None else total, bar(total, peak), detail])
    out = [table(['Ngày', 'Tổng phút', '', 'Từng bài test'], rows, 'lrll'), '**Tổng %d ngày: %d phút.**' % (m['window_days'], m['total_min'])]
    if missing:
        out.append(note('%d lượt chưa ghi phút nên không vào tổng; ghi bằng dòng "- Minutes:" trong answer-vN.md hoặc `review --minutes`.'
                        % missing))
    return sub(title, desc, *out)


# --- tien do
def build_progress(rep):
    p = rep['progress']
    parts = []
    t = p['tasks']
    bd = t['burndown']
    if bd:
        rows = []
        for name, key in (('Kế hoạch', 'planned_remaining'), ('Thực tế', 'actual_remaining')):
            vals = [x[key] for x in bd]
            rows.append([name, spark(vals, 0, t['total']), '–' if vals[0] is None else vals[0], '–' if vals[-1] is None else vals[-1]])
        parts.append(sub('Burndown %d task' % t['total'], 'Số task chưa được chạm; đường thực tế nên bám đường kế hoạch.',
                         table(['', 'Xu hướng %s–%s' % (dm(bd[0]['date']), dm(bd[-1]['date'])), 'Đầu kỳ', 'Đến %s' % dm(bd[-1]['date'])],
                               rows, 'llrr')))
    else:
        parts.append(sub('Burndown %d task' % t['total'], '', empty('Chưa đến ngày bắt đầu ôn (%s).' % dmy(rep['overview']['today']))))
    parts.append(build_test_minutes(rep))
    q = p['questions']
    if q.get('status') == 'ok' and q.get('burnup'):
        bu = q['burnup']
        ymax = max(q['target']['max'], max(x['done'] for x in bu))
        rows = [['Kỳ vọng', spark([x['expected'] for x in bu], 0, ymax), num(bu[-1]['expected'], 0)],
                ['Đã làm', spark([x['done'] for x in bu], 0, ymax), bu[-1]['done']]]
        parts.append(sub('Câu hỏi lượt đầu', 'Mục tiêu %d–%d câu; đường kỳ vọng theo tỷ lệ giờ kế hoạch.'
                         % (q['target']['min'], q['target']['max']),
                         table(['', 'Xu hướng %s–%s (thang 0–%d)' % (dm(bu[0]['date']), dm(bu[-1]['date']), ymax),
                                'Đến %s' % dm(bu[-1]['date'])], rows, 'llr')))
    else:
        parts.append(sub('Câu hỏi lượt đầu', '', empty(q.get('reason', 'Chưa có dữ liệu.'))))
    return section('Tiến độ so với kế hoạch', *parts)


# --- diem yeu
def build_weakness(rep):
    h = rep['heatmap']
    o = rep['overview']
    parts = []
    if h['status'] != 'ok':
        parts.append(sub('Heatmap 26 task', '', empty(h.get('reason', 'Chưa có dữ liệu.'))))
    else:
        rows = []
        for dom in DOMAINS:
            for t in [x for x in h['tasks'] if x['domain'] == dom]:
                if t['status'] == 'red':
                    flag = chip('critical', 'dưới %s%%' % num(h['red_below'], 0))
                elif t['pct'] is None:
                    flag = 'chưa đủ %d câu' % h['min_n']
                else:
                    flag = ''
                rows.append([DOMAIN_LABEL[dom], t['task_code'], t['title'], t['n'], bar(t['pct']), pct_s(t['pct'], 0), flag])
        domain_only = rep['data_status'].get('attempts_domain_only', 0)
        extra = note('%d câu lượt đầu chỉ có domain, chưa gắn task nên không nằm trong heatmap này (vẫn tính vào RI và độ '
                     'chính xác theo domain).' % domain_only) if domain_only else ''
        parts.append(sub('Heatmap 26 task', 'Độ chính xác trên %d câu lượt đầu gần nhất của từng task; thanh đầy hơn là cao hơn.' % h['window'],
                         table(['Domain', 'Task', 'Tên task', 'Số câu', 'Thanh', '% đúng', 'Ghi chú'], rows, 'lllrlrl'), extra))
    pri = rep['priorities']
    if pri:
        rows = [[x['rank'], x['task_code'], x['title'], pct_s(x['pct']), x['n'], num(x['expected_loss_pts'], 2)] for x in pri]
        parts.append(sub('Top điểm cần ôn', 'Xếp theo điểm mất kỳ vọng = trọng số task × (100 − % đúng).',
                         table(['Hạng', 'Task', 'Tên', '% đúng', 'Số câu', 'Điểm mất kỳ vọng'], rows, 'rllrrr')))
    else:
        parts.append(sub('Top điểm cần ôn', '', empty('Chưa task nào đủ %d câu lượt đầu.' % h.get('min_n', 10))))
    by = o['ri']['by_domain']
    rows = []
    for dom in DOMAINS:
        d = by[dom]
        low = d['pct'] is not None and d['pct'] < o['domain_warn_pct']
        rows.append([DOMAIN_LABEL[dom], d['n'], d['correct'], bar(d['pct']), pct_s(d['pct']),
                     chip('serious', 'dưới ngưỡng') if low else ''])
    parts.append(sub('Độ chính xác theo domain', 'Mức cảnh báo %s%%.' % num(o['domain_warn_pct'], 0),
                     table(['Domain', 'Số câu', 'Đúng', 'Thanh', '% đúng', 'Cảnh báo'], rows, 'lrrlrl')))
    return section('Điểm mạnh, điểm yếu', *parts)


# --- mock + loi
def build_mock_and_errors(rep):
    m, e = rep['mocks'], rep['errors']
    parts = []
    planned = ', '.join(dmy(d) for d in m['planned_dates'])
    if m['status'] == 'ok':
        rows = [[x['mock_id'], dmy(x['date']), x['source'], pct_s(x['total_pct'], 0), pct_s(x['people_pct'], 0),
                 pct_s(x['process_pct'], 0), pct_s(x['be_pct'], 0),
                 chip('good', 'đạt') if x['meets_total'] and x['meets_floor'] else chip('serious', 'chưa đạt')] for x in m['items']]
        extra = []
        if m['missing_planned']:
            extra.append(note('Mock đến hạn mà chưa ghi: %s.' % ', '.join(dmy(d) for d in m['missing_planned'])))
        parts.append(sub('Điểm các bài mock', 'So với ngưỡng của nguồn đề (%s%% tổng). Mock theo kế hoạch: %s.'
                         % (num(m['latest']['total_threshold'], 0), planned),
                         table(['Mã', 'Ngày', 'Nguồn', 'Tổng', 'People', 'Process', 'BE', 'So ngưỡng nguồn'], rows, 'llrrrrrl'), *extra))
    else:
        parts.append(sub('Điểm các bài mock', '', empty('Chưa có bài mock. Theo kế hoạch: %s.' % planned)))
    if e['status'] == 'ok':
        top = max(c['n'] for c in e['by_cause'])
        rows = [['%d. %s' % (c['cause'], c['label']), c['n'], bar(c['n'], top), pct_s(c['pct']), pct_s(c['cum_pct'])] for c in e['by_cause']]
        mind = e['mindset']
        chips = [chip('critical' if mind['flag'] else 'good', 'Nhóm ②③④: %s%% (ngưỡng %d%%)%s'
                      % (num(mind['pct']), mind['threshold_pct'], ', vượt ngưỡng' if mind['flag'] else ''))]
        rp = e['repeat_last7']
        if rp['of']:
            chips.append(chip('critical' if rp['flag'] else 'good', 'Lỗi lặp 7 ngày: %d/%d (%s%%)' % (rp['n'], rp['of'], num(rp['pct']))))
        body = [' · '.join(str(c) for c in chips), table(['Nguyên nhân', 'Số lỗi', 'Thanh', 'Tỷ lệ', 'Lũy kế'], rows, 'lrlrr')]
        if e['trap_breakdown']:
            body.append('**Loại bẫy trong nhóm ②③④**')
            body.append(table(['Loại bẫy', 'Số lỗi'], [[t['label'], t['n']] for t in e['trap_breakdown']], 'lr'))
        parts.append(sub('Sổ lỗi theo nguyên nhân', '%d lỗi; dòng nhiều nhất là chỗ nên xử lý trước.' % e['total'], *body))
    else:
        parts.append(sub('Sổ lỗi theo nguyên nhân', '', empty(e.get('reason', 'Chưa có lỗi nào.'))))
    return section('Mock và sổ lỗi', *parts)


# --- on tap ngat quang
def due_text(x):
    if x['status'] == 'mastered':
        return chip('good', 'đã thuộc')
    if x['not_started']:
        return chip('info', 'chưa làm lượt đầu')
    if not x['next']:
        return chip('info', 'chưa có lịch')
    if x['overdue_days'] > 0:
        return chip('serious' if x['overdue_warn'] else 'warning', 'trễ %d ngày (hạn %s)' % (x['overdue_days'], dm(x['next']['due_date'])))
    if x['due_today']:
        return chip('warning', 'đến hạn hôm nay')
    return chip('info', 'lượt %d hạn %s' % (x['next']['round'], dm(x['next']['due_date'])))


def build_review(rep):
    rq = rep['review_queue']
    parts = []
    sb = rq['sets']
    if sb['status'] == 'ok':
        rows = [[x['set_id'], x['n_questions'] or 0,
                 ' → '.join('L%d %s' % (r['round'], pct_s(r['pct'], 0)) for r in x['rounds']) or '–', due_text(x)] for x in sb['items']]
        parts.append(sub('Làm lại cả đề (Spaced Repetition)', 'Khoảng cách 3/7/14 ngày; mỗi lượt là điểm của lượt đó.',
                         table(['Đề', 'Số câu', 'Điểm qua các lượt', 'Trạng thái'], rows, 'lrll')))
    else:
        parts.append(sub('Làm lại cả đề (Spaced Repetition)', '', empty(sb.get('reason', ''))))
    c = rq['cards']
    if c.get('status') == 'ok':
        rt = c['retention']
        top = max(max(c['boxes'].values()), 1) if c['boxes'] else 1
        parts.append(sub('Thẻ Active Recall', 'Nhớ đúng thì lên hộp; quên thì về hộp 1.',
                         tiles([('Thẻ đến hạn', str(c['due']), '%d thẻ tổng' % c['total'], False),
                                ('Thẻ quá hạn', str(c['overdue']), 'khối lượng 1 ngày: %d' % c['daily_volume'], c['overdue_exceeds_daily_volume']),
                                ('Retention %d ngày' % rt['window_days'], pct_s(rt['pct'], 0),
                                 'từ %d lần ôn · ngưỡng %d%%' % (rt['reviews'], rt['min_pct']), rt['flag'])]),
                         table(['Hộp', 'Số thẻ', 'Thanh'], [['Hộp %s' % k, v, bar(v, top)] for k, v in sorted(c['boxes'].items())], 'lrl')))
    else:
        parts.append(sub('Thẻ Active Recall', '', empty(c.get('reason', ''))))
    oc = rq['question_outcomes']
    cw = rq['confident_wrong']
    if oc.get('status') == 'ok':
        names = [('stable', 'Vững (đúng mọi lượt)'), ('learned', 'Đã học (sai rồi đúng)'),
                 ('regressed', 'Quên lại (đúng rồi sai)'), ('persistent', 'Sai dai dẳng')]
        top = max(max(oc['counts'].values()), 1)
        extra = ''
        if oc['persistent_without_card']:
            extra = note('%d câu sai dai dẳng chưa có thẻ ôn (dùng `card add --origin leech`).' % oc['persistent_without_card'])
        parts.append(sub('Câu hỏi qua các lượt làm lại', 'Dựa trên hai lượt gần nhất của mỗi câu.',
                         table(['Nhóm', 'Số câu', 'Thanh'], [[lab, oc['counts'][k], bar(oc['counts'][k], top)] for k, lab in names], 'lrl'),
                         extra))
    else:
        parts.append(sub('Câu hỏi qua các lượt làm lại', '', empty(oc.get('reason', ''))))
    if cw['queue_size']:
        rows = [[q['question_ref'], q['task_code'] or '–', q['confidence'],
                 'chưa có trong sổ lỗi' if not q['in_error_log'] else 'làm lại %s' % q['retest_due'].upper()] for q in cw['queue'][:8]]
        parts.append(sub('Tự tin nhưng sai: cần làm lại', '%d câu trong hàng đợi D+2 và D+7.' % cw['queue_size'],
                         table(['Câu', 'Task', 'Tự tin', 'Việc cần làm'], rows, 'llrl')))
    return section('Ôn tập ngắt quãng và Active Recall', *parts)


# --- thoi quen + calibration
def build_habits_and_calibration(rep):
    hb, cal = rep['habits'], rep['calibration']
    parts = []
    st, wb = hb['study'], hb['wellbeing']
    items = []
    if st.get('status') == 'ok':
        a = st['active_share']
        items.append(('Học chủ động (7 ngày)', pct_s(a['last7_pct'], 0), 'ngưỡng %d%% từ tuần 3' % a['threshold_pct'], a['flag']))
        items.append(('Chuỗi ngày học', '%d' % st['streak_days'], 'dài nhất %d ngày' % st['longest_streak_days'], False))
    if wb.get('status') == 'ok' and wb['last7']['entries']:
        l7 = wb['last7']
        items.append(('Ngủ trung bình', '%s giờ' % num(l7['avg_sleep_h']),
                      '%d đêm dưới %s giờ' % (l7['short_sleep_days'], wb['thresholds']['sleep_warn_h']), bool(l7['short_sleep_days'])))
        items.append(('Mệt trung bình', num(l7['avg_fatigue']),
                      '%d ngày mệt >= %d' % (l7['high_fatigue_days'], wb['thresholds']['fatigue_warn']), wb['high_fatigue_run_days'] >= 2))
    body = [tiles(items)] if items else []
    if st.get('status') == 'ok' and st['weekly']:
        body.append(table(['Tuần', 'Phút', '% chủ động', 'Thanh', 'Phút hiệu quả'],
                          [['Tuần %d' % x['week'], x['minutes'], pct_s(x['active_pct'], 0), bar(x['active_pct']), num(x['effective_min'])]
                           for x in st['weekly']], 'lrrlr'))
    if body:
        parts.append(sub('Thói quen học và sức khỏe', 'Chủ động = questions, anki, error_review, mock; đọc và xem video là thụ động.', *body))
    else:
        parts.append(sub('Thói quen học và sức khỏe', '', empty('Chưa có dữ liệu study_log.csv hoặc wellbeing.csv.')))
    if cal.get('status') == 'ok':
        lv = [x for x in cal['by_confidence'] if x['n']]
        ar = cal['active_recall']
        eff = ar['effect_pts_vs_no_recall']
        m = cal['matrix']
        parts.append(sub('Calibration: có biết mình sai không', 'Tự tin (kỳ vọng) và thực tế đúng nên gần bằng nhau; thực tế thấp hơn nghĩa là tự tin quá mức.',
                         tiles([('Tự tin mà sai', pct_s(cal['overconfident_wrong_pct'], 0), 'ngưỡng %d%%' % cal['overconfident_threshold_pct'],
                                 cal['overconfident_flag']),
                                ('Bias', '%s điểm' % num(cal['bias_pts']), 'tự tin trừ tỷ lệ đúng', cal['bias_flag']),
                                ('Brier', num(cal['brier'], 3), 'càng thấp càng chuẩn', False)]),
                         table(['Mức tự tin', 'Số câu', 'Tự tin (kỳ vọng)', 'Thực tế đúng', 'Thanh thực tế'],
                               [['Mức %d' % x['confidence'], x['n'], pct_s(x['expected_pct'], 0), pct_s(x['accuracy_pct'], 0),
                                 bar(x['accuracy_pct'])] for x in lv], 'lrrrl'),
                         table(['', 'Đúng', 'Sai'], [['Tự tin (>=4)', m['confident_right']['n'], m['confident_wrong']['n']],
                                                    ['Chưa chắc (<=3)', m['unsure_right']['n'], m['unsure_wrong']['n']]], 'lrr'),
                         note('Tự nêu đáp án trước khi xem lựa chọn: %s.' % (
                             '%s%s điểm so với xem luôn' % ('+' if eff >= 0 else '', num(eff)) if eff is not None
                             else 'chưa đủ câu để so sánh'))))
    else:
        parts.append(sub('Calibration: có biết mình sai không', '', empty(cal.get('reason', 'Chưa có dữ liệu tự tin.'))))
    return section('Thói quen và calibration', *parts)


def build_footer(rep):
    tables = rep['data_status']['tables']
    blocks = ['---',
              note('Tạo lúc %s từ dữ liệu trong data/; chỉ lượt làm đầu (first_attempt = 1) vào RI, heatmap, calibration. '
                   'Mọi ngưỡng ở config.json là ngưỡng kinh nghiệm, không phải điểm đỗ.' % rep['generated_at'].replace('T', ' '))]
    if tables:
        blocks += ['**Số dòng từng bảng dữ liệu**', table(list(tables), [[tables[k] for k in tables]], 'r' * len(tables))]
    return '\n\n'.join(blocks)


# --------------------------------------------------------------------- render
def render(rep):
    return '\n\n'.join([
        build_head(rep),
        build_hero(rep),
        build_tiles(rep),
        build_tests(rep),
        build_progress(rep),
        build_weakness(rep),
        build_mock_and_errors(rep),
        build_review(rep),
        build_habits_and_calibration(rep),
        build_footer(rep)]) + '\n'
