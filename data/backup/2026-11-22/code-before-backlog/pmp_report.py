"""pmp_report.py - tinh so lieu cho `pmp.py report` (module 1-5).

Ham thuan tuy: nhan du lieu da doc san, tra ve dict (se ghi thanh out/report.json)
va chuoi tom tat. Khong doc, khong ghi file, khong import pmp.py.

Nguyen tac (CLAUDE.md muc 8): khi du lieu chua du thi tra
{"status": "insufficient_data", "reason": ...} va gia tri null; khong bia so.
Moi nguong lay tu config.json.
"""
import math
import re
from datetime import date, timedelta

DOMAINS = ['people', 'process', 'be']
DOMAIN_LABEL = {'people': 'People', 'process': 'Process', 'be': 'Business Environment'}
ROOT_CAUSES = {
    1: 'hổng kiến thức', 2: 'đọc sai/bỏ sót từ khóa', 3: 'sai mindset PMI',
    4: 'bẫy đáp án gần đúng', 5: 'áp lực thời gian/mệt', 6: 'công thức/tính toán',
}
TRAP_TYPES = {1: 'bẫy từ khóa', 2: 'chi tiết gây nhiễu', 3: 'nhảy cóc', 4: 'sai cấp', 5: 'nhìn lại quá khứ'}
MINDSET_CAUSES = (2, 3, 4)
PENDING_MODULES = []  # khoa chua tinh; tat ca module 1-8 va quy tac da co tu buoc 4

TASK_RANGE = re.compile(r'\b(PE|PR|BE)(\d+)\s*[-–]\s*(?:(PE|PR|BE))?(\d+)\b')
TASK_CODE = re.compile(r'\b(PE|PR|BE)(\d+)\b')


# ------------------------------------------------------------------ tien ich
def to_date(s):
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def to_float(s):
    if s is None or str(s).strip() == '':
        return None
    try:
        return float(s)
    except ValueError:
        return None


def to_int(s):
    f = to_float(s)
    return None if f is None else int(f)


def pct(correct, n):
    return round(100.0 * correct / n, 1) if n else None


def r1(x):
    return None if x is None else round(x, 1)


def insufficient(reason, **extra):
    d = {'status': 'insufficient_data', 'reason': reason}
    d.update(extra)
    return d


def iso(d):
    return None if d is None else d.isoformat()


def expand_task_codes(text, valid):
    """Lay ma task tu van ban, mo rong khoang kieu PR1-PR5 hoac PE4-PE6."""
    found = []
    for m in TASK_RANGE.finditer(text):
        p1, a, p2, b = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
        if p2 in (None, p1) and a <= b:
            for k in range(a, b + 1):
                found.append('%s%d' % (p1, k))
    for m in TASK_CODE.finditer(text):
        found.append(m.group(0))
    out = []
    for c in found:
        if c in valid and c not in out:
            out.append(c)
    return out


def band_of(value, rules):
    if value is None:
        return None
    if value >= rules['ri_green_min']:
        return 'green'
    if value >= rules['ri_yellow_min']:
        return 'yellow'
    return 'red'


def source_threshold(cfg, source):
    table = cfg['readiness_by_source']
    return table.get(source) or table['other']


# ---------------------------------------------------------------- chuan hoa
class Data(object):
    """Gom du lieu tho da chuan hoa de cac module dung chung."""

    def __init__(self, inp):
        self.cfg = inp['cfg']
        self.today = inp['today']
        self.tasks = inp['tasks']
        self.task_domain = dict((t['task_code'], t['domain']) for t in self.tasks)
        self.task_title = dict((t['task_code'], t['title']) for t in self.tasks)
        self.plan = []
        for r in inp['plan']:
            d = to_date(r['date'])
            if d is None:
                continue
            self.plan.append({
                'date': d, 'day_no': to_int(r['day_no']), 'phase': r['phase'],
                'planned_min': to_int(r['planned_min']) or 0, 'focus': r['focus'],
                'is_buffer': r['is_buffer'] == '1', 'checkpoint': r['checkpoint']})
        self.plan.sort(key=lambda r: r['date'])
        self.plan_by_date = dict((r['date'], r) for r in self.plan)

        self.invalid = {'attempts': 0, 'study_log': 0, 'errors': 0, 'mocks': 0}
        self.study = []
        for r in inp['study_log']:
            d, m, f = to_date(r['date']), to_int(r['minutes']), to_int(r['focus_1to5'])
            if d is None or m is None or f is None:
                self.invalid['study_log'] += 1
                continue
            codes = [c for c in (r['task_codes'] or '').split(';') if c]
            self.study.append({'date': d, 'minutes': m, 'focus': f, 'effective': m * f / 5.0,
                               'activity': r['activity'], 'tasks': codes})

        # Domain va task cua tung cau nam o questions.csv (attempts chi tham chieu qua question_ref).
        qinfo = dict((r['question_ref'], r) for r in inp.get('questions', []))
        self.attempts = []
        for i, r in enumerate(inp['attempts']):
            d, c = to_date(r['date']), to_int(r['correct'])
            if d is None or c not in (0, 1):
                self.invalid['attempts'] += 1
                continue
            q = qinfo.get(r['question_ref'], {})
            task = q.get('task_code', '')
            self.attempts.append({
                'i': i, 'date': d, 'correct': c, 'first': r['first_attempt'] == '1',
                'task': task,
                'domain': self.task_domain.get(task) or (q.get('domain') if q.get('domain') in DOMAINS else None),
                'approach': q.get('approach', ''), 'item_type': r['item_type'], 'ref': r['question_ref'],
                'changed': r['changed_answer'], 'conf': to_int(r['confidence']),
                'round': to_int(r['round']), 'recall': r['recall_pre'], 'answer': r.get('answer') or ''})
        self.attempts.sort(key=lambda a: (a['date'], a['i']))
        self.first = [a for a in self.attempts if a['first']]
        self.unknown_task_rows = sum(1 for a in self.first if a['domain'] is None)
        # Cau chi co domain (nguon khong cho nhan task): vao RI, R1, calibration nhung khong vao heatmap theo task
        self.domain_only_rows = sum(1 for a in self.first if a['domain'] is not None and a['task'] not in self.task_domain)

        self.errors = []
        for r in inp['errors']:
            d, c = to_date(r['date']), to_int(r['root_cause'])
            if d is None or c not in ROOT_CAUSES:
                self.invalid['errors'] += 1
                continue
            self.errors.append({
                'date': d, 'ref': r['attempt_ref'], 'task': r['task_code'], 'cause': c,
                'trap': to_int(r['trap_type']), 'repeat': r['repeat'] == '1',
                'd2': r['retest_d2'], 'd7': r['retest_d7'],
                'complete': bool(r['why_best'].strip() and r['action'].strip())})

        self.mocks = []
        for r in inp['mocks']:
            d = to_date(r['date'])
            if d is None or to_float(r['total_pct']) is None:
                self.invalid['mocks'] += 1
                continue
            self.mocks.append({
                'id': r['mock_id'], 'date': d, 'source': r['source'],
                'total': to_float(r['total_pct']),
                'people': to_float(r['people_pct']), 'process': to_float(r['process_pct']),
                'be': to_float(r['be_pct']), 'predictive': to_float(r['predictive_pct']),
                'agile': to_float(r['agile_pct']), 'hybrid': to_float(r['hybrid_pct']),
                'minutes': to_float(r['minutes']),
                's1': to_float(r['sec_per_q_s1']), 's2': to_float(r['sec_per_q_s2']),
                's3': to_float(r['sec_per_q_s3']),
                'flagged': to_int(r['flagged']), 'energy': to_int(r['energy_pre'])})
        self.mocks.sort(key=lambda m: (m['date'], m['id']))

        # ---- bang cho module 6-8 (tat ca tuy chon: thieu bang thi la danh sach rong)
        self.sets = list(inp.get('sets', []))
        self.sessions = []
        for r in inp.get('review_sessions', []):
            d, rd, n, c = to_date(r['date']), to_int(r['round']), to_int(r['n_questions']), to_int(r['n_correct'])
            if None in (d, rd, n, c):
                self.invalid['review_sessions'] = self.invalid.get('review_sessions', 0) + 1
                continue
            self.sessions.append({'id': r['session_id'], 'set': r['set_id'], 'round': rd, 'date': d,
                                  'scope': r['scope'] or 'full', 'n': n, 'correct': c})
        self.sessions.sort(key=lambda s: (s['set'], s['round'], s['date'], s['id']))
        self.schedule = []
        for r in inp.get('review_schedule', []):
            self.schedule.append({'set': r['set_id'], 'round': to_int(r['round']), 'due': to_date(r['due_date']),
                                  'interval': to_int(r['interval_days']), 'status': r['status'],
                                  'session': r['session_id'], 'note': r['note']})
        self.cards = []
        for r in inp.get('cards', []):
            box = to_int(r['box'])
            if box is None:
                self.invalid['cards'] = self.invalid.get('cards', 0) + 1
                continue
            self.cards.append({'id': r['card_id'], 'task': r['task_code'], 'ref': r['source_ref'],
                               'origin': r['origin'], 'created': to_date(r['created']), 'box': box,
                               'last': to_date(r['last_review']), 'due': to_date(r['next_due'])})
        self.card_reviews = []
        for r in inp.get('card_reviews', []):
            d, res = to_date(r['date']), to_int(r['result'])
            if d is None or res not in (0, 1):
                self.invalid['card_reviews'] = self.invalid.get('card_reviews', 0) + 1
                continue
            self.card_reviews.append({'id': r['card_id'], 'date': d, 'result': res})
        self.wellbeing = []
        for r in inp.get('wellbeing', []):
            d, sl, fa = to_date(r['date']), to_float(r['sleep_h']), to_int(r['fatigue_1to5'])
            if d is None or sl is None or fa is None:
                self.invalid['wellbeing'] = self.invalid.get('wellbeing', 0) + 1
                continue
            self.wellbeing.append({'date': d, 'sleep': sl, 'fatigue': fa, 'work': r['work_load']})
        self.wellbeing.sort(key=lambda w: w['date'])
        self.adjustments = []
        for r in inp.get('adjustments', []):
            d = to_date(r['date'])
            if d is not None:
                self.adjustments.append({'date': d, 'rule': r['rule_code'], 'approved': r['approved'] == '1'})

    def study_between(self, lo, hi):
        return [s for s in self.study if (lo is None or s['date'] >= lo) and (hi is None or s['date'] <= hi)]


