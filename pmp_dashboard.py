"""pmp_dashboard.py - sinh out/dashboard.md tu report (pmp_report.build_report).

Ham thuan tuy: render(rep) -> chuoi Markdown. Khong doc/ghi file, khong goi mang.
Mot file .md duy nhat, doc duoc bang bat ky trinh xem Markdown hay trinh soan thao van ban.

Cach trinh bay (khong co SVG/CSS/JS nen khong co bieu do ve):
  - bieu do duoc thay bang BANG SO LIEU; do lon la so va phan tram, khong co thanh khoi hay duong xu huong
  - trang thai luon di kem bieu tuong (emoji) va chu, khong bao gio chi co mot dau hieu
  - moi chuoi lay tu CSV (ten de, tieu de task, nguon...) di qua esc(): khong the tao bang, in dam, lien ket hay the HTML
    (chuoi do chinh ta viet va cho phep bao Markdown thi boc bang raw())
  - nguong va so dich lay tu report (tuc config.json), khong hard-code
"""
import re
from datetime import date

from pmp_report import DOMAIN_LABEL, DOMAINS, TRAP_CODES, num

ICON = {'good': '🟢', 'warning': '🟡', 'serious': '🟠', 'critical': '🔴', 'info': 'ℹ️'}


# ------------------------------------------------------------------ van ban
class Raw(str):
    """Chuoi Markdown do chinh ta viet; esc() giu nguyen."""


def _target(t):
    return str(t['min']) if t['min'] == t['max'] else '%d–%d' % (t['min'], t['max'])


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
        lines.append(esc('Trên %d câu lượt đầu gần nhất.' % ri['n']))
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
        goal = q['target']['min']
        qd = ('Câu lượt đầu', '%d/%s' % (q['done'], _target(q['target'])),
              pct_s(100.0 * q['done'] / goal, 1) if goal else '–', False)
    else:
        qd = ('Câu lượt đầu', '–', 'chưa có attempts.csv', False)
    return tiles([('Còn đến kỳ thi', '%d ngày' % o['days_left'], '%s · %s' % (dmy(o['exam_date']), where), False), qd])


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
            nxt = 'đã đủ lượt' if x['status'] == 'mastered' else '–'
        rows.append([x['title'] or x['set_id'], '%d/%d' % (last['correct'], last['n']) if last else '–',
                     dmy(last['date']) if last else '–', nxt])
    return section('Các bài test trong question-bank', note(desc),
                   table(['Bài test', 'Số câu đúng/tổng số câu', 'Ngày làm gần nhất', 'Ngày dự định làm tiếp theo'], rows))


def build_test_minutes(rep):
    """Phut thi thu trong 7 ngay qua: liet ke cac bai test lam trong ngay; tong phut = tong so phut cua cac bai test do."""
    m = rep['review_queue']['sets']['minutes_7d']
    days = m['days']
    title = 'Phút thi thử trong %d ngày qua' % m['window_days']
    desc = 'Các bài test đã làm trong ngày; tổng phút là tổng số phút của các bài test đó (cột minutes trong sets.csv).'
    if not any(d['tests'] for d in days):
        return sub(title, desc, empty('Chưa có bài test nào trong %d ngày qua.' % m['window_days']))
    rows, missing = [], 0
    for d in days:
        if not d['tests']:
            rows.append([dmy(d['date']), '–', ''])
            continue
        missing += d['tests_without_minutes']
        total = d['total_min'] if len(d['tests']) > d['tests_without_minutes'] else None
        detail = ' · '.join('%s%s: %s' % (t['title'], ' (%d lượt)' % t['sessions'] if t['sessions'] > 1 else '',
                                          '%d phút' % t['minutes'] if t['minutes'] is not None else 'chưa có phút')
                            for t in d['tests'])
        rows.append([dmy(d['date']), '–' if total is None else total, detail])
    out = [table(['Ngày', 'Tổng phút', 'Các bài test đã làm'], rows, 'lrl'),
           '**Tổng %d ngày: %d phút.**' % (m['window_days'], m['total_min'])]
    if missing:
        out.append(note('%d bài test chưa có số phút trong sets.csv nên không vào tổng.' % missing))
    return sub(title, desc, *out)


# --- tien do
def build_progress(rep):
    return section('Tiến độ so với kế hoạch', build_test_minutes(rep))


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
                n_all = t.get('n_all', t['n'])
                if n_all > t['n']:
                    flag = raw((esc(flag) + ' · ' if flag else '') + esc('%% tính trên %d câu gần nhất' % t['n']))
                rows.append([DOMAIN_LABEL[dom], t['task_code'], t['title'], n_all, pct_s(t['pct'], 0), flag])
        no_task = h.get('n_without_task', 0)
        if no_task:
            rows.append(['(chưa gắn task)', '–', 'Câu lượt đầu chỉ có domain, chưa gắn task', no_task, '–', ''])
        total = h.get('n_all', sum(r[3] for r in rows))
        rows.append([raw('**Tổng**'), '', '', raw('**%d**' % total), '', ''])
        parts.append(sub('Heatmap 26 task', '"Số câu" là mọi câu làm lần đầu của task (tổng bằng số câu lượt đầu); '
                         '"%% đúng" tính trên %d câu lượt đầu gần nhất của từng task.' % h['window'],
                         table(['Domain', 'Task', 'Tên task', 'Số câu', '% đúng', 'Ghi chú'], rows, 'lllrrl')))
    pri = rep['priorities']
    if pri:
        rows = [[x['rank'], x['task_code'], x['title'], pct_s(x['pct']), x['n'], num(x['expected_loss_pts'], 2)] for x in pri]
        parts.append(sub('Top điểm cần ôn', 'Xếp theo điểm mất kỳ vọng = trọng số task × (100 − % đúng).',
                         table(['Hạng', 'Task', 'Tên', '% đúng', 'Số câu', 'Điểm mất kỳ vọng'], rows, 'rllrrr')))
    else:
        parts.append(sub('Top điểm cần ôn', '', empty('Chưa task nào đủ %d câu lượt đầu.' % h.get('min_n', 10))))
    by = o['accuracy_by_domain']
    rows = []
    for dom in DOMAINS:
        d = by[dom]
        low = d['pct'] is not None and d['pct'] < o['domain_warn_pct']
        rows.append([DOMAIN_LABEL[dom], d['n'], d['correct'], pct_s(d['pct']),
                     chip('serious', 'dưới ngưỡng') if low else ''])
    parts.append(sub('Độ chính xác theo domain', 'Trên mọi câu làm lần đầu (tổng số câu bằng số câu trong questions.csv đã làm). Mức cảnh báo %s%%.' % num(o['domain_warn_pct'], 0),
                     table(['Domain', 'Số câu', 'Đúng', '% đúng', 'Cảnh báo'], rows, 'lrrrl')))
    return section('Điểm mạnh, điểm yếu', *parts)


# --- thong ke loi sai
GROUP_LABEL = [('comprehension', 'Hiểu đề', 'luyện đọc đề: câu hỏi hỏi gì, từng lựa chọn nói gì'),
               ('knowledge', 'Kiến thức', 'học lại kiến thức của Tag'),
               ('keyword', 'Từ khóa', 'luyện nhận diện từ khóa gây nhiễu trong câu hỏi và lựa chọn')]