# -------------------------------------------------------------- module 1
def domain_stats(rows):
    out = {}
    for dom in DOMAINS:
        sub = [a for a in rows if a['domain'] == dom]
        c = sum(a['correct'] for a in sub)
        out[dom] = {'n': len(sub), 'correct': c, 'pct': pct(c, len(sub))}
    return out


def compute_ri(data, asof):
    cfg = data.cfg
    rules = cfg['rules']
    min_n = cfg['min_n_per_task']
    weights = cfg['domain_weights']
    # ~ri_window cau lang nghe gan nhat, chia theo ty trong domain (People 50, Process 62, BE 39 voi 150):
    # tranh lech khi vua lam lien tiep nhieu cau cua mot domain (cua so chung se khong con cau domain khac).
    window_by_domain = dict((d, max(cfg['min_n_per_task'], int(math.ceil(cfg['ri_window'] * weights[d])))) for d in DOMAINS)
    rows = []
    for dom in DOMAINS:
        rows += [a for a in data.first if a['date'] <= asof and a['domain'] == dom][-window_by_domain[dom]:]
    by_domain = domain_stats(rows)
    base = {'as_of': iso(asof), 'window': cfg['ri_window'], 'window_by_domain': window_by_domain,
            'n': len(rows), 'by_domain': by_domain}
    if rows and all(by_domain[d]['n'] >= min_n for d in DOMAINS):
        value = round(sum(weights[d] * by_domain[d]['pct'] for d in DOMAINS), 1)
        base.update({'status': 'ok', 'value': value, 'band': band_of(value, rules), 'basis': 'attempts'})
        return base
    mocks = [m for m in data.mocks if m['date'] <= asof and all(m[d] is not None for d in DOMAINS)]
    if mocks:
        m = mocks[-1]
        value = round(sum(weights[d] * m[d] for d in DOMAINS), 1)
        base.update({'status': 'ok', 'value': value, 'band': band_of(value, rules), 'basis': 'latest_mock',
                     'mock_id': m['id'],
                     'note': 'Chưa đủ câu lẻ (mỗi domain cần >= %d câu lượt đầu); RI tạm tính từ bài mock gần nhất.'
                             % min_n})
        return base
    if not rows:
        reason = 'chưa có câu làm lượt đầu trong attempts.csv và chưa có bài mock nào'
    else:
        short = ['%s %d/%d' % (DOMAIN_LABEL[d], by_domain[d]['n'], min_n) for d in DOMAINS
                 if by_domain[d]['n'] < min_n]
        reason = 'domain chưa đủ %d câu lượt đầu (%s) và chưa có bài mock đủ 3 domain' % (min_n, '; '.join(short))
    base.update(insufficient(reason, value=None, band=None, basis=None))
    return base


def mock_vs_threshold(cfg, m):
    thr = source_threshold(cfg, m['source'])
    below = [d for d in DOMAINS if m[d] is not None and m[d] < thr['domain_floor']]
    return {
        'source_rule': m['source'] if m['source'] in cfg['readiness_by_source'] else 'other',
        'total_threshold': thr['total'], 'domain_floor': thr['domain_floor'],
        'meets_total': m['total'] >= thr['total'], 'domains_below_floor': below,
        'meets_floor': not below}


def build_overview(data):
    cfg, today = data.cfg, data.today
    exam = to_date(cfg['exam_date'])
    plan_today = data.plan_by_date.get(today)
    ri = compute_ri(data, today)
    ri_prev = compute_ri(data, today - timedelta(days=7))
    delta = None
    if ri.get('value') is not None and ri_prev.get('value') is not None:
        delta = round(ri['value'] - ri_prev['value'], 1)
    warn_below = cfg['rules']['domain_warn_pct']
    flags = [d for d in DOMAINS if ri['by_domain'][d]['pct'] is not None and ri['by_domain'][d]['pct'] < warn_below]

    latest = None
    if data.mocks:
        m = data.mocks[-1]
        latest = {'mock_id': m['id'], 'date': iso(m['date']), 'source': m['source'], 'total_pct': m['total'],
                  'people_pct': m['people'], 'process_pct': m['process'], 'be_pct': m['be']}
        latest.update(mock_vs_threshold(cfg, m))

    g1 = cfg['checkpoints']['G1']
    g1s, g1e = to_date(g1['start']), to_date(g1['end'])
    g2d = to_date(cfg['checkpoints']['G2']['date'])
    gates = {
        'G1': {'start': g1['start'], 'end': g1['end'],
               'status': 'upcoming' if today < g1s else ('open' if today <= g1e else 'closed'),
               'days_to_start': (g1s - today).days, 'days_to_deadline': (g1e - today).days,
               'free_reschedule_until': cfg['reschedule_free_until']},
        'G2': {'date': cfg['checkpoints']['G2']['date'],
               'status': 'upcoming' if today < g2d else ('today' if today == g2d else 'past'),
               'days_to': (g2d - today).days, 'reschedule_fee_usd': cfg['reschedule_fee_usd']},
        'lock_deadline': cfg['lock_deadline'],
        'days_to_lock_deadline': (to_date(cfg['lock_deadline']) - today).days,
    }
    return {
        'today': iso(today), 'exam_date': cfg['exam_date'], 'days_left': (exam - today).days,
        'study_days_left': sum(1 for r in data.plan if r['date'] >= today),
        'day_no': plan_today['day_no'] if plan_today else None,
        'phase': plan_today['phase'] if plan_today else None,
        'ri': ri, 'ri_previous_week': {'as_of': ri_prev['as_of'], 'value': ri_prev.get('value'),
                                       'basis': ri_prev.get('basis')},
        'ri_delta_7d': delta, 'light': ri.get('band'),
        # Do chinh xac theo domain tren MOI cau luot dau (khong chi cua so RI): tong so cau = so cau da lam lan dau
        'accuracy_by_domain': domain_stats([a for a in data.first if a['date'] <= today]),
        'ri_bands': {'green_min': cfg['rules']['ri_green_min'], 'yellow_min': cfg['rules']['ri_yellow_min']},
        'domain_below_warn': flags, 'domain_warn_pct': warn_below,
        'latest_mock': latest, 'gates': gates,
    }