def build_errors(rep):
    """Thong ke loi sai tu attempts.csv (khoa `errors` cua report): nguyen nhan trap_type R1-R5, ba nhom, bai test, domain, task."""
    e = rep['errors']
    if e.get('status') != 'ok':
        return section('Thống kê lỗi sai', empty(e.get('reason', 'Chưa có dữ liệu lỗi sai.')))
    total = e['total']
    ar = e['analyzed_rate']
    head = 'Phân loại %d trong %d lượt sai.' % (total, e['wrong_total'])
    if ar.get('status') == 'ok':
        head += ' Lượt sai lần đầu đã ghi nguyên nhân: %d/%d (%s).' % (ar['logged'], ar['wrong_first_attempts'], pct_s(ar['pct'], 0))
    parts = [note(head)]
    counts = dict((x['code'], x) for x in e['by_cause'])
    rows = []
    for code, label in TRAP_CODES.items():
        x = counts.get(code, {'n': 0, 'pct': 0.0})
        rows.append([code, label, x['n'], pct_s(x['pct'])])
    parts.append(sub('Theo nguyên nhân (trap_type)',
                     'Một lượt sai có thể mang nhiều mã nên tổng các dòng có thể lớn hơn %d (%d lượt có từ 2 mã). '
                     '%% là tỷ lệ trên %d lượt đã phân loại.' % (total, e['multi_cause']['n'], total),
                     table(['Mã', 'Nguyên nhân', 'Số lượt', '%'], rows, 'llrr')))
    rows = [[lab, ' + '.join(e['groups'][k]['codes']), e['groups'][k]['n'], pct_s(e['groups'][k]['pct']), hint]
            for k, lab, hint in GROUP_LABEL]
    parts.append(sub('Ba nhóm nguyên nhân', 'Cho biết nên luyện đọc đề hay học kiến thức.',
                     table(['Nhóm', 'Mã', 'Số lượt', '%', 'Nên làm'], rows, 'llrrl')))
    if e.get('by_set'):
        rows = [[x['set_id'] or 'ngoài bài test', x['n']] + [x['causes'][c] for c in TRAP_CODES] for x in e['by_set']]
        parts.append(sub('Theo bài test', 'Số lượt sai đã phân loại của từng bài test, chia theo mã nguyên nhân.',
                         table(['Bài test', 'Số lượt'] + list(TRAP_CODES), rows, 'lr' + 'r' * len(TRAP_CODES))))
    by = e.get('by_domain', {})
    if by:
        rows = [[DOMAIN_LABEL.get(k, 'Chưa rõ domain'), n, pct_s(100.0 * n / total)]
                for k, n in sorted(by.items(), key=lambda kv: (-kv[1], kv[0]))]
        parts.append(sub('Theo domain', '', table(['Domain', 'Số lượt', '%'], rows, 'lrr')))
    if e['top_tasks']:
        titles = dict((t['task_code'], t['title']) for t in rep['heatmap'].get('tasks', []))
        rows = [[x['task_code'], titles.get(x['task_code'], ''), x['n']] for x in e['top_tasks']]
        parts.append(sub('Task sai nhiều nhất', 'Top 5 task theo số lượt sai đã phân loại.',
                         table(['Task', 'Tên task', 'Số lượt'], rows, 'llr')))
    warn = []
    if e['incomplete_entries']:
        warn.append('%d lượt chưa có why_best' % e['incomplete_entries'])
    if e['missing_key_phrase']:
        warn.append('%d lượt R4/R5 chưa có key_phrase' % e['missing_key_phrase'])
    if warn:
        parts.append(str(chip('warning', 'Còn thiếu: ' + '; '.join(warn) + '.')))
    return section('Thống kê lỗi sai', *parts)


# --- on tap ngat quang
def loop_text(gaps, word):
    """'Chỉ 3 lượt: lượt 2 cách lượt 1 ít nhất 7 ngày, ...' từ khoảng cách trong config."""
    steps = ', '.join('%s %d cách %s %d ít nhất %d ngày' % (word, i + 2, word, i + 1, g) for i, g in enumerate(gaps))
    return 'Chỉ %d %s: %s.' % (len(gaps) + 1, word, steps)


def due_text(x):
    if x['status'] == 'mastered' and not x['next']:
        return chip('info', 'đã đủ lượt')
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
        parts.append(sub('Làm lại cả đề (Spaced Repetition)', loop_text(sb['gaps_days'], 'lượt') + ' Mỗi cột L là điểm của lượt đó.',
                         table(['Đề', 'Số câu', 'Điểm qua các lượt', 'Trạng thái'], rows, 'lrll')))
    else:
        parts.append(sub('Làm lại cả đề (Spaced Repetition)', '', empty(sb.get('reason', ''))))
    oc = rq['question_outcomes']
    if oc.get('status') == 'ok':
        names = [('stable', 'Vững (đúng mọi lượt)'), ('learned', 'Đã học (sai rồi đúng)'),
                 ('regressed', 'Quên lại (đúng rồi sai)'), ('persistent', 'Sai dai dẳng')]
        parts.append(sub('Câu hỏi qua các lượt làm lại', 'Dựa trên hai lượt gần nhất của mỗi câu.',
                         table(['Nhóm', 'Số câu'], [[lab, oc['counts'][k]] for k, lab in names], 'lr')))
    else:
        parts.append(sub('Câu hỏi qua các lượt làm lại', '', empty(oc.get('reason', ''))))
    return section('Ôn tập ngắt quãng', *parts)