# -------------------------------------------------------------- module 2
def build_progress(data):
    cfg, today = data.cfg, data.today
    start = to_date(cfg['study_start'])
    yesterday = today - timedelta(days=1)
    planned_total = sum(r['planned_min'] for r in data.plan)

    def planned_cum(upto):
        return sum(r['planned_min'] for r in data.plan if r['date'] <= upto)

    eff_by_day = {}
    for s in data.study:
        if s['date'] >= start:
            eff_by_day[s['date']] = eff_by_day.get(s['date'], 0.0) + s['effective']
    raw_by_day = {}
    for s in data.study:
        raw_by_day[s['date']] = raw_by_day.get(s['date'], 0) + s['minutes']

    def eff_cum(upto):
        return sum(v for d, v in eff_by_day.items() if d <= upto)

    def spi_at(upto):
        p = planned_cum(upto)
        return round(eff_cum(upto) / p, 2) if p > 0 else None

    planned_c, eff_c = planned_cum(yesterday), eff_cum(yesterday)
    spi = spi_at(yesterday)
    behind = None
    if spi is not None:
        behind = round(max(0.0, (1 - spi) * 100), 1)
    series = []
    for k in range(6, -1, -1):
        d = yesterday - timedelta(days=k)
        if d >= start:
            series.append({'date': iso(d), 'spi': spi_at(d),
                           'planned_min': data.plan_by_date[d]['planned_min'] if d in data.plan_by_date else None,
                           'effective_min': round(eff_by_day.get(d, 0.0), 1)})

    today_plan = data.plan_by_date.get(today)
    today_block = {
        'date': iso(today), 'planned_min': today_plan['planned_min'] if today_plan else None,
        'focus': today_plan['focus'] if today_plan else None,
        'checkpoint': (today_plan['checkpoint'] or None) if today_plan else None,
        'is_buffer': today_plan['is_buffer'] if today_plan else None,
        'logged_min': raw_by_day.get(today, 0), 'effective_min': round(eff_by_day.get(today, 0.0), 1)}

    # Ngay lam mock khong bi tinh la "bo lo" du chua log; nhung gio mock chi vao SPI khi co
    # `log --activity mock` (mocks.csv khong co "do tap trung" de quy ra gio hieu qua).
    mock_days = set(m['date'] for m in data.mocks)
    mock_logged = set(s['date'] for s in data.study if s['activity'] == 'mock')
    mock_days_without_log = sorted(iso(d) for d in mock_days if d not in mock_logged and d <= today)
    missed = []
    for k in range(6, -1, -1):
        d = today - timedelta(days=k)
        r = data.plan_by_date.get(d)
        if (r and r['planned_min'] > 0 and d < today and raw_by_day.get(d, 0) == 0
                and d not in mock_days):
            missed.append(iso(d))

    # --- 26 task
    valid = set(data.task_domain)
    planned_first = {}
    for r in data.plan:
        for c in expand_task_codes(r['focus'], valid):
            planned_first.setdefault(c, r['date'])
    cover_first = {}
    for s in sorted(data.study, key=lambda s: s['date']):
        for c in s['tasks']:
            if c in valid:
                cover_first.setdefault(c, s['date'])
    codes = [t['task_code'] for t in data.tasks]
    total = len(codes)
    end_series = min(today, to_date(cfg['study_end']))
    burndown = []
    d = start
    while d <= end_series:
        burndown.append({'date': iso(d),
                         'planned_remaining': total - sum(1 for c in codes if planned_first.get(c) and planned_first[c] <= d),
                         'actual_remaining': total - sum(1 for c in codes if cover_first.get(c) and cover_first[c] <= d)})
        d += timedelta(days=1)
    covered_now = [c for c in codes if cover_first.get(c) and cover_first[c] <= today]
    planned_by_yesterday = [c for c in codes if planned_first.get(c) and planned_first[c] <= yesterday]
    behind_tasks = [c for c in planned_by_yesterday if c not in covered_now]
    tasks_block = {
        'total': total, 'covered': len(covered_now), 'remaining': total - len(covered_now),
        'planned_covered_by_yesterday': len(planned_by_yesterday), 'behind_tasks': behind_tasks,
        'not_in_plan': [c for c in codes if c not in planned_first],
        'covered_codes': covered_now, 'burndown': burndown,
        'definition': 'task được tính là đã chạm khi có trong task_codes của ít nhất một phiên study_log',
    }

    # --- cau hoi
    tgt = cfg['question_target']
    done = len(data.first)
    expected = round(tgt['min'] * planned_c / planned_total, 1) if planned_total else None
    q_series = []
    if data.first:
        d = start
        while d <= end_series:
            q_series.append({'date': iso(d), 'done': sum(1 for a in data.first if a['date'] <= d),
                             'expected': round(tgt['min'] * planned_cum(d) / planned_total, 1) if planned_total else None})
            d += timedelta(days=1)
    if not data.attempts:
        q_block = insufficient('chưa có attempts.csv (nhập qua lệnh import ở bước sau)',
                               done=None, target=tgt, expected_by_yesterday=expected)
    else:
        q_block = {'status': 'ok', 'done': done, 'all_rounds': len(data.attempts), 'target': tgt,
                   'expected_by_yesterday': expected,
                   'pace_ratio': round(done / expected, 2) if expected else None, 'burnup': q_series}

    # --- buffer
    total_buf = cfg['buffer_days']
    in_plan = [r for r in data.plan if r['is_buffer']]
    converted = max(0, total_buf - len(in_plan))
    used_dates = [r['date'] for r in in_plan if r['date'] <= today and raw_by_day.get(r['date'], 0) > 0]
    consumed = converted + len(used_dates)
    remaining_pool = total_buf - consumed
    check_day = cfg['rules']['buffer_check_day_no']
    day_no = today_plan['day_no'] if today_plan else None
    buffer_block = {
        'total': total_buf, 'converted_to_study_days': converted, 'used_by_study': len(used_dates),
        'consumed': consumed, 'remaining': remaining_pool,
        'upcoming_dates': [iso(r['date']) for r in in_plan if r['date'] >= today],
        'warn_low_before_check_day': bool(day_no is not None and day_no < check_day
                                          and remaining_pool <= cfg['rules']['buffer_low']),
        'rule': 'còn <= %d buffer trước D%d' % (cfg['rules']['buffer_low'], check_day)}

    spi_warn = cfg['spi_warn']
    next_cp = [{'date': iso(r['date']), 'checkpoint': r['checkpoint'], 'day_no': r['day_no']}
               for r in data.plan if r['checkpoint'] and r['date'] >= today][:4]
    return {
        'as_of': iso(yesterday),
        'spi': {'value': spi, 'planned_min_cum': planned_c, 'effective_min_cum': round(eff_c, 1),
                'behind_pct': behind, 'below_warn': spi is not None and spi < spi_warn, 'warn_below': spi_warn,
                'behind_over_threshold': behind is not None and behind > cfg['rules']['progress_delay_pct'],
                'series_last7': series,
                'note': 'tính đến hết hôm qua; giờ hiệu quả = phút x tập trung / 5, chỉ từ ngày bắt đầu ôn'},
        'today': today_block, 'missed_days_last7': missed,
        'mock_days_without_log': mock_days_without_log,
        'tasks': tasks_block, 'questions': q_block, 'buffer': buffer_block,
        'next_checkpoints': next_cp,
    }


# -------------------------------------------------------------- module 3
def group_stats(rows, window, min_n):
    sub = rows[-window:]
    c = sum(a['correct'] for a in sub)
    n = len(sub)
    return {'n': n, 'correct': c, 'pct': pct(c, n), 'enough_data': n >= min_n}


def build_heatmap(data):
    cfg = data.cfg
    window, min_n = cfg['heatmap_window'], cfg['min_n_per_task']
    red = cfg['rules']['task_red_pct']
    if not data.first:
        return (insufficient('chưa có attempts.csv; heatmap cần câu làm lượt đầu theo task',
                             tasks=[], by_approach=[], by_item_type=[]),
                [])
    per_domain_count = {}
    for t in data.tasks:
        per_domain_count[t['domain']] = per_domain_count.get(t['domain'], 0) + 1
    err_count = {}
    for e in data.errors:
        err_count[e['task']] = err_count.get(e['task'], 0) + 1

    tasks_out, measured = [], []
    for t in data.tasks:
        code = t['task_code']
        rows = [a for a in data.first if a['task'] == code]
        st = group_stats(rows, window, min_n)
        weight = round(100.0 * cfg['domain_weights'][t['domain']] / per_domain_count[t['domain']], 2)
        if not st['enough_data']:
            status = 'insufficient_data'
        else:
            status = 'red' if st['pct'] < red else 'ok'
        item = {'task_code': code, 'domain': t['domain'], 'title': t['title'], 'n': st['n'],
                'correct': st['correct'], 'pct': st['pct'] if st['enough_data'] else None,
                'pct_raw': st['pct'], 'status': status, 'weight_pct': weight,
                'errors_logged': err_count.get(code, 0)}
        tasks_out.append(item)
        if st['enough_data']:
            loss = round(weight * (100 - st['pct']) / 100.0, 2)
            measured.append(dict(item, expected_loss_pts=loss))
    measured.sort(key=lambda x: (-x['expected_loss_pts'], x['task_code']))
    priorities = []
    for rank, x in enumerate(measured[:5], 1):
        priorities.append({'rank': rank, 'task_code': x['task_code'], 'domain': x['domain'],
                           'title': x['title'], 'pct': x['pct'], 'n': x['n'], 'weight_pct': x['weight_pct'],
                           'expected_loss_pts': x['expected_loss_pts'], 'status': x['status'],
                           'errors_logged': x['errors_logged']})

    def group(key, values):
        out = []
        for v in values:
            rows = [a for a in data.first if a[key] == v]
            st = group_stats(rows, window, min_n)
            out.append({'value': v, 'n': st['n'], 'pct': st['pct'] if st['enough_data'] else None,
                        'status': 'ok' if st['enough_data'] else 'insufficient_data'})
        return out

    approaches = [v for v in ('predictive', 'agile', 'hybrid')]
    other_approach = sorted(set(a['approach'] for a in data.first) - set(approaches) - set(['']))
    item_types = sorted(set(a['item_type'] for a in data.first if a['item_type']))
    heat = {
        'status': 'ok', 'window': window, 'min_n': min_n, 'red_below': red,
        'tasks': tasks_out, 'measured_tasks': len(measured),
        'unmeasured_tasks': [t['task_code'] for t in tasks_out if t['status'] == 'insufficient_data'],
        'by_approach': group('approach', approaches + other_approach),
        'by_item_type': group('item_type', item_types),
        'priority_formula': 'expected_loss_pts = weight_pct x (100 - pct) / 100; '
                            'weight_pct = trọng số domain / số task trong domain',
    }
    return heat, priorities


# -------------------------------------------------------------- module 4
def build_mocks(data):
    cfg = data.cfg
    sec_limit = round(cfg['exam_minutes'] * 60.0 / cfg['exam_questions'], 1)
    planned_dates = [r['date'] for r in data.plan if r['checkpoint'] == 'mock']
    done_dates = set(m['date'] for m in data.mocks)
    missing = [iso(d) for d in planned_dates if d <= data.today and d not in done_dates]
    out, prev = [], None
    for m in data.mocks:
        v = mock_vs_threshold(cfg, m)
        secs = [m[k] for k in ('s1', 's2', 's3') if m[k] is not None]
        pace_ratio = round(m['s3'] / m['s1'], 2) if m['s1'] and m['s3'] else None
        changes = None   # attempts.csv khong con mock_id nen khong tinh duoc so lan doi dap an theo tung mock
        grouped = [m[k] for k in ('predictive', 'agile', 'hybrid')]
        entry = {
            'mock_id': m['id'], 'date': iso(m['date']), 'source': m['source'], 'total_pct': m['total'],
            'people_pct': m['people'], 'process_pct': m['process'], 'be_pct': m['be'],
            'predictive_pct': m['predictive'], 'agile_pct': m['agile'], 'hybrid_pct': m['hybrid'],
            'agile_hybrid_vs_predictive_gap': (
                r1(m['predictive'] - (m['agile'] + m['hybrid']) / 2.0)
                if None not in grouped else None),
            'minutes': m['minutes'], 'sec_per_q': {'s1': m['s1'], 's2': m['s2'], 's3': m['s3']},
            'sec_per_q_slowest': max(secs) if secs else None,
            'over_time_limit': bool(secs and max(secs) > sec_limit),
            'section3_vs_section1_pace': pace_ratio,
            'flagged': m['flagged'], 'energy_pre': m['energy'],
            'delta_total_vs_previous': r1(m['total'] - prev['total']) if prev else None,
            'answer_changes': changes,
        }
        entry.update(v)
        out.append(entry)
        prev = m
    block = {
        'count': len(out), 'items': out, 'latest': out[-1] if out else None,
        'planned_dates': [iso(d) for d in planned_dates], 'missing_planned': missing,
        'time_limit_sec_per_q': sec_limit,
        'section_accuracy': insufficient(
            'mocks.csv chưa có % đúng theo từng phần nên chưa tính được "phần 3 thấp hơn phần 1" (R8); '
            'hiện chỉ có tốc độ giây/câu theo phần'),
    }
    if not out:
        block.update(insufficient('chưa có bài mock nào trong mocks.csv'))
    else:
        block['status'] = 'ok'
    return block