# --- on kien thuc theo tag
def build_tags(rep):
    tg = rep['tag_review']
    if tg['status'] != 'ok':
        return section('Ôn kiến thức (tag)', empty('Chưa có dữ liệu: %s.' % tg['reason']))
    parts = [note(loop_text(tg['gaps_days'], 'lần')), tiles([
        ('Đã học', '%d/%d' % (tg['learned'], tg['total']), '%d tag chưa học' % tg['unlearned'], False),
        ('Đến hạn ôn hôm nay', str(tg['due']), '%d quá hạn' % tg['overdue'], tg['overdue'] > 0),
        ('Đã ôn 7 ngày qua', str(tg['reviews_7d']), 'lần tự nhớ lại', False)])]

    def state(x):
        late = x['overdue_days']
        if late > 0:
            return chip('serious' if late > 7 else 'warning', 'quá hạn %d ngày' % late)
        return chip('warning', 'đến hạn hôm nay')

    def wrong(x):
        return '%d/%d' % (x['questions_wrong'], x['questions_n']) if x['questions_n'] else '–'

    if tg['queue']:
        rows = [[i, x['keyword'], state(x), x['times'] + 1, wrong(x), x['file']] for i, x in enumerate(tg['queue'], 1)]
        more = ' Còn %d tag đến hạn chưa hiện.' % tg['queue_hidden'] if tg['queue_hidden'] else ''
        parts.append(sub('Ôn hôm nay', 'Quá hạn lâu nhất trước, hòa thì tag hay sai hơn trước; tối đa %d tag một ngày.%s '
                         'Ôn bằng python pmp.py tags quiz, hoặc ghi kết quả bằng python pmp.py tags review MÃ --grade 0|1|2.'
                         % (tg['daily_max'], more),
                         table(['#', 'Tag', 'Trạng thái', 'Ôn lần', 'Sai/câu', 'File'], rows, 'rllrrl')))
    else:
        parts.append(sub('Ôn hôm nay', '', chip('good', 'Không có tag nào đến hạn ôn hôm nay.')))
    if tg['to_learn']:
        rows = [[x['keyword'], wrong(x), x['file']] for x in tg['to_learn']]
        parts.append(sub('Chưa học: nên học trước', 'Xếp theo số câu sai lượt đầu của tag. Học xong thì chạy python pmp.py tags learn MÃ.',
                         table(['Tag', 'Sai/câu', 'File'], rows, 'lrl')))
    if tg['forgetful']:
        rows = [[x['keyword'], x['lapses'], x['times'], x['file']] for x in tg['forgetful']]
        parts.append(sub('Hay quên', 'Đã chấm "quên" từ 2 lần: nên đọc lại bài học, không chỉ ôn nhanh.',
                         table(['Tag', 'Lần quên', 'Đã học (lần)', 'File'], rows, 'lrrl')))
    return section('Ôn kiến thức (tag)', *parts)


# --- ROADMAP
PHASE_CHIP = {'done': ('good', 'đã qua'), 'current': ('warning', 'đang chạy'), 'upcoming': ('info', 'sắp tới')}


def _range(a, b):
    return dm(a) if a == b else '%s–%s' % (dm(a), dm(b))


WEEKDAY = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']


def _day(iso):
    return '%s %s' % (dm(iso), WEEKDAY[date.fromisoformat(iso).weekday()])


def todo_line(it):
    """Mot dong to-do: `- [ ] noi dung <!--todo:KHOA-->`. Noi dung di qua esc(); khoa (da la ky tu an toan, xem
    pmp_report.todo_key) nam trong chu thich HTML de pmp.py doc lai dau tich khi sinh lai dashboard."""
    if it['kind'] == 'week':
        body = 'Tuần %d (D%s–D%s, %s): %s' % (it['week'], it['day_from'], it['day_to'], _range(it['start'], it['end']),
                                              _week_text(it['text']))
    else:
        body = '%s · %s' % (_day(it['date']), it['text']) + (' · khoảng %s phút' % it['minutes'] if it.get('minutes') else '')
    late = '⚠️ trễ %d ngày · ' % it['days_late'] if it['overdue'] else ''
    return '- [%s] %s%s <!--todo:%s-->' % ('x' if it['done'] else ' ', late, esc(body), it['key'])


TICK_HOW = ('Xong việc nào thì đổi `[ ]` thành `[x]` ở dòng đó (hoặc bấm vào ô nếu trình soạn thảo cho phép), rồi chạy lại '
            '`python pmp.py dashboard`: dấu tích được lưu vào data/todo.csv. Đề đã làm lại và ghi bằng `import-lms` hay `review` '
            'tự được tích.')


def build_todo(rm):
    """To-do cua TUAN HIEN TAI (thu 7 den thu 6, theo plan.csv): muc tieu cua tuan va cac lan lam lai de den han den het tuan.
    Viec qua han o muc rieng (build_overdue); xem pmp_report.build_todo."""
    td = rm['todo']
    if not td.get('week'):
        return sub('To-do', 'Hôm nay nằm ngoài các tuần của plan.csv nên không có việc của tuần.',
                   empty('Không có việc nào trong khoảng này.'))
    w = td['week']
    head = 'Việc của tuần hiện tại: Tuần %d, từ %s đến %s (từ thứ 7 tuần trước đến thứ 6 tuần này; các việc quá hạn ở mục "Quá hạn" bên dưới). ' % (
        w['week'], _day(td['from']), _day(td['to']))
    items = [it for it in td['items'] if not it['overdue']]
    if not items:
        return sub('To-do', head + TICK_HOW, empty('Không có việc nào trong khoảng này.'))
    open_n = sum(1 for it in items if not it['done'])
    summary = 'Tuần này còn **%d** việc chưa xong; đã xong %d.' % (open_n, len(items) - open_n)
    return sub('To-do', head + TICK_HOW, summary, '\n'.join(todo_line(it) for it in items))


def build_overdue(rm):
    """Muc 'Qua han': muc tieu cac tuan truoc chua tich, lich lam lai de qua han, tag qua han on (moi muc kem so ngay tre)."""
    td = rm['todo']
    late = sorted((it for it in td['items'] if it['overdue']), key=lambda it: (-it['days_late'], it['key']))
    weeks = [it for it in late if it['kind'] == 'week']
    sets = [it for it in late if it['kind'] == 'review']
    tags = sorted(td.get('tags_overdue') or [], key=lambda x: (-x['overdue_days'], x['keyword']))
    if not (weeks or sets or tags):
        return sub('Quá hạn', '', chip('good', 'Không có mục nào quá hạn.'))
    blocks = ['Quá hạn **%d** mục tiêu tuần, **%d** lần làm lại đề, **%d** tag.' % (len(weeks), len(sets), len(tags))]
    if weeks:
        blocks.append('**Mục tiêu các tuần trước chưa đạt**\n\n' + '\n'.join(todo_line(it) for it in weeks))
    if sets:
        blocks.append('**Lịch làm lại đề quá hạn**\n\n' + '\n'.join(todo_line(it) for it in sets))
    if tags:
        lines = ['- ⚠️ trễ %d ngày · %s' % (x['overdue_days'], esc('%s (lần %d, hạn %s)' % (x['keyword'], x['times'] + 1, dm(x['due']))))
                 for x in tags]
        blocks.append('**Ôn tag quá hạn**\n\n' + '\n'.join(lines))
        blocks.append(note('Tag quá hạn không có ô tích: ôn bằng python pmp.py tags quiz (kết quả ghi vào tag_reviews.csv).'))
    return sub('Quá hạn', 'Mục tiêu tuần chưa tích, lịch làm lại đề và tag quá hạn ôn, mỗi mục kèm số ngày trễ, trễ nhiều nhất trước.', *blocks)


def build_notes(rep):
    """Cac luu y tu so lieu (khong thuoc plan.csv hay review_schedule.csv nen khong co checkbox)."""
    rm = rep['roadmap']
    lines = []
    if rm['focus_now']:
        lines.append('- Ưu tiên theo heatmap: ' + ', '.join(
            '%s (%s)' % (esc(x['task_code']), pct_s(x['pct'], 0)) for x in rm['focus_now']))
    for r in rep['triggered_rules']:
        lines.append('- ⚠️ Quy tắc %s: %s' % (esc(r['code']), esc(r['detail'])))
    return sub('Lưu ý từ số liệu', '', '\n'.join(lines)) if lines else ''