# -------------------------------------------------------------- module 5
def build_errors(data):
    cfg, today = data.cfg, data.today
    errs = data.errors
    if not errs:
        return insufficient('chưa có dòng nào trong errors.csv', total=0)
    total = len(errs)
    counts = dict((c, 0) for c in ROOT_CAUSES)
    for e in errs:
        counts[e['cause']] += 1
    ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    pareto, cum = [], 0
    for cause, n in ordered:
        if n == 0:
            continue
        cum += n
        pareto.append({'cause': cause, 'label': ROOT_CAUSES[cause], 'n': n,
                       'pct': round(100.0 * n / total, 1), 'cum_pct': round(100.0 * cum / total, 1)})
    mindset = sum(counts[c] for c in MINDSET_CAUSES)
    mindset_pct = round(100.0 * mindset / total, 1)
    traps = {}
    for e in errs:
        if e['cause'] in MINDSET_CAUSES:
            key = e['trap'] if e['trap'] in TRAP_TYPES else None
            traps[key] = traps.get(key, 0) + 1
    trap_rows = [{'trap': k, 'label': TRAP_TYPES.get(k, 'chưa chọn loại bẫy'), 'n': n}
                 for k, n in sorted(traps.items(), key=lambda kv: (-kv[1], kv[0] or 0))]

    lo7 = today - timedelta(days=6)
    last7 = [e for e in errs if lo7 <= e['date'] <= today]
    repeats7 = sum(1 for e in last7 if e['repeat'])
    repeat_pct = round(100.0 * repeats7 / len(last7), 1) if last7 else None

    by_task = {}
    for e in errs:
        by_task[e['task']] = by_task.get(e['task'], 0) + 1
    top_tasks = [{'task_code': k, 'domain': data.task_domain.get(k), 'n': n}
                 for k, n in sorted(by_task.items(), key=lambda kv: (-kv[1], kv[0]))[:5]]
    by_domain = {}
    for e in errs:
        dom = data.task_domain.get(e['task'])
        by_domain[dom] = by_domain.get(dom, 0) + 1

    # ty le phan tich loi: cau sai lan dau da co trong so loi
    if data.first:
        wrong = [a for a in data.first if a['correct'] == 0]
        refs = set(e['ref'] for e in errs)
        covered = sum(1 for a in wrong if a['ref'] in refs)
        analyzed = {'status': 'ok', 'wrong_first_attempts': len(wrong), 'logged': covered,
                    'pct': pct(covered, len(wrong))}
    else:
        analyzed = insufficient('cần attempts.csv để biết có bao nhiêu câu sai lượt đầu')

    rt = {'d2_recorded': 0, 'd2_pass': 0, 'd7_recorded': 0, 'd7_pass': 0, 'd2_due': 0, 'd7_due': 0}
    for e in errs:
        for stage, key in (('d2', 2), ('d7', 7)):
            val = e[stage]
            if val in ('0', '1'):
                rt[stage + '_recorded'] += 1
                rt[stage + '_pass'] += int(val)
            elif e['date'] + timedelta(days=key) <= today:
                rt[stage + '_due'] += 1
    recorded = rt['d2_recorded'] + rt['d7_recorded']
    rt['pass_pct'] = pct(rt['d2_pass'] + rt['d7_pass'], recorded)
    rules = cfg['rules']
    return {
        'status': 'ok', 'total': total, 'last7_total': len(last7),
        'by_cause': pareto, 'trap_breakdown': trap_rows,
        'mindset': {'n': mindset, 'pct': mindset_pct, 'threshold_pct': rules['mindset_share_pct'],
                    'flag': mindset_pct > rules['mindset_share_pct'], 'causes': list(MINDSET_CAUSES)},
        'repeat_last7': {'n': repeats7, 'of': len(last7), 'pct': repeat_pct,
                         'threshold_pct': cfg['repeat_error_max_pct'],
                         'flag': repeat_pct is not None and repeat_pct > cfg['repeat_error_max_pct']},
        'analyzed_rate': analyzed, 'top_tasks': top_tasks,
        'by_domain': dict((k or 'unknown', v) for k, v in by_domain.items()),
        'retest': rt,
        'incomplete_entries': sum(1 for e in errs if not e['complete']),
    }


# -------------------------------------------------------------- module 6
HIGH_CONFIDENCE = 4
MINUTES_WINDOW_DAYS = 7
ACTIVE_ACTIVITIES = ('questions', 'anki', 'error_review', 'mock')


def set_of_ref(ref, set_ids):
    """Tim set_id la tien to dai nhat cua question_ref (domain-people-Q6 -> domain-people)."""
    best = None
    for sid in set_ids:
        if ref.startswith(sid + '-') and (best is None or len(sid) > len(best)):
            best = sid
    return best


def build_review_queue(data):
    cfg, today = data.cfg, data.today
    warn_days = cfg['set_review_overdue_warn_days']
    set_ids = [s['set_id'] for s in data.sets]

    # ---- tang 1: lam lai ca de
    items = []
    for s in data.sets:
        sid = s['set_id']
        full = [x for x in data.sessions if x['set'] == sid and x['scope'] == 'full']
        rounds = [{'round': x['round'], 'date': iso(x['date']), 'n': x['n'], 'correct': x['correct'],
                   'pct': pct(x['correct'], x['n'])} for x in full]
        pending = sorted([r for r in data.schedule if r['set'] == sid and r['status'] == 'pending' and r['due']],
                         key=lambda r: r['due'])
        nxt = pending[0] if pending else None
        overdue = max(0, (today - nxt['due']).days) if nxt else 0
        items.append({
            'set_id': sid, 'title': s['title'], 'status': s['status'],
            'n_questions': to_int(s['n_questions']), 'rounds_done': len(full), 'rounds': rounds,
            'last_pct': rounds[-1]['pct'] if rounds else None,
            'change_vs_previous_round': (r1(rounds[-1]['pct'] - rounds[-2]['pct'])
                                         if len(rounds) >= 2 else None),
            'next': ({'round': nxt['round'], 'due_date': iso(nxt['due']), 'interval_days': nxt['interval'],
                      'note': nxt['note']} if nxt else None),
            'due_today': bool(nxt and nxt['due'] <= today), 'overdue_days': overdue,
            'overdue_warn': overdue > warn_days,
            'not_started': s['status'] == 'active' and not full})
    # Cac bai test da lam moi ngay, 7 ngay gan nhat ke ca hom nay (moi luot lam du de la mot lan lam).
    # Phut cua mot lan lam = `minutes` cua bai test trong sets.csv; None khi bai test chua co so phut.
    title_of = dict((s['set_id'], s['title']) for s in data.sets)
    set_minutes = dict((s['set_id'], to_int(s.get('minutes'))) for s in data.sets)
    minutes_days = []
    for back in range(MINUTES_WINDOW_DAYS - 1, -1, -1):
        d = today - timedelta(days=back)
        per = {}
        for x in data.sessions:
            if x['date'] != d or x['scope'] != 'full':
                continue
            e = per.setdefault(x['set'], {'set_id': x['set'], 'title': title_of.get(x['set'], x['set']),
                                          'sessions': 0, 'minutes': None})
            e['sessions'] += 1
            if set_minutes.get(x['set']) is not None:
                e['minutes'] = (e['minutes'] or 0) + set_minutes[x['set']]
        tests = sorted(per.values(), key=lambda e: e['set_id'])
        minutes_days.append({'date': iso(d), 'tests': tests,
                             'total_min': sum(t['minutes'] or 0 for t in tests),
                             'tests_without_minutes': sum(1 for t in tests if t['minutes'] is None)})
    active = [x for x in items if x['status'] == 'active']
    sets_block = {
        'minutes_7d': {'window_days': MINUTES_WINDOW_DAYS, 'days': minutes_days,
                       'total_min': sum(x['total_min'] for x in minutes_days)},
        'items': items,
        'due': [x['set_id'] for x in active if x['due_today']],
        'overdue': [x['set_id'] for x in active if x['overdue_days'] > 0],
        'overdue_warn': [x['set_id'] for x in active if x['overdue_warn']],
        'not_started': [x['set_id'] for x in items if x['not_started']],
        'mastered': [x['set_id'] for x in items if x['status'] == 'mastered'],
        'overdue_warn_days': warn_days,
    }
    if not items:
        sets_block.update(insufficient('chưa có đề nào trong sets.csv (chạy `sets scan`)'))
    else:
        sets_block['status'] = 'ok'

    # ---- ket qua tung cau qua cac luot
    by_ref = {}
    for a in data.attempts:
        if a['ref']:
            by_ref.setdefault(a['ref'], []).append(a)
    card_refs = set(c['ref'] for c in data.cards if c['ref'])
    counts = {'stable': 0, 'learned': 0, 'regressed': 0, 'persistent': 0}
    per_set, persistent = {}, []
    for ref, rows in sorted(by_ref.items()):
        rows = sorted(rows, key=lambda a: (a['round'] or 1, a['date'], a['i']))
        if len(rows) < 2:
            continue
        prev, last = rows[-2]['correct'], rows[-1]['correct']
        if last == 0 and prev == 0:
            kind = 'persistent'
        elif last == 0:
            kind = 'regressed'
        elif any(r['correct'] == 0 for r in rows[:-1]):
            kind = 'learned'
        else:
            kind = 'stable'
        counts[kind] += 1
        sid = set_of_ref(ref, set_ids)
        if sid:
            per_set.setdefault(sid, dict((k, 0) for k in counts))[kind] += 1
        if kind == 'persistent':
            # chon lai dung dap an sai cu = hieu sai co he thong (bay hap dan that); doi dap an sai = chua nam hoac doan
            known = bool(rows[-1]['answer'] and rows[-2]['answer'])
            persistent.append({'question_ref': ref, 'task_code': rows[-1]['task'], 'rounds': len(rows),
                               'has_card': ref in card_refs, 'answers': [r['answer'] for r in rows],
                               'same_wrong_answer': rows[-1]['answer'] == rows[-2]['answer'] if known else None})
    outcomes = {'counts': counts, 'by_set': per_set, 'persistent': persistent[:20],
                'persistent_without_card': sum(1 for p in persistent if not p['has_card']),
                'persistent_same_wrong_answer': sum(1 for p in persistent if p['same_wrong_answer']),
                'rule': 'dựa trên hai lượt gần nhất của mỗi câu; chỉ xét câu có từ 2 lượt trở lên'}
    if not any(counts.values()):
        outcomes.update(insufficient('chưa có câu nào được làm từ 2 lượt trở lên trong attempts.csv'))
    else:
        outcomes['status'] = 'ok'

    # ---- tang 3: the
    cards = data.cards
    cards_block = {'total': len(cards)}
    if not cards:
        cards_block.update(insufficient('chưa có thẻ trong cards.csv (dùng `card add`) hoặc anh dùng Anki'))
    else:
        due = [c for c in cards if c['due'] and c['due'] <= today]
        overdue = [c for c in cards if c['due'] and c['due'] < today]
        lo = today - timedelta(days=cfg['retention_window_days'] - 1)
        recent = [r for r in data.card_reviews if lo <= r['date'] <= today]
        retention = pct(sum(r['result'] for r in recent), len(recent))
        boxes = dict((str(b), sum(1 for c in cards if c['box'] == b)) for b in range(1, 6))
        cards_block.update({
            'status': 'ok', 'due': len(due), 'overdue': len(overdue),
            'daily_volume': cfg['card_daily_volume'],
            'overdue_exceeds_daily_volume': len(overdue) > cfg['card_daily_volume'],
            'created_last7': sum(1 for c in cards if c['created'] and c['created'] >= today - timedelta(days=6)),
            'boxes': boxes,
            'retention': {'pct': retention, 'reviews': len(recent), 'window_days': cfg['retention_window_days'],
                          'min_pct': cfg['retention_min'],
                          'flag': retention is not None and retention < cfg['retention_min']}})

    # ---- tang 2: "tu tin nhung sai" can lam lai D+2, D+7
    latest_err = {}
    for e in data.errors:
        latest_err[e['ref']] = e
    queue, confident_wrong = [], 0
    for a in data.first:
        if a['conf'] is None or a['conf'] < HIGH_CONFIDENCE or a['correct'] != 0:
            continue
        confident_wrong += 1
        e = latest_err.get(a['ref'])
        due_d2, due_d7 = a['date'] + timedelta(days=2), a['date'] + timedelta(days=7)
        d2 = e['d2'] if e else ''
        d7 = e['d7'] if e else ''
        stage = None
        if d2 == '' and due_d2 <= today:
            stage = 'd2'
        elif d7 == '' and due_d7 <= today:
            stage = 'd7'
        if stage or not e:
            queue.append({'question_ref': a['ref'], 'task_code': a['task'], 'confidence': a['conf'],
                          'date': iso(a['date']), 'in_error_log': bool(e), 'retest_due': stage,
                          'due_date': iso(due_d2 if stage != 'd7' else due_d7)})
    queue.sort(key=lambda q: q['due_date'])
    confident_block = {'status': 'ok' if data.first else 'insufficient_data',
                       'confident_wrong_total': confident_wrong, 'queue_size': len(queue),
                       'not_in_error_log': sum(1 for q in queue if not q['in_error_log']),
                       'queue': queue[:20], 'min_confidence': HIGH_CONFIDENCE}
    if not data.first:
        confident_block['reason'] = 'cần attempts.csv có cột confidence'
    return {'status': 'ok', 'sets': sets_block, 'question_outcomes': outcomes, 'cards': cards_block,
            'confident_wrong': confident_block}


# -------------------------------------------------------------- module 7
def build_habits(data):
    cfg, today = data.cfg, data.today
    start = to_date(cfg['study_start'])
    study = [s for s in data.study if s['date'] >= start]
    lo7 = today - timedelta(days=6)

    def active_of(rows):
        total = sum(s['minutes'] for s in rows)
        act = sum(s['minutes'] for s in rows if s['activity'] in ACTIVE_ACTIVITIES)
        return total, act, pct(act, total)

    if not study:
        study_block = insufficient('chưa có phiên học nào trong study_log.csv')
    else:
        total, act, share = active_of(study)
        last7 = [s for s in study if lo7 <= s['date'] <= today]
        t7, a7, share7 = active_of(last7)
        weeks = {}
        for s in study:
            w = (s['date'] - start).days // 7 + 1
            weeks.setdefault(w, []).append(s)
        weekly = []
        for w in sorted(weeks):
            wt, wa, wp = active_of(weeks[w])
            weekly.append({'week': w, 'minutes': wt, 'active_pct': wp,
                           'effective_min': round(sum(s['effective'] for s in weeks[w]), 1)})
        week_now = (today - start).days // 7 + 1 if today >= start else None
        days = sorted(set(s['date'] for s in study))
        longest = run = 0
        prev = None
        for d in days:
            run = run + 1 if prev is not None and (d - prev).days == 1 else 1
            longest = max(longest, run)
            prev = d
        cursor = today if today in days else today - timedelta(days=1)
        streak = 0
        while cursor in days:
            streak += 1
            cursor -= timedelta(days=1)
        minutes7 = sum(s['minutes'] for s in last7)
        study_block = {
            'status': 'ok', 'total_min': total, 'effective_min': round(sum(s['effective'] for s in study), 1),
            'active_share': {
                'overall_pct': share, 'last7_pct': share7, 'last7_minutes': t7,
                'threshold_pct': cfg['active_study_min_pct'], 'from_week': 3, 'week_now': week_now,
                'flag': bool(week_now is not None and week_now >= 3 and share7 is not None
                             and share7 < cfg['active_study_min_pct'])},
            'passive_activities': ['read', 'video'], 'weekly': weekly,
            'last7': {'minutes': minutes7, 'effective_min': round(sum(s['effective'] for s in last7), 1),
                      'avg_focus': (round(sum(s['minutes'] * s['focus'] for s in last7) / float(minutes7), 2)
                                    if minutes7 else None)},
            'streak_days': streak, 'longest_streak_days': longest,
        }

    wb = data.wellbeing
    if not wb:
        wb_block = insufficient('chưa có dòng nào trong wellbeing.csv (dùng `well`)')
    else:
        last7 = [w for w in wb if lo7 <= w['date'] <= today]
        latest = wb[-1]
        run, cursor = 0, latest['date']
        by_date = dict((w['date'], w) for w in wb)
        while cursor in by_date and by_date[cursor]['fatigue'] >= cfg['fatigue_warn']:
            run += 1
            cursor -= timedelta(days=1)
        load = {}
        for w in last7:
            load[w['work']] = load.get(w['work'], 0) + 1
        wb_block = {
            'status': 'ok', 'entries': len(wb),
            'latest': {'date': iso(latest['date']), 'sleep_h': latest['sleep'], 'fatigue': latest['fatigue'],
                       'work_load': latest['work']},
            'last7': {'entries': len(last7),
                      'avg_sleep_h': round(sum(w['sleep'] for w in last7) / len(last7), 2) if last7 else None,
                      'avg_fatigue': round(sum(w['fatigue'] for w in last7) / float(len(last7)), 2) if last7 else None,
                      'short_sleep_days': sum(1 for w in last7 if w['sleep'] < cfg['sleep_warn_h']),
                      'high_fatigue_days': sum(1 for w in last7 if w['fatigue'] >= cfg['fatigue_warn']),
                      'work_load_counts': load},
            'high_fatigue_run_days': run if (today - latest['date']).days <= 1 else 0,
            'thresholds': {'sleep_warn_h': cfg['sleep_warn_h'], 'fatigue_warn': cfg['fatigue_warn']},
        }
    status = 'ok' if study_block.get('status') == 'ok' or wb_block.get('status') == 'ok' else 'insufficient_data'
    return {'status': status, 'study': study_block, 'wellbeing': wb_block}