def build_suggestion(rep):
    """Section 'Goi y hom nay': noi dung out/suggestion.md do tac vu dinh ky Daily PMP viet (chi dung khi dung ngay hom nay)."""
    sg = (rep['roadmap'] or {}).get('suggestion')
    if sg and sg['fresh']:
        body = []
        for sec in sg['sections']:
            if sec['title']:
                body.append('**%s**' % esc(sec['title']))
            body.append('\n'.join('- %s' % esc(i) for i in sec['items']))
        return section('Gợi ý hôm nay', note('Do tác vụ định kỳ Daily PMP viết từ số liệu dashboard (out/suggestion.md); '
                                            'chỉ là đề xuất, chưa đổi kế hoạch.'), *body)
    why = 'Chưa có gợi ý cho hôm nay.' if not sg else 'Gợi ý gần nhất là của %s, đã cũ.' % dmy(sg['date'])
    return section('Gợi ý hôm nay', empty(why + ' Tác vụ định kỳ Daily PMP sẽ viết lúc chạy buổi sáng; hoặc nhắn Claude "check PMP".'))


def _week_text(text):
    """Bo tien to 'Tuan N (Dx-Dy): ' cua milestone (cot Tuan va Ngay da noi roi)."""
    return re.sub(r'^Tuần \d+ \([^)]*\):\s*', '', text) if text else '–'


def build_timeline(rm):
    """Timeline toan bo plan.csv: bang theo tuan (moi tuan mot milestone) va bang tung ngay; xem pmp_report.build_timeline."""
    tl = rm.get('timeline')
    if not tl:
        return ''
    wrows = []
    for w in tl['weeks']:
        marks = ', '.join('%s %s' % (dm(m['date']), m['mark']) for m in w['marks']) or '–'
        wrows.append(['Tuần %d' % w['week'], '%s (D%s–D%s)' % (_range(w['start'], w['end']), w['day_from'], w['day_to']),
                      ' · '.join(w['phases']), _week_text(w['milestone']), marks, chip(*PHASE_CHIP[w['status']])])
    after = tl['after_plan']
    tail = note('Sau lịch ôn: %s nghỉ hẳn, %s thi.' % (_day(after['rest_day']), _day(after['exam_date'])))
    return sub('Timeline toàn bộ kế hoạch',
               'Toàn bộ %d ngày của plan.csv, chia thành %d tuần: mỗi tuần một milestone (đặt ở ngày đầu tuần), kèm mock, cổng G1/G2, ngày dự phòng và hạn khóa lịch.' % (len(tl['days']), len(tl['weeks'])),
               table(['Tuần', 'Ngày', 'Giai đoạn', 'Milestone', 'Mốc trong tuần', 'Trạng thái'], wrows, 'llllll'),
               tail)


def build_goals(rm):
    """Tieu chi hoan thanh tung giai doan (config.json `phase_goals`): giai doan THEO TIEU CHI khac giai doan THEO LICH
    (plan.csv) o cho no chi doi khi tieu chi dat, khong phu thuoc ngay. Xem pmp_report.build_phase_goals."""
    gp = rm.get('goal_phase')
    if not gp or not any(ph.get('goals') for ph in rm['phases']):
        return ''
    rows = []
    for ph in rm['phases']:
        g = ph.get('goals')
        if not g:
            continue
        if not g['goals']:
            rows.append([ph['phase'], 'Không đặt tiêu chí số (giai đoạn cuối: Mock cuối, ôn lỗi và tag, tinh chỉnh)', '–', chip('info', 'theo lịch')])
            continue
        for x in g['goals']:
            miss = x.get('missing') or []
            tail = ' · thiếu: %s%s' % (', '.join(miss[:5]), ' …' if len(miss) > 5 else '') if miss and not x['met'] else ''
            rows.append([ph['phase'], x['text'] + tail, '%s / %s' % (x['have'] if x['have'] is not None else '–', x['need']),
                         chip('good', 'đạt') if x['met'] else chip('warning', 'chưa đạt')])
    sched = next((ph for ph in rm['phases'] if ph['status'] == 'current'), None)
    line = 'Theo tiêu chí, anh đang ở **%s** (đạt %d/%d tiêu chí).' % (esc(gp['phase']), gp['met'], gp['total'])
    if sched and sched['phase'] != gp['phase']:
        line += ' Theo lịch hôm nay thuộc **%s**.' % esc(sched['phase'])
    return sub('Tiêu chí hoàn thành từng giai đoạn',
               'Giai đoạn theo tiêu chí chỉ đổi khi đạt đủ tiêu chí, không phụ thuộc ngày; ngưỡng đặt trong config.json (phase_goals). '
               'Số câu hỏi tính theo lượt làm đầu; "ôn tag" là dòng trong tag_reviews.csv.',
               line, table(['Giai đoạn', 'Tiêu chí', 'Hiện có / Cần', 'Trạng thái'], rows, 'llrl'))