# -------------------------------------------------------------- module 8
def build_calibration(data):
    cfg = data.cfg
    rows = [a for a in data.first if a['conf'] in (1, 2, 3, 4, 5)][-cfg['ri_window']:]
    min_n = cfg['min_n_per_task']
    if len(rows) < min_n:
        return insufficient('cần ít nhất %d câu lượt đầu có điểm tự tin 1-5 (hiện có %d)' % (min_n, len(rows)),
                            n=len(rows))
    pmap = dict((int(k), v) for k, v in cfg['confidence_map'].items())
    n = len(rows)
    correct = sum(a['correct'] for a in rows)
    high = [a for a in rows if a['conf'] >= HIGH_CONFIDENCE]
    low = [a for a in rows if a['conf'] < HIGH_CONFIDENCE]
    cells = {
        'confident_right': sum(a['correct'] for a in high),
        'confident_wrong': sum(1 - a['correct'] for a in high),
        'unsure_right': sum(a['correct'] for a in low),
        'unsure_wrong': sum(1 - a['correct'] for a in low)}
    matrix = dict((k, {'n': v, 'pct': pct(v, n)}) for k, v in cells.items())
    mean_p = sum(pmap[a['conf']] for a in rows) / float(n)
    accuracy = correct / float(n)
    bias = round((mean_p - accuracy) * 100, 1)
    brier = round(sum((pmap[a['conf']] - a['correct']) ** 2 for a in rows) / float(n), 3)
    overconf = matrix['confident_wrong']['pct']
    by_level = []
    for level in (1, 2, 3, 4, 5):
        sub = [a for a in rows if a['conf'] == level]
        by_level.append({'confidence': level, 'n': len(sub), 'expected_pct': round(pmap[level] * 100, 1),
                         'accuracy_pct': pct(sum(a['correct'] for a in sub), len(sub))})
    recall = {}
    for key in ('none', 'match', 'miss'):
        sub = [a for a in rows if a['recall'] == key]
        recall[key] = {'n': len(sub), 'pct': pct(sum(a['correct'] for a in sub), len(sub)) if sub else None,
                       'enough_data': len(sub) >= min_n}
    effect = None
    if recall['none']['enough_data'] and recall['match']['enough_data'] or (
            recall['none']['enough_data'] and recall['miss']['enough_data']):
        tried = [a for a in rows if a['recall'] in ('match', 'miss')]
        effect = r1(pct(sum(a['correct'] for a in tried), len(tried)) - recall['none']['pct'])
    return {
        'status': 'ok', 'n': n, 'window': cfg['ri_window'], 'accuracy_pct': round(accuracy * 100, 1),
        'mean_confidence_pct': round(mean_p * 100, 1), 'matrix': matrix,
        'overconfident_wrong_pct': overconf, 'overconfident_threshold_pct': cfg['overconfident_max_pct'],
        'overconfident_flag': overconf > cfg['overconfident_max_pct'],
        'bias_pts': bias, 'bias_threshold_pts': cfg['bias_max_pts'], 'bias_flag': bias > cfg['bias_max_pts'],
        'brier': brier, 'by_confidence': by_level,
        'active_recall': {'groups': recall, 'effect_pts_vs_no_recall': effect,
                          'note': 'effect = % đúng khi đã tự nêu đáp án trước (match + miss) trừ % đúng khi xem luôn lựa chọn'},
        'high_confidence_from': HIGH_CONFIDENCE,
    }


# -------------------------------------------------------- quy tac dieu chinh
RULE_TEXT = {
    'R1': ('Domain yếu', 'Trong 3 ngày tới dành 50% thời gian luyện câu cho domain đó'),
    'R2': ('Task yếu', 'Học lại task + 20 câu chọn lọc; test lại sau 3 ngày'),
    'R3': ('SPI thấp nhiều ngày', 'Dùng 1 buffer day; cắt đọc thụ động trước, giữ Anki và review lỗi'),
    'R4': ('Nợ thẻ ôn', 'Ngừng thẻ mới đến khi hết nợ'),
    'R5': ('Mệt hoặc thiếu ngủ', 'Ngày phục hồi: chỉ 20–30 phút Anki'),
    'R6': ('Lỡ 1 ngày', 'Chia phần thiếu vào 2–3 ngày sau (+20–30 phút/ngày)'),
    'R7': ('Lỡ nhiều ngày trong tuần', 'Lên lại kế hoạch tuần theo top điểm ưu tiên ôn'),
    'R8': ('Hụt sức bền cuối bài mock', 'Thêm 1 buổi 120 câu liên tục mỗi tuần'),
    'R9': ('Agile/hybrid yếu hơn predictive', 'Đọc lại Agile Practice Guide, ưu tiên câu agile/hybrid'),
    'G1': ('Cổng G1: cân nhắc dời lịch miễn phí', 'Cân nhắc dời lịch thi trước hết ngày %s (miễn phí)'),
    'G2': ('Cổng G2: cân nhắc dời lịch có phí', 'Cân nhắc dời lịch thi (US$%s); quyết định trước %s'),
}


def build_rules(data, blocks):
    cfg, today = data.cfg, data.today
    rules, min_n = cfg['rules'], cfg['min_n_per_task']
    checks = []

    def add(code, status, value=None, detail='', **extra):
        title, action = RULE_TEXT[code]
        if code == 'G1':
            action = action % cfg['reschedule_free_until']
        elif code == 'G2':
            action = action % (cfg['reschedule_fee_usd'], cfg['lock_deadline'])
        item = {'code': code, 'title': title, 'status': status, 'value': value, 'detail': detail,
                'action': action}
        item.update(extra)
        checks.append(item)

    # R1 - domain < 65% tren 30 cau gan nhat cua domain
    stats = {}
    for dom in DOMAINS:
        sub = [a for a in data.first if a['domain'] == dom][-cfg['heatmap_window']:]
        stats[dom] = (len(sub), pct(sum(a['correct'] for a in sub), len(sub)))
    measured = dict((d, v) for d, v in stats.items() if v[0] >= min_n)
    hit = [d for d in DOMAINS if d in measured and measured[d][1] < rules['R1']['domain_pct']]
    if hit:
        add('R1', 'triggered', dict((d, measured[d][1]) for d in hit),
            '%s dưới %s%% trên %d câu gần nhất' % (', '.join(DOMAIN_LABEL[d] for d in hit),
                                                    rules['R1']['domain_pct'], cfg['heatmap_window']),
            domains=hit)
    elif measured:
        add('R1', 'clear', dict((d, v[1]) for d, v in measured.items()))
    else:
        add('R1', 'insufficient_data', None, 'chưa domain nào đủ %d câu lượt đầu' % min_n)

    # R2 - task < 60% voi >= 10 cau
    heat = blocks['heatmap']
    if heat.get('status') != 'ok':
        add('R2', 'insufficient_data', None, heat.get('reason', ''))
    else:
        seen = [t for t in heat['tasks'] if t['status'] != 'insufficient_data']
        bad = [t for t in seen if t['pct_raw'] < rules['R2']['task_pct']]
        if bad:
            add('R2', 'triggered', dict((t['task_code'], t['pct']) for t in bad),
                'task dưới %s%%: %s' % (rules['R2']['task_pct'], ', '.join(t['task_code'] for t in bad)),
                tasks=[t['task_code'] for t in bad])
        elif seen:
            add('R2', 'clear', None, '%d task đủ dữ liệu, không task nào dưới %s%%' % (len(seen), rules['R2']['task_pct']))
        else:
            add('R2', 'insufficient_data', None, 'chưa task nào đủ %d câu' % min_n)

    # R3 - SPI < 0,85 ba ngay lien tiep
    series = blocks['progress']['spi']['series_last7']
    need = rules['R3']['consecutive_days']
    last = [x['spi'] for x in series[-need:]]
    if len(last) < need or any(v is None for v in last):
        add('R3', 'insufficient_data', None, 'chưa đủ %d ngày có SPI' % need)
    elif all(v < cfg['spi_warn'] for v in last):
        add('R3', 'triggered', last, 'SPI %s đều dưới %s' % (', '.join(num(v, 2) for v in last),
                                                              num(cfg['spi_warn'], 2)))
    else:
        add('R3', 'clear', last)

    # R4 - the qua han > khoi luong 1 ngay
    cards = blocks['review_queue']['cards']
    if cards.get('status') != 'ok':
        add('R4', 'insufficient_data', None, cards.get('reason', ''))
    elif cards['overdue_exceeds_daily_volume']:
        add('R4', 'triggered', {'overdue': cards['overdue'], 'daily_volume': cards['daily_volume']},
            '%d thẻ quá hạn, nhiều hơn khối lượng 1 ngày (%d)' % (cards['overdue'], cards['daily_volume']))
    else:
        add('R4', 'clear', {'overdue': cards['overdue'], 'daily_volume': cards['daily_volume']})

    # R5 - met >= 4 hai ngay lien hoac ngu < 6 gio
    wb = blocks['habits']['wellbeing']
    recent = [w for w in data.wellbeing if w['date'] >= today - timedelta(days=1)]
    if wb.get('status') != 'ok' or not recent:
        add('R5', 'insufficient_data', None, 'chưa có dòng well của hôm nay hoặc hôm qua')
    else:
        short = [w for w in recent if w['sleep'] < cfg['sleep_warn_h']]
        run = wb['high_fatigue_run_days']
        if short or run >= rules['R5']['consecutive_days']:
            reasons = []
            if short:
                reasons.append('ngủ %s giờ (<%s)' % (short[-1]['sleep'], cfg['sleep_warn_h']))
            if run >= rules['R5']['consecutive_days']:
                reasons.append('mệt >=%d trong %d ngày liền' % (cfg['fatigue_warn'], run))
            add('R5', 'triggered', {'sleep_h': recent[-1]['sleep'], 'fatigue_run_days': run}, '; '.join(reasons))
        else:
            add('R5', 'clear', {'sleep_h': recent[-1]['sleep'], 'fatigue_run_days': run})

    # R6 / R7 - bo lo ngay
    missed = blocks['progress']['missed_days_last7']
    yesterday = iso(today - timedelta(days=1))
    if len(missed) >= rules['R7']['missed_days_in_week']:
        add('R6', 'clear', None, 'đã thuộc R7')
        add('R7', 'triggered', missed, 'lỡ %d ngày trong 7 ngày qua' % len(missed), missed_days=missed)
    else:
        if yesterday in missed:
            plan_row = data.plan_by_date.get(today - timedelta(days=1))
            minutes = plan_row['planned_min'] if plan_row else 0
            add('R6', 'triggered', {'date': yesterday, 'planned_min': minutes},
                'lỡ ngày %s (kế hoạch %d phút); chia thêm khoảng %d phút/ngày trong 3 ngày tới'
                % (yesterday, minutes, int(round(minutes / 3.0))))
        else:
            add('R6', 'clear')
        add('R7', 'clear', len(missed))

    # R8 - can % dung theo phan cua mock
    add('R8', 'insufficient_data', None, blocks['mocks']['section_accuracy']['reason'])

    # R9 - agile + hybrid thap hon predictive >= 10 diem
    window = data.first[-cfg['ri_window']:]
    pred = [a for a in window if a['approach'] == 'predictive']
    agile = [a for a in window if a['approach'] in ('agile', 'hybrid')]
    gap_limit = rules['R9']['agile_gap_pts']
    if len(pred) >= min_n and len(agile) >= min_n:
        gap = r1(pct(sum(a['correct'] for a in pred), len(pred)) - pct(sum(a['correct'] for a in agile), len(agile)))
        value = {'predictive_pct': pct(sum(a['correct'] for a in pred), len(pred)),
                 'agile_hybrid_pct': pct(sum(a['correct'] for a in agile), len(agile)), 'gap_pts': gap,
                 'basis': 'attempts'}
        add('R9', 'triggered' if gap >= gap_limit else 'clear', value,
            'agile+hybrid thấp hơn predictive %s điểm' % num(gap) if gap >= gap_limit else '')
    elif data.mocks and data.mocks[-1]['predictive'] is not None and data.mocks[-1]['agile'] is not None \
            and data.mocks[-1]['hybrid'] is not None:
        m = data.mocks[-1]
        gap = r1(m['predictive'] - (m['agile'] + m['hybrid']) / 2.0)
        add('R9', 'triggered' if gap >= gap_limit else 'clear',
            {'gap_pts': gap, 'basis': 'latest_mock', 'mock_id': m['id']},
            'theo mock %s: agile/hybrid thấp hơn predictive %s điểm' % (m['id'], num(gap)) if gap >= gap_limit else '')
    else:
        add('R9', 'insufficient_data', None,
            'cần >= %d câu predictive và >= %d câu agile/hybrid (lượt đầu) hoặc một mock có %% theo approach'
            % (min_n, min_n))

    # G1 - mo tu 16/12 den het 18/12
    gates = blocks['overview']['gates']
    g1 = gates['G1']
    ri_delta = blocks['overview']['ri_delta_7d']
    first_mock = data.mocks[0] if data.mocks else None
    g1_value = None
    if first_mock:
        g1_value = {'mock1_id': first_mock['id'], 'mock1_total_pct': first_mock['total'], 'ri_delta_7d': ri_delta}
    if g1['status'] == 'upcoming':
        add('G1', 'not_yet', g1_value, 'cổng mở sau %d ngày (%s)' % (g1['days_to_start'], g1['start']))
    elif g1['status'] == 'closed':
        add('G1', 'expired', g1_value, 'hạn đổi lịch miễn phí đã qua (%s)' % g1['end'])
    elif not first_mock:
        add('G1', 'insufficient_data', None, 'chưa có Mock 1 trong mocks.csv')
    else:
        low = first_mock['total'] < rules['G1']['mock1_pct']
        not_rising = ri_delta is None or ri_delta <= 0
        if low and not_rising:
            add('G1', 'triggered', g1_value,
                'Mock 1 %s%% (<%s%%) và RI %s' % (num(first_mock['total']), rules['G1']['mock1_pct'],
                                                  'chưa có mốc so sánh' if ri_delta is None else 'không tăng (%+.1f)' % ri_delta),
                days_to_deadline=g1['days_to_deadline'])
        else:
            add('G1', 'clear', g1_value)

    # G2 - tu 06/01 den han khoa lich
    g2 = gates['G2']
    lock_days = gates['days_to_lock_deadline']
    last_two = data.mocks[-2:]
    two_below = (len(last_two) == 2 and all(not mock_vs_threshold(cfg, m)['meets_total'] for m in last_two))
    floor = rules['G2']['domain_pct']
    low_domains = []
    if data.mocks:
        m = data.mocks[-1]
        low_domains += [d for d in DOMAINS if m[d] is not None and m[d] < floor]
    ri_dom = blocks['overview']['ri']['by_domain']
    low_domains += [d for d in DOMAINS if ri_dom[d]['n'] >= min_n and ri_dom[d]['pct'] < floor and d not in low_domains]
    g2_value = {'last_two_mocks_below_threshold': two_below, 'domains_below_floor': low_domains}
    if g2['status'] == 'upcoming':
        add('G2', 'not_yet', g2_value, 'cổng mở sau %d ngày (%s)' % (g2['days_to'], g2['date']))
    elif lock_days < 0:
        add('G2', 'expired', g2_value, 'đã quá hạn khóa lịch thi (%s)' % cfg['lock_deadline'])
    elif not data.mocks and not any(ri_dom[d]['n'] >= min_n for d in DOMAINS):
        add('G2', 'insufficient_data', None, 'chưa có mock hay đủ câu lẻ để xét')
    elif two_below or low_domains:
        why = []
        if two_below:
            why.append('2 mock gần nhất đều dưới ngưỡng nguồn')
        if low_domains:
            why.append('domain dưới %s%%: %s' % (floor, ', '.join(DOMAIN_LABEL[d] for d in low_domains)))
        add('G2', 'triggered', g2_value, '; '.join(why), days_to_lock_deadline=lock_days)
    else:
        add('G2', 'clear', g2_value)

    recent_adj = set(a['rule'] for a in data.adjustments
                     if a['approved'] and today - timedelta(days=7) <= a['date'] <= today)
    for item in checks:
        if item['status'] == 'triggered':
            item['already_applied_last7d'] = item['code'] in recent_adj
    return checks


# ----------------------------------------------------------------- tong hop
def build_report(inp):
    data = Data(inp)
    heat, priorities = build_heatmap(data)
    tables = inp.get('table_status', {})
    blocks = {
        'overview': build_overview(data),
        'progress': build_progress(data),
        'heatmap': heat,
        'mocks': build_mocks(data),
        'errors': build_errors(data),
        'review_queue': build_review_queue(data),
        'habits': build_habits(data),
        'calibration': build_calibration(data),
    }
    checks = build_rules(data, blocks)
    return {
        'generated_at': inp['generated_at'],
        'today': iso(data.today),
        'data_status': {
            'tables': tables,
            'invalid_rows': dict((k, v) for k, v in data.invalid.items() if v),
            'attempts_unknown_task_code': data.unknown_task_rows,
            'attempts_domain_only': data.domain_only_rows,
            'rule': 'chỉ tính lượt làm đầu (first_attempt = 1) vào RI, heatmap và calibration',
        },
        'overview': blocks['overview'],
        'progress': blocks['progress'],
        'heatmap': heat,
        'priorities': priorities,
        'mocks': blocks['mocks'],
        'errors': blocks['errors'],
        'review_queue': blocks['review_queue'],
        'habits': blocks['habits'],
        'calibration': blocks['calibration'],
        'triggered_rules': [c for c in checks if c['status'] == 'triggered'],
        'rule_checks': [dict((k, c[k]) for k in ('code', 'status', 'detail')) for c in checks],
        'modules_pending': PENDING_MODULES,
    }


# ------------------------------------------------------------ ban tom tat
def num(x, digits=1):
    if x is None:
        return '–'
    s = ('%.' + str(digits) + 'f') % x
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def vn(s):
    return date.fromisoformat(s).strftime('%d/%m/%Y')