def build_roadmap(rep):
    rm = rep['roadmap']
    if rm.get('status') != 'ok':
        return section('ROADMAP', empty(rm.get('reason', 'Chưa có kế hoạch.')))
    parts = [build_todo(rm), build_overdue(rm), build_notes(rep)]

    # --- cac giai doan
    rows = []
    for ph in rm['phases']:
        q = ph['questions']
        if ph['status'] == 'upcoming':
            qtxt = '– / %s' % q['expected']
        elif ph['status'] == 'current':
            qtxt = '%d / %s (nên đạt đến hôm qua: %s)' % (q['done'], q['expected'], q['expected_to_date'])
        else:
            qtxt = '%d / %s' % (q['done'], q['expected'])
        rows.append([ph['phase'], '%s (D%s–D%s)' % (_range(ph['start'], ph['end']), ph['day_from'], ph['day_to']),
                     ph['study_days'], qtxt, chip(*PHASE_CHIP[ph['status']])])
    extra = ''
    if rm['questions']['before_study_start']:
        extra = note('%d câu làm trước ngày bắt đầu ôn (%s) nên không nằm trong cột "Câu lượt đầu" của giai đoạn nào; '
                     'chúng vẫn tính vào ô %d/%d ở đầu trang.' % (
                         rm['questions']['before_study_start'], dmy(rm['phases'][0]['start']),
                         rm['questions']['done'] or 0, rm['questions']['goal']))
    parts.append(sub('Các giai đoạn', 'Cột "Câu lượt đầu" là số câu làm lần đầu trong giai đoạn so với mức kỳ vọng theo tỷ lệ số ngày ôn (không tính ngày dự phòng).',
                     table(['Giai đoạn', 'Ngày', 'Ngày ôn', 'Câu lượt đầu (làm / kỳ vọng)', 'Trạng thái'],
                           rows, 'llrll'), extra))

    parts.append(build_goals(rm))

    # --- cot moc
    ms = [m for m in rm['milestones'] if m['kind'] != 'buffer']
    buf = [m for m in rm['milestones'] if m['kind'] == 'buffer']
    mrows = [[dmy(m['date']), '%d ngày' % m['days_to'], m['label']] for m in ms]
    if buf:
        mrows.append([dmy(buf[0]['date']), '%d ngày' % buf[0]['days_to'],
                      'Ngày dự phòng còn %d: %s' % (len(buf), ', '.join(dm(b['date']) for b in buf))])
        mrows.sort(key=lambda r: (r[0][6:] + r[0][3:5] + r[0][:2]))
    parts.append(sub('Mốc sắp tới', 'Mock, cổng Go/No-go, hạn khóa lịch, ngày dự phòng và ngày thi.',
                     table(['Ngày', 'Còn', 'Mốc'], mrows, 'lrl')))
    parts.append(build_timeline(rm))
    return section('ROADMAP', *parts)


def build_footer(rep):
    tables = rep['data_status']['tables']
    blocks = ['---',
              note('Tạo lúc %s từ dữ liệu trong data/; chỉ lượt làm đầu (first_attempt = 1) vào RI và heatmap. '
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
        build_suggestion(rep),
        build_roadmap(rep),
        build_progress(rep),
        build_weakness(rep),
        build_errors(rep),
        build_review(rep),
        build_tags(rep),
        build_footer(rep)]) + '\n'