def render_summary(rep):
    o, p, h, m, e = rep['overview'], rep['progress'], rep['heatmap'], rep['mocks'], rep['errors']
    L = []
    day = 'D%d, %s' % (o['day_no'], o['phase']) if o['day_no'] else 'ngoài lịch ôn'
    L.append('PMP report %s: còn %d ngày đến kỳ thi %s (%s)' % (vn(o['today']), o['days_left'], vn(o['exam_date']), day))

    ri = o['ri']
    if ri.get('value') is None:
        L.append('[1 Tổng quan] RI: chưa đủ dữ liệu (%s)' % ri.get('reason'))
    else:
        basis = 'từ bài mock %s' % ri['mock_id'] if ri['basis'] == 'latest_mock' else 'trên %d câu lượt đầu' % ri['n']
        delta = '' if o['ri_delta_7d'] is None else ', %s%s điểm so với 7 ngày trước' % (
            '+' if o['ri_delta_7d'] >= 0 else '', num(o['ri_delta_7d']))
        light = {'green': 'xanh', 'yellow': 'vàng', 'red': 'đỏ'}[ri['band']]
        L.append('[1 Tổng quan] RI %s%% (đèn %s, %s%s)' % (num(ri['value']), light, basis, delta))
    if o['domain_below_warn']:
        L.append('  Domain dưới %s%%: %s' % (o['domain_warn_pct'], ', '.join(DOMAIN_LABEL[d] for d in o['domain_below_warn'])))
    lm = o['latest_mock']
    if lm:
        L.append('  Mock gần nhất %s (%s): %s%% so với ngưỡng nguồn %s%%, %s' % (
            lm['mock_id'], vn(lm['date']), num(lm['total_pct']), lm['total_threshold'],
            'đạt' if lm['meets_total'] and lm['meets_floor'] else 'chưa đạt'))
    g1, g2 = o['gates']['G1'], o['gates']['G2']
    if g1['status'] == 'upcoming':
        L.append('  Cổng G1 mở sau %d ngày (%s đến %s, đổi lịch miễn phí đến hết %s)' % (
            g1['days_to_start'], vn(g1['start']), vn(g1['end']), vn(g1['free_reschedule_until'])))
    elif g1['status'] == 'open':
        L.append('  Cổng G1 ĐANG MỞ: còn %d ngày đến hạn đổi lịch miễn phí (%s)' % (g1['days_to_deadline'], vn(g1['end'])))
    if g2['status'] == 'upcoming':
        L.append('  Cổng G2 sau %d ngày (%s)' % (g2['days_to'], vn(g2['date'])))

    s = p['spi']
    L.append('[2 Tiến độ] SPI %s (hiệu quả %s / kế hoạch %s phút đến hết hôm qua)%s' % (
        num(s['value'], 2), num(s['effective_min_cum']), s['planned_min_cum'],
        ', DƯỚI ngưỡng %s' % num(s['warn_below'], 2) if s['below_warn'] else ''))
    t = p['tasks']
    behind = t['behind_tasks']
    behind_text = ''
    if behind:
        behind_text = '; chậm: ' + ', '.join(behind[:6]) + (' (+%d task khác)' % (len(behind) - 6) if len(behind) > 6 else '')
    L.append('  Task đã chạm %d/%d (kế hoạch đến hôm qua: %d)%s' % (
        t['covered'], t['total'], t['planned_covered_by_yesterday'], behind_text))
    q = p['questions']
    if q.get('status') == 'ok':
        L.append('  Câu hỏi lượt đầu %d / mục tiêu %s (nên đạt %s)' % (
            q['done'], (str(q['target']['min']) if q['target']['min'] == q['target']['max'] else '%d-%d' % (q['target']['min'], q['target']['max'])), num(q['expected_by_yesterday'], 0)))
    else:
        L.append('  Câu hỏi: chưa có dữ liệu (%s)' % q['reason'])
    b = p['buffer']
    L.append('  Buffer còn %d/%d%s' % (b['remaining'], b['total'],
                                   ' (CẢNH BÁO: %s)' % b['rule'] if b['warn_low_before_check_day'] else ''))
    td = p['today']
    if td['planned_min'] is not None:
        L.append('  Hôm nay: kế hoạch %d phút%s; đã ghi %d phút (hiệu quả %s)' % (
            td['planned_min'], ' [%s]' % td['checkpoint'] if td['checkpoint'] else '', td['logged_min'], num(td['effective_min'])))
    if p['missed_days_last7']:
        L.append('  Ngày bỏ lỡ 7 ngày qua: %s' % ', '.join(vn(d) for d in p['missed_days_last7']))
    if p['mock_days_without_log']:
        L.append('  Mock chưa ghi giờ học (`log --activity mock`), nên chưa tính vào SPI: %s'
                 % ', '.join(vn(d) for d in p['mock_days_without_log']))

    if h['status'] != 'ok':
        L.append('[3 Heatmap] chưa đủ dữ liệu (%s)' % h['reason'])
    else:
        L.append('[3 Heatmap] %d/%d task đủ dữ liệu' % (h['measured_tasks'], len(h['tasks'])))
        for x in rep['priorities'][:3]:
            L.append('  Ưu tiên %d: %s %s, %s%% (%d câu, mất khoảng %s điểm)' % (
                x['rank'], x['task_code'], x['title'], num(x['pct']), x['n'], num(x['expected_loss_pts'], 2)))

    if m['status'] != 'ok':
        L.append('[4 Mock] chưa có bài mock (theo kế hoạch: %s)' % ', '.join(vn(d) for d in m['planned_dates']))
    else:
        L.append('[4 Mock] %d bài; gần nhất %s %s%%' % (m['count'], m['latest']['mock_id'], num(m['latest']['total_pct'])))
        if m['missing_planned']:
            L.append('  Mock đến hạn mà chưa ghi: %s' % ', '.join(vn(d) for d in m['missing_planned']))
    if e['status'] != 'ok':
        L.append('[5 Sổ lỗi] chưa có dòng nào')
    else:
        top = e['by_cause'][0]
        L.append('[5 Sổ lỗi] %d lỗi; nhiều nhất: %s (%s%%); nhóm ②③④ %s%%%s' % (
            e['total'], top['label'], num(top['pct']), num(e['mindset']['pct']),
            ' (VƯỢT ngưỡng %d%%)' % e['mindset']['threshold_pct'] if e['mindset']['flag'] else ''))
        r = e['repeat_last7']
        if r['of']:
            L.append('  Lỗi lặp 7 ngày: %d/%d (%s%%)%s' % (r['n'], r['of'], num(r['pct']), ' VƯỢT ngưỡng' if r['flag'] else ''))
        rt = e['retest']
        if rt['d2_due'] or rt['d7_due']:
            L.append('  Câu lỗi đến hạn làm lại: D+2 %d, D+7 %d (chạy `retest --list`)' % (rt['d2_due'], rt['d7_due']))
    # ---- module 6
    rq = rep['review_queue']
    parts = []
    sb = rq['sets']
    if sb['status'] == 'ok':
        parts.append('đề: %d đến hạn, %d quá hạn%s' % (
            len(sb['due']), len(sb['overdue']),
            ' (quá hạn lâu: %s)' % ', '.join(sb['overdue_warn']) if sb['overdue_warn'] else ''))
        if sb['not_started']:
            parts.append('chưa bắt đầu: %s' % ', '.join(sb['not_started']))
    cb = rq['cards']
    if cb.get('status') == 'ok':
        rt = cb['retention']
        parts.append('thẻ: %d đến hạn, %d quá hạn%s' % (
            cb['due'], cb['overdue'],
            ', retention %s%%' % num(rt['pct']) if rt['pct'] is not None else ''))
    oc = rq['question_outcomes']
    if oc.get('status') == 'ok':
        parts.append('câu sai dai dẳng %d, quên lại %d' % (oc['counts']['persistent'], oc['counts']['regressed']))
    cw = rq['confident_wrong']
    if cw['queue_size']:
        parts.append('"tự tin nhưng sai" cần làm lại %d' % cw['queue_size'])
    L.append('[6 Ôn tập ngắt quãng] ' + ('; '.join(parts) if parts else 'chưa có đề, thẻ hay câu làm lại nào'))
    for x in sb.get('items', []):
        if x['status'] == 'active' and x['next']:
            L.append('  %s: lượt %d đến hạn %s%s' % (
                x['set_id'], x['next']['round'], vn(x['next']['due_date']),
                ' (trễ %d ngày)' % x['overdue_days'] if x['overdue_days'] else ''))

    # ---- module 7
    hb = rep['habits']
    st, wb = hb['study'], hb['wellbeing']
    parts = []
    if st.get('status') == 'ok':
        a = st['active_share']
        parts.append('học chủ động %s%% (7 ngày)%s, chuỗi %d ngày' % (
            num(a['last7_pct']), ' DƯỚI ngưỡng %d%%' % a['threshold_pct'] if a['flag'] else '', st['streak_days']))
    if wb.get('status') == 'ok':
        l7 = wb['last7']
        if l7['entries']:
            parts.append('ngủ TB %s giờ, mệt TB %s' % (num(l7['avg_sleep_h']), num(l7['avg_fatigue'])))
    L.append('[7 Thói quen] ' + ('; '.join(parts) if parts else 'chưa có dữ liệu study_log hoặc wellbeing'))

    # ---- module 8
    cal = rep['calibration']
    if cal.get('status') != 'ok':
        L.append('[8 Calibration] chưa đủ dữ liệu (%s)' % cal['reason'])
    else:
        extra = ''
        eff = cal['active_recall']['effect_pts_vs_no_recall']
        if eff is not None:
            extra = '; tự nêu đáp án trước: %s%s điểm so với xem luôn lựa chọn' % ('+' if eff >= 0 else '', num(eff))
        L.append('[8 Calibration] tự tin–sai %s%%%s, bias %s điểm%s, Brier %s%s' % (
            num(cal['overconfident_wrong_pct']), ' (VƯỢT)' if cal['overconfident_flag'] else '',
            num(cal['bias_pts']), ' (VƯỢT)' if cal['bias_flag'] else '', num(cal['brier'], 3), extra))

    # ---- quy tac
    trig = rep['triggered_rules']
    if trig:
        L.append('Quy tắc kích hoạt (đề xuất, chờ anh duyệt):')
        for r in trig:
            L.append('  %s %s: %s -> %s%s' % (r['code'], r['title'], r['detail'], r['action'],
                                                ' [đã áp dụng trong 7 ngày qua]' if r.get('already_applied_last7d') else ''))
    else:
        L.append('Quy tắc kích hoạt: không có')
    skipped = [c['code'] for c in rep['rule_checks'] if c['status'] == 'insufficient_data']
    if skipped:
        L.append('  Chưa xét được (thiếu dữ liệu): %s' % ', '.join(skipped))

    notes = [k for k, v in rep['data_status']['tables'].items() if v == 0]
    if notes:
        L.append('Bảng chưa có dữ liệu: %s' % ', '.join(notes))
    if rep['modules_pending']:
        L.append('Chưa tính (bước sau): %s' % ', '.join(rep['modules_pending']))
    return '\n'.join(L)
