"""pmp_report.py - tinh so lieu cho `pmp.py report` (tong quan, tien do, heatmap, so loi, on tap ngat quang, ROADMAP).

Ham thuan tuy: nhan du lieu da doc san, tra ve dict (se ghi thanh out/report.json)
va chuoi tom tat. Khong doc, khong ghi file, khong import pmp.py.

Nguyen tac (CLAUDE.md muc 8): khi du lieu chua du thi tra
{"status": "insufficient_data", "reason": ...} va gia tri null; khong bia so.
Moi nguong lay tu config.json.
"""
import math
import re
from datetime import date, timedelta

import pmp_tags

DOMAINS = ['people', 'process', 'be']
DOMAIN_LABEL = {'people': 'People', 'process': 'Process', 'be': 'Business Environment'}
# Nguyên nhân trả lời sai: 5 mã R1-R5 của mục "Nguyên nhân Trả lời sai" trong question-bank/pmp_experiement.md.
# Lưu ở cột attempts.trap_type (một câu có thể có nhiều mã, cách nhau bằng `;`).
TRAP_CODES = {
    'R1': 'Không hiểu các lựa chọn',
    'R2': 'Không hiểu câu hỏi',
    'R3': 'Không nắm rõ kiến thức của Tag',
    'R4': 'Bị lừa bởi từ khóa trong câu hỏi',
    'R5': 'Bị lừa bởi từ khóa trong lựa chọn',
}
PENDING_MODULES = []  # khoa chua tinh (cac phan da chuyen sang BACKLOG.md khong con o day)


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


def band_of(value, rules):
    if value is None:
        return None
    if value >= rules['ri_green_min']:
        return 'green'
    if value >= rules['ri_yellow_min']:
        return 'yellow'
    return 'red'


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
                'milestone': r['milestone'],
                'is_buffer': r['is_buffer'] == '1', 'checkpoint': r['checkpoint']})
        self.plan.sort(key=lambda r: r['date'])
        self.plan_by_date = dict((r['date'], r) for r in self.plan)

        self.invalid = {'attempts': 0, 'attempts_trap_type': 0}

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
            # Nguyên nhân sai (R1-R5) chỉ có nghĩa ở lượt sai; mã lạ bị bỏ và đếm vào data_status.invalid_rows
            traps = [t.strip() for t in (r.get('trap_type') or '').split(';') if t.strip()]
            if any(t not in TRAP_CODES for t in traps) or (c == 1 and (traps or (r.get('why_best') or '').strip())):
                self.invalid['attempts_trap_type'] += 1
                traps = [t for t in traps if t in TRAP_CODES] if c == 0 else []
            self.attempts.append({
                'i': i, 'date': d, 'correct': c, 'first': r['first_attempt'] == '1',
                'task': task,
                'domain': self.task_domain.get(task) or (q.get('domain') if q.get('domain') in DOMAINS else None),
                'item_type': r['item_type'], 'ref': r['question_ref'],
                'round': to_int(r['round']), 'answer': r.get('answer') or '',
                'traps': traps, 'key_phrase': (r.get('key_phrase') or '').strip(),
                'why_best': (r.get('why_best') or '').strip()})
        self.attempts.sort(key=lambda a: (a['date'], a['i']))
        self.first = [a for a in self.attempts if a['first']]
        self.unknown_task_rows = sum(1 for a in self.first if a['domain'] is None)
        # Cau chi co domain (nguon khong cho nhan task): vao RI, R1 nhung khong vao heatmap theo task
        self.domain_only_rows = sum(1 for a in self.first if a['domain'] is not None and a['task'] not in self.task_domain)

        # ---- bang on tap ngat quang (tuy chon: thieu bang thi la danh sach rong)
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

        # ---- to-do ROADMAP: cac viec anh da tich (khoa -> ngay tich), do pmp.py doc tu data/todo.csv va dashboard.md
        self.todo_done = dict(inp.get('todo_done') or {})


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
    if not rows:
        reason = 'chưa có câu làm lượt đầu trong attempts.csv'
    else:
        short = ['%s %d/%d' % (DOMAIN_LABEL[d], by_domain[d]['n'], min_n) for d in DOMAINS
                 if by_domain[d]['n'] < min_n]
        reason = 'domain chưa đủ %d câu lượt đầu (%s)' % (min_n, '; '.join(short))
    base.update(insufficient(reason, value=None, band=None, basis=None))
    return base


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
        'gates': gates,
    }


# -------------------------------------------------------------- tien do
def build_progress(data):
    # Tien do tinh tu attempts va plan: so cau luot dau so voi muc ky vong theo ty le ngay on da troi qua
    # (ngay du phong khong tinh; plan.csv khong con phut ke hoach).
    cfg, today = data.cfg, data.today
    yesterday = today - timedelta(days=1)
    planned_total = sum(1 for r in data.plan if not r['is_buffer'])
    planned_c = sum(1 for r in data.plan if not r['is_buffer'] and r['date'] <= yesterday)

    today_plan = data.plan_by_date.get(today)
    today_block = {
        'date': iso(today),
        'milestone': (today_plan['milestone'] or None) if today_plan else None,
        'checkpoint': (today_plan['checkpoint'] or None) if today_plan else None,
        'is_buffer': today_plan['is_buffer'] if today_plan else None}

    tgt = cfg['question_target']
    done = len(data.first)
    expected = round(tgt['min'] * planned_c / planned_total, 1) if planned_total else None
    if not data.attempts:
        q_block = insufficient('chưa có attempts.csv (nhập qua lệnh import-lms hoặc import)',
                               done=None, target=tgt, expected_by_yesterday=expected)
    else:
        q_block = {'status': 'ok', 'done': done, 'all_rounds': len(data.attempts), 'target': tgt,
                   'expected_by_yesterday': expected,
                   'pace_ratio': round(done / expected, 2) if expected else None}

    next_cp = [{'date': iso(r['date']), 'checkpoint': r['checkpoint'], 'day_no': r['day_no']}
               for r in data.plan if r['checkpoint'] and r['date'] >= today][:4]
    return {'as_of': iso(yesterday), 'today': today_block, 'questions': q_block, 'next_checkpoints': next_cp}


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
                             tasks=[], by_item_type=[]),
                [])
    per_domain_count = {}
    for t in data.tasks:
        per_domain_count[t['domain']] = per_domain_count.get(t['domain'], 0) + 1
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
                'n_all': len(rows)}   # mọi câu lượt đầu của task (n chỉ tính trong cửa sổ heatmap_window)
        tasks_out.append(item)
        if st['enough_data']:
            loss = round(weight * (100 - st['pct']) / 100.0, 2)
            measured.append(dict(item, expected_loss_pts=loss))
    measured.sort(key=lambda x: (-x['expected_loss_pts'], x['task_code']))
    priorities = []
    for rank, x in enumerate(measured[:5], 1):
        priorities.append({'rank': rank, 'task_code': x['task_code'], 'domain': x['domain'],
                           'title': x['title'], 'pct': x['pct'], 'n': x['n'], 'weight_pct': x['weight_pct'],
                           'expected_loss_pts': x['expected_loss_pts'], 'status': x['status']})

    def group(key, values):
        out = []
        for v in values:
            rows = [a for a in data.first if a[key] == v]
            st = group_stats(rows, window, min_n)
            out.append({'value': v, 'n': st['n'], 'pct': st['pct'] if st['enough_data'] else None,
                        'status': 'ok' if st['enough_data'] else 'insufficient_data'})
        return out

    item_types = sorted(set(a['item_type'] for a in data.first if a['item_type']))
    heat = {
        'status': 'ok', 'window': window, 'min_n': min_n, 'red_below': red,
        'tasks': tasks_out, 'measured_tasks': len(measured),
        'n_all': len(data.first),
        'n_without_task': len(data.first) - sum(t['n_all'] for t in tasks_out),
        'unmeasured_tasks': [t['task_code'] for t in tasks_out if t['status'] == 'insufficient_data'],
        'by_item_type': group('item_type', item_types),
        'priority_formula': 'expected_loss_pts = weight_pct x (100 - pct) / 100; '
                            'weight_pct = trọng số domain / số task trong domain',
    }
    return heat, priorities


# -------------------------------------------------------------- module 5
def build_errors(data):
    """Module 4: nguyên nhân trả lời sai. Đọc thẳng từ các lượt sai (correct = 0) trong attempts.csv,
    cột trap_type (mã R1-R5, nhiều mã cách nhau `;`), key_phrase, why_best; không còn bảng errors riêng."""
    wrong = [a for a in data.attempts if a['correct'] == 0]
    if not wrong:
        return insufficient('chưa có lượt làm sai nào trong attempts.csv', total=0, wrong_total=0)
    rows = [a for a in wrong if a['traps']]
    if not rows:
        return insufficient('chưa lượt sai nào có nguyên nhân (cột trap_type); ghi bằng `pmp.py error`',
                            total=0, wrong_total=len(wrong))
    total = len(rows)
    counts = dict((c, 0) for c in TRAP_CODES)
    for a in rows:
        for t in a['traps']:
            counts[t] += 1
    # Một lượt có thể mang nhiều mã nên tổng các n có thể lớn hơn total; pct = n / số lượt đã phân loại
    by_cause = [{'code': c, 'label': TRAP_CODES[c], 'n': n, 'pct': round(100.0 * n / total, 1)}
                for c, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])) if n]

    def touching(codes):
        n = sum(1 for a in rows if any(t in codes for t in a['traps']))
        return {'codes': list(codes), 'n': n, 'pct': round(100.0 * n / total, 1)}
    # Ba nhóm để biết nên luyện đọc đề hay học kiến thức (R1+R2 hiểu đề, R3 kiến thức, R4+R5 từ khóa)
    groups = {'comprehension': touching(('R1', 'R2')), 'knowledge': touching(('R3',)),
              'keyword': touching(('R4', 'R5'))}

    by_task, by_domain = {}, {}
    for a in rows:
        if a['task'] in data.task_domain:
            by_task[a['task']] = by_task.get(a['task'], 0) + 1
        by_domain[a['domain'] or 'unknown'] = by_domain.get(a['domain'] or 'unknown', 0) + 1
    top_tasks = [{'task_code': k, 'domain': data.task_domain.get(k), 'n': n}
                 for k, n in sorted(by_task.items(), key=lambda kv: (-kv[1], kv[0]))[:5]]

    # Theo bài test: mỗi bài một dòng, đếm số lượt sai đã phân loại và số lượt theo từng mã R1-R5
    set_ids = [s['set_id'] for s in data.sets]
    by_set = {}
    for a in rows:
        sid = set_of_ref(a['ref'], set_ids) or ''
        d = by_set.setdefault(sid, {'set_id': sid, 'n': 0, 'causes': dict((c, 0) for c in TRAP_CODES)})
        d['n'] += 1
        for t in a['traps']:
            d['causes'][t] += 1

    first_wrong = [a for a in wrong if a['first']]
    if first_wrong:
        covered = sum(1 for a in first_wrong if a['traps'])
        analyzed = {'status': 'ok', 'wrong_first_attempts': len(first_wrong), 'logged': covered,
                    'pct': pct(covered, len(first_wrong))}
    else:
        analyzed = insufficient('chưa có lượt sai lần đầu nào')
    return {
        'status': 'ok', 'total': total, 'wrong_total': len(wrong), 'by_cause': by_cause,
        'multi_cause': {'n': sum(1 for a in rows if len(a['traps']) > 1)},
        'groups': groups, 'analyzed_rate': analyzed, 'top_tasks': top_tasks, 'by_domain': by_domain,
        'by_set': [by_set[k] for k in sorted(by_set)],
        'incomplete_entries': sum(1 for a in rows if not a['why_best']),
        'missing_key_phrase': sum(1 for a in rows if ('R4' in a['traps'] or 'R5' in a['traps']) and not a['key_phrase']),
    }


# -------------------------------------------------------------- module 6
MINUTES_WINDOW_DAYS = 7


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
        'gaps_days': list(cfg['set_review_gaps_days']),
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
                               'answers': [r['answer'] for r in rows],
                               'same_wrong_answer': rows[-1]['answer'] == rows[-2]['answer'] if known else None})
    outcomes = {'counts': counts, 'by_set': per_set, 'persistent': persistent[:20],
                'persistent_same_wrong_answer': sum(1 for p in persistent if p['same_wrong_answer']),
                'rule': 'dựa trên hai lượt gần nhất của mỗi câu; chỉ xét câu có từ 2 lượt trở lên'}
    if not any(counts.values()):
        outcomes.update(insufficient('chưa có câu nào được làm từ 2 lượt trở lên trong attempts.csv'))
    else:
        outcomes['status'] = 'ok'

    return {'status': 'ok', 'sets': sets_block, 'question_outcomes': outcomes}


# -------------------------------------------------------- quy tac dieu chinh
RULE_TEXT = {
    'R1': ('Domain yếu', 'Trong 3 ngày tới dành 50% thời gian luyện câu cho domain đó'),
    'R2': ('Task yếu', 'Học lại task + 20 câu chọn lọc; test lại sau 3 ngày'),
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

    # G1 - mo tu 16/12 den het 18/12: RI thap va khong tang (mock la bai test nen da nam trong RI)
    gates = blocks['overview']['gates']
    g1 = gates['G1']
    ri = blocks['overview']['ri']
    ri_delta = blocks['overview']['ri_delta_7d']
    g1_value = {'ri': ri.get('value'), 'ri_delta_7d': ri_delta}
    if g1['status'] == 'upcoming':
        add('G1', 'not_yet', g1_value, 'cổng mở sau %d ngày (%s)' % (g1['days_to_start'], g1['start']))
    elif g1['status'] == 'closed':
        add('G1', 'expired', g1_value, 'hạn đổi lịch miễn phí đã qua (%s)' % g1['end'])
    elif ri.get('value') is None:
        add('G1', 'insufficient_data', None, 'chưa đủ dữ liệu để tính RI')
    else:
        low = ri['value'] < rules['G1']['ri_pct']
        not_rising = ri_delta is None or ri_delta <= 0
        if low and not_rising:
            add('G1', 'triggered', g1_value,
                'RI %s%% (<%s%%) và %s' % (num(ri['value']), rules['G1']['ri_pct'],
                                          'chưa có mốc so sánh' if ri_delta is None else 'không tăng (%+.1f)' % ri_delta),
                days_to_deadline=g1['days_to_deadline'])
        else:
            add('G1', 'clear', g1_value)

    # G2 - tu 06/01 den han khoa lich: RI duoi nguong vang hoac co domain duoi san
    g2 = gates['G2']
    lock_days = gates['days_to_lock_deadline']
    floor = rules['G2']['domain_pct']
    ri_dom = ri['by_domain']
    low_domains = [d for d in DOMAINS if ri_dom[d]['n'] >= min_n and ri_dom[d]['pct'] < floor]
    ri_low = ri.get('value') is not None and ri['value'] < rules['ri_yellow_min']
    g2_value = {'ri': ri.get('value'), 'ri_below_yellow': ri_low, 'domains_below_floor': low_domains}
    if g2['status'] == 'upcoming':
        add('G2', 'not_yet', g2_value, 'cổng mở sau %d ngày (%s)' % (g2['days_to'], g2['date']))
    elif lock_days < 0:
        add('G2', 'expired', g2_value, 'đã quá hạn khóa lịch thi (%s)' % cfg['lock_deadline'])
    elif ri.get('value') is None and not low_domains:
        add('G2', 'insufficient_data', None, 'chưa đủ câu lẻ để xét')
    elif ri_low or low_domains:
        why = []
        if ri_low:
            why.append('RI %s%% dưới ngưỡng vàng %s%%' % (num(ri['value']), rules['ri_yellow_min']))
        if low_domains:
            why.append('domain dưới %s%%: %s' % (floor, ', '.join(DOMAIN_LABEL[d] for d in low_domains)))
        add('G2', 'triggered', g2_value, '; '.join(why), days_to_lock_deadline=lock_days)
    else:
        add('G2', 'clear', g2_value)
    return checks


# ------------------------------------------------------------------- ROADMAP
def todo_key(*parts):
    """Khoa on dinh cua mot viec trong to-do: `plan:2026-11-23`, `review:domain-process:2`. Ky tu la duoc ma hoa %XX de khoa
    luon an toan khi nam trong chu thich HTML `<!--todo:...-->` o dashboard.md."""
    return re.sub(r'[^A-Za-z0-9_.:-]', lambda m: '%%%02X' % ord(m.group()), ':'.join(str(p) for p in parts))


def build_todo(data):
    """To-do ROADMAP theo TUAN: viec cua tuan hien tai (tuan trong plan.csv, tu thu 7 den thu 6; xem build_timeline) gom
    muc tieu (milestone) cua tuan va cac lan lam lai de den han den het tuan. Muc tieu cua cac tuan truoc ma chua tich va
    lich lam lai de qua han la viec QUA HAN (kem so ngay tre). Tag qua han do build_report them vao `tags_overdue`.
    Xong = anh da tich (khoa trong data.todo_done) HOAC dong review_schedule da la `done` (do lenh review/import ghi)."""
    today = data.today
    weeks = build_timeline(data.plan, data.cfg, today)['weeks']
    cur = next((w for w in weeks if w['start'] <= iso(today) <= w['end']), None)
    last = to_date(cur['end']) if cur else today
    minutes = dict((s['set_id'], to_int(s.get('minutes'))) for s in data.sets)
    items = []
    for w in weeks:
        if w['start'] > iso(today) or not w['milestone']:
            continue
        key = todo_key('week', w['start'])
        done = key in data.todo_done
        ended = w['end'] < iso(today)
        if ended and done:
            continue
        items.append({'key': key, 'kind': 'week', 'date': w['end'], 'week': w['week'], 'start': w['start'], 'end': w['end'],
                      'day_from': w['day_from'], 'day_to': w['day_to'], 'phase': w['phases'][-1],
                      'text': w['milestone'], 'done': done})
    for s in data.schedule:
        if s['due'] is None or s['round'] is None or s['status'] not in ('pending', 'done') or s['due'] > last:
            continue
        key = todo_key('review', s['set'], s['round'])
        done = s['status'] == 'done' or key in data.todo_done
        if s['due'] < today and done:
            continue
        items.append({'key': key, 'kind': 'review', 'date': iso(s['due']),
                      'text': 'Làm lại đề %s lượt %d' % (s['set'], s['round']), 'minutes': minutes.get(s['set']),
                      'set_id': s['set'], 'round': s['round'], 'done': done})
    for it in items:
        d = to_date(it['date'])
        it['overdue'] = d < today and not it['done']
        it['days_late'] = (today - d).days if it['overdue'] else 0
    items.sort(key=lambda it: (it['date'], 0 if it['kind'] == 'week' else 1, it['key']))
    return {'from': cur['start'] if cur else iso(today), 'to': cur['end'] if cur else iso(today),
            'days': ((to_date(cur['end']) - to_date(cur['start'])).days + 1) if cur else 0,
            'week': ({'week': cur['week'], 'day_from': cur['day_from'], 'day_to': cur['day_to'], 'phases': cur['phases']}
                     if cur else None),
            'items': items,
            'open': sum(1 for it in items if not it['done']),
            'overdue': sum(1 for it in items if it['overdue']),
            'done': sum(1 for it in items if it['done']),
            'tags_overdue': []}


def build_timeline(plan, cfg, today):
    """Timeline toan bo plan.csv: tung ngay (kem mốc: Mock k, G1, G2, du phong, han khoa lich) va tung tuan.
    Tuan = khoi 7 ngay tinh tu ngay dau plan.csv; ngay le o cuoi (57 = 8 x 7 + 1) gop vao tuan cuoi.
    Moi tuan co mot milestone (cot `milestone` o ngay dau tuan); chi doc plan.csv va config, khong tinh so moi."""
    n_weeks = max(1, len(plan) // 7)
    lock = to_date(cfg['lock_deadline'])
    mock_no, days = 0, []
    for r in plan:
        marks = []
        if r['checkpoint'] == 'mock':
            mock_no += 1
            marks.append('Mock %d' % mock_no)
        elif r['checkpoint']:
            marks.append(r['checkpoint'])
        if r['is_buffer']:
            marks.append('dự phòng')
        if r['date'] == lock:
            marks.append('hạn khóa lịch thi')
        days.append({'date': iso(r['date']), 'day_no': r['day_no'], 'phase': r['phase'], 'week': min((r['day_no'] - 1) // 7, n_weeks - 1) + 1,
                     'milestone': r['milestone'] or None, 'marks': marks,
                     'status': 'past' if r['date'] < today else ('today' if r['date'] == today else 'future')})
    weeks = []
    for w in range(1, n_weeks + 1):
        rows = [d for d in days if d['week'] == w]
        if not rows:
            continue
        status = 'done' if rows[-1]['date'] < iso(today) else ('current' if rows[0]['date'] <= iso(today) else 'upcoming')
        phases = []
        for d in rows:
            if d['phase'] not in phases:
                phases.append(d['phase'])
        weeks.append({'week': w, 'start': rows[0]['date'], 'end': rows[-1]['date'], 'day_from': rows[0]['day_no'],
                      'day_to': rows[-1]['day_no'], 'status': status, 'phases': phases,
                      'milestone': next((d['milestone'] for d in rows if d['milestone']), None),
                      'marks': [{'date': d['date'], 'mark': m} for d in rows for m in d['marks']]})
    return {'weeks': weeks, 'days': days, 'after_plan': {'rest_day': cfg['rest_day'], 'exam_date': cfg['exam_date']}}


def goal_phase(phases):
    """Giai doan THEO TIEU CHI: giai doan dau tien con tieu chi chua dat (khong phu thuoc ngay); het tieu chi thi la giai doan cuoi."""
    for ph in phases:
        g = ph.get('goals')
        if g and g['all_met'] is False:
            return {'phase': ph['phase'], 'code': ph['code'], 'met': g['met'], 'total': g['total'],
                    'missing': [x['text'] for x in g['goals'] if not x['met']]}
    last = phases[-1]
    return {'phase': last['phase'], 'code': last['code'], 'met': (last.get('goals') or {}).get('met', 0),
            'total': (last.get('goals') or {}).get('total', 0), 'missing': []}


def phase_code(name):
    m = re.match(r'(P\d+)', name or '')
    return m.group(1) if m else None


def build_phase_goals(data, inp, heat):
    """Tieu chi hoan thanh tung giai doan (config.json `phase_goals`): {ma giai doan: {goals, met, total, all_met}}.
    Giai doan khong co tieu chi (P6) co all_met = None. Chi dem so tu du lieu, khong ket luan thay anh.
    Quy uoc: 'bai test full' = bai co so cau >= exam_questions; 'lan hoc' cua mot tag = 1 (hoc lan dau: dong `learned = 1` trong tag_reviews.csv,
    tuc da o hop 1) + so dong tag_reviews.csv cua tag do; 'on tag' = tag co tu 1 lan hoc tro len (trang thai on bat dau tu hop 1);
    'tag den lan thu 2' = tag co tu 2 lan hoc tro len (da hoc + it nhat 1 lan on). Viec hoc het 45 tag o P4 tinh rieng."""
    cfg = data.cfg
    cfgs = cfg.get('phase_goals') or {}
    target = cfg['question_target']['min']
    out = {}

    def goal(key, text, have, need, **extra):
        g = {'key': key, 'text': text, 'have': have, 'need': need, 'met': have is not None and have >= need}
        g.update(extra)
        return g

    def pack(code, goals):
        out[code] = {'goals': goals, 'met': sum(1 for g in goals if g['met']), 'total': len(goals),
                     'all_met': (all(g['met'] for g in goals) if goals else None)}

    set_ids = [s['set_id'] for s in data.sets]
    exam_q = cfg['exam_questions']
    full_ids = set(s['set_id'] for s in data.sets if (to_int(s.get('n_questions')) or 0) >= exam_q)
    full_done = len(set(x['set'] for x in data.sessions if x['set'] in full_ids and x['round'] == 1))
    retaken = set(x['set'] for x in data.sessions if x['round'] >= 2)
    for a in data.attempts:
        if (a['round'] or 0) >= 2:
            sid = set_of_ref(a['ref'], set_ids)
            if sid:
                retaken.add(sid)
    reviews = {}
    for r in inp.get('tag_reviews', []):
        if r.get('tag_id') and to_date(r.get('date') or '') is not None and pmp_tags.is_review_row(r):   # dong hoc lan 1 (grade trong) khong tinh
            reviews[r['tag_id']] = reviews.get(r['tag_id'], 0) + 1
    tags = inp.get('tags', [])
    rounds = {}                                       # {tag_id: so lan hoc} = 1 (hoc lan dau) + so lan on
    for tg in tags:
        if tg.get('learned') == '1':
            rounds[tg['tag_id']] = 1
    for tid, n in reviews.items():
        rounds[tid] = rounds.get(tid, 0) + n
    tags_total = len(tags)
    tags_learned = sum(1 for t in tags if t.get('learned') == '1')
    done_q = len(data.first)

    c = cfgs.get('P1')
    if c:
        pack('P1', [
            goal('full_tests', 'Làm ít nhất %d bài test full (%d câu)' % (c['full_tests'], exam_q), full_done, c['full_tests']),
            goal('sets_retaken', 'Làm lại ít nhất %d bài test (bất kỳ) lần 2' % c['sets_retaken'], len(retaken), c['sets_retaken']),
            goal('tags_reviewed', 'Ôn ít nhất %d tag kiến thức' % c['tags_reviewed'], len(rounds), c['tags_reviewed']),
            goal('tags_reviewed_twice', 'Ôn ít nhất %d tag đến lần thứ 2' % c['tags_reviewed_twice'],
                 sum(1 for n in rounds.values() if n >= 2), c['tags_reviewed_twice'])])
    c = cfgs.get('P2')
    if c:
        goals = []
        if heat.get('status') == 'ok':
            total, enough = len(heat['tasks']), heat['measured_tasks']
        else:
            total, enough = len(data.tasks), 0
        if c.get('heatmap_all_tasks'):
            goals.append(goal('heatmap_all_tasks', 'Heatmap đủ dữ liệu ở cả %d task (mỗi task từ %d câu)' % (total, cfg['min_n_per_task']),
                              enough, total, missing=list(heat.get('unmeasured_tasks') or [])))
        if c.get('top_wrong_tags_reviewed'):
            n = c['top_wrong_tags_reviewed']
            acc = pmp_tags.tag_accuracy(tags, inp.get('questions', []), inp['attempts'])
            top = sorted((t for t in acc if acc[t]['wrong'] > 0), key=lambda t: (-acc[t]['wrong'], t))[:n]
            kw = dict((t['tag_id'], t['keyword']) for t in tags)
            reviewed = [t for t in top if rounds.get(t)]
            goals.append(goal('top_wrong_tags_reviewed', 'Ôn %d tag có nhiều câu sai nhất' % n, len(reviewed), n,
                              missing=[kw[t] for t in top if not rounds.get(t)]))
        pack('P2', goals)
    c = cfgs.get('P3')
    if c:
        need = int(round(target * c['questions_pct_of_target'] / 100.0))
        pack('P3', [goal('questions', 'Làm ít nhất %d câu hỏi lượt đầu (%d%% mục tiêu %d câu)' % (need, c['questions_pct_of_target'], target),
                         done_q, need)])
    c = cfgs.get('P4')
    if c:
        goals = []
        if c.get('heatmap_tasks_ok'):
            ok = sum(1 for t in heat.get('tasks', []) if t['status'] == 'ok')
            goals.append(goal('heatmap_tasks_ok', 'Ít nhất %d task heatmap đạt mức chấp nhận được (từ %s%%)' % (
                c['heatmap_tasks_ok'], cfg['rules']['task_red_pct']), ok, c['heatmap_tasks_ok']))
        if c.get('all_tags_learned'):
            goals.append(goal('all_tags_learned', 'Học qua lần 1 tất cả %d tag kiến thức' % tags_total, tags_learned, tags_total or 1))
        pack('P4', goals)
    c = cfgs.get('P5')
    if c:
        need = int(round(target * c['questions_pct_of_target'] / 100.0))
        pack('P5', [goal('questions', 'Đạt %d%% mục tiêu câu hỏi (%d câu lượt đầu)' % (c['questions_pct_of_target'], need), done_q, need)])
    out['P6'] = {'goals': [], 'met': 0, 'total': 0, 'all_met': None}
    return out


def build_roadmap(data, blocks, priorities, checks, suggestion=None, goals=None):
    # Lo trinh 57 ngay (plan.csv) doi chieu voi so lieu hien tai: giai doan nao dang chay, cot moc sap toi,
    # viec den han hom nay. Chi tinh so tu du lieu; goi y bang loi do tac vu dinh ky (Claude) viet vao out/suggestion.md.
    cfg, today = data.cfg, data.today
    plan = data.plan
    if not plan:
        return insufficient('plan.csv chưa có dòng nào')
    goal = cfg['question_target']['min']
    planned_total = sum(1 for r in plan if not r['is_buffer'])
    start_day = to_date(cfg['study_start'])
    yesterday = today - timedelta(days=1)

    order, by_phase = [], {}
    for r in plan:
        if r['phase'] not in by_phase:
            by_phase[r['phase']] = []
            order.append(r['phase'])
        by_phase[r['phase']].append(r)
    phases, current = [], None
    for name in order:
        rows = by_phase[name]
        start, end = rows[0]['date'], rows[-1]['date']
        status = 'done' if end < today else ('current' if start <= today else 'upcoming')
        if status == 'current':
            current = name
        planned_days = sum(1 for r in rows if not r['is_buffer'])
        to_date_days = sum(1 for r in rows if not r['is_buffer'] and r['date'] <= yesterday)
        phases.append({
            'phase': name, 'code': phase_code(name), 'goals': (goals or {}).get(phase_code(name)),
            'status': status, 'start': iso(start), 'end': iso(end), 'days': len(rows),
            'day_from': rows[0]['day_no'], 'day_to': rows[-1]['day_no'], 'study_days': planned_days,
            'buffer_days': sum(1 for r in rows if r['is_buffer']),
            'checkpoints': [{'date': iso(r['date']), 'checkpoint': r['checkpoint']} for r in rows if r['checkpoint']],
            'questions': {'done': sum(1 for a in data.first if start <= a['date'] <= end),
                          'expected': int(round(goal * planned_days / float(planned_total))) if planned_total else None,
                          'expected_to_date': (int(round(goal * min(to_date_days, planned_days) / float(planned_total)))
                                               if planned_total else None)}})

    # cot moc phia truoc
    mocks = [r for r in plan if r['checkpoint'] == 'mock']
    ms = []

    def mark(d, kind, label):
        if d >= today:
            ms.append({'date': iso(d), 'kind': kind, 'label': label, 'days_to': (d - today).days})

    for k, r in enumerate(mocks, 1):
        mark(r['date'], 'mock', 'Mock %d' % k)
    g1s, g1e = to_date(cfg['checkpoints']['G1']['start']), to_date(cfg['checkpoints']['G1']['end'])
    if g1e >= today:
        mark(max(g1s, today), 'gate', 'G1: cổng Go/No-go, đổi lịch miễn phí đến hết %s' % g1e.strftime('%d/%m/%Y'))
    mark(to_date(cfg['checkpoints']['G2']['date']), 'gate', 'G2: cổng Go/No-go, đổi lịch US$%s' % cfg['reschedule_fee_usd'])
    mark(to_date(cfg['lock_deadline']), 'lock', 'Hạn khóa lịch thi')
    for r in plan:
        if r['is_buffer']:
            mark(r['date'], 'buffer', 'Ngày dự phòng')
    mark(to_date(cfg['exam_date']), 'exam', 'Ngày thi')
    ms.sort(key=lambda m: (m['date'], m['kind']))

    plan_today = data.plan_by_date.get(today)
    today_block = None
    if plan_today:
        today_block = {'date': iso(today), 'day_no': plan_today['day_no'], 'phase': plan_today['phase'],
                       'milestone': plan_today['milestone'] or None,
                       'checkpoint': plan_today['checkpoint'] or None, 'is_buffer': plan_today['is_buffer']}
    next_days = [{'date': iso(r['date']), 'day_no': r['day_no'],
                  'milestone': r['milestone'] or None, 'checkpoint': r['checkpoint'] or None, 'is_buffer': r['is_buffer']}
                 for r in plan if r['date'] > today][:3]

    sets = blocks['review_queue']['sets']
    reviews = {'sets_due': sets.get('due', []), 'sets_overdue': sets.get('overdue', [])}

    q = blocks['progress']['questions']
    pre = sum(1 for a in data.first if a['date'] < start_day)
    sug = None
    if suggestion:
        sug = dict(suggestion, fresh=(suggestion.get('date') == iso(today)))
    return {
        'status': 'ok', 'as_of': iso(today), 'day_no': plan_today['day_no'] if plan_today else None,
        'total_days': len(plan), 'current_phase': current, 'phases': phases, 'goal_phase': goal_phase(phases), 'milestones': ms,
        'todo': build_todo(data), 'timeline': build_timeline(plan, cfg, today),
        'today': today_block, 'next_days': next_days, 'reviews_due': reviews,
        'questions': {'done': q.get('done'), 'goal': goal, 'expected_by_yesterday': q.get('expected_by_yesterday'),
                      'pace_ratio': q.get('pace_ratio'), 'before_study_start': pre},
        'focus_now': [dict((k, x[k]) for k in ('task_code', 'title', 'pct', 'n')) for x in priorities[:3]],
        'rules_triggered': [c['code'] for c in checks if c['status'] == 'triggered'],
        'suggestion': sug,
    }


# ----------------------------------------------------------------- tong hop
def build_report(inp):
    data = Data(inp)
    heat, priorities = build_heatmap(data)
    tables = inp.get('table_status', {})
    blocks = {
        'overview': build_overview(data),
        'progress': build_progress(data),
        'heatmap': heat,
        'errors': build_errors(data),
        'review_queue': build_review_queue(data),
    }
    tag_review = pmp_tags.build_block(inp.get('tags', []), inp.get('tag_reviews', []), inp.get('questions', []),
                                      inp['attempts'], inp['cfg'], data.today)
    checks = build_rules(data, blocks)
    goals = build_phase_goals(data, inp, heat)
    roadmap = build_roadmap(data, blocks, priorities, checks, inp.get('suggestion'), goals)
    if roadmap.get('status') == 'ok' and tag_review.get('status') == 'ok':
        roadmap['todo']['tags_overdue'] = tag_review.get('overdue_items', [])
    return {
        'generated_at': inp['generated_at'],
        'today': iso(data.today),
        'data_status': {
            'tables': tables,
            'invalid_rows': dict((k, v) for k, v in data.invalid.items() if v),
            'attempts_unknown_task_code': data.unknown_task_rows,
            'attempts_domain_only': data.domain_only_rows,
            'rule': 'chỉ tính lượt làm đầu (first_attempt = 1) vào RI và heatmap',
        },
        'overview': blocks['overview'],
        'progress': blocks['progress'],
        'heatmap': heat,
        'priorities': priorities,
        'errors': blocks['errors'],
        'review_queue': blocks['review_queue'],
        'tag_review': tag_review,
        'roadmap': roadmap,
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
    o, p, h, e = rep['overview'], rep['progress'], rep['heatmap'], rep['errors']
    L = []
    day = 'D%d, %s' % (o['day_no'], o['phase']) if o['day_no'] else 'ngoài lịch ôn'
    L.append('PMP report %s: còn %d ngày đến kỳ thi %s (%s)' % (vn(o['today']), o['days_left'], vn(o['exam_date']), day))

    ri = o['ri']
    if ri.get('value') is None:
        L.append('[1 Tổng quan] RI: chưa đủ dữ liệu (%s)' % ri.get('reason'))
    else:
        delta = '' if o['ri_delta_7d'] is None else ', %s%s điểm so với 7 ngày trước' % (
            '+' if o['ri_delta_7d'] >= 0 else '', num(o['ri_delta_7d']))
        light = {'green': 'xanh', 'yellow': 'vàng', 'red': 'đỏ'}[ri['band']]
        L.append('[1 Tổng quan] RI %s%% (đèn %s, trên %d câu lượt đầu%s)' % (num(ri['value']), light, ri['n'], delta))
    if o['domain_below_warn']:
        L.append('  Domain dưới %s%%: %s' % (o['domain_warn_pct'], ', '.join(DOMAIN_LABEL[d] for d in o['domain_below_warn'])))
    g1, g2 = o['gates']['G1'], o['gates']['G2']
    if g1['status'] == 'upcoming':
        L.append('  Cổng G1 mở sau %d ngày (%s đến %s, đổi lịch miễn phí đến hết %s)' % (
            g1['days_to_start'], vn(g1['start']), vn(g1['end']), vn(g1['free_reschedule_until'])))
    elif g1['status'] == 'open':
        L.append('  Cổng G1 ĐANG MỞ: còn %d ngày đến hạn đổi lịch miễn phí (%s)' % (g1['days_to_deadline'], vn(g1['end'])))
    if g2['status'] == 'upcoming':
        L.append('  Cổng G2 sau %d ngày (%s)' % (g2['days_to'], vn(g2['date'])))

    q = p['questions']
    if q.get('status') == 'ok':
        tg = q['target']
        L.append('[2 Tiến độ] Câu hỏi lượt đầu %d / mục tiêu %s (nên đạt %s)' % (
            q['done'], str(tg['min']) if tg['min'] == tg['max'] else '%d-%d' % (tg['min'], tg['max']),
            num(q['expected_by_yesterday'], 0)))
    else:
        L.append('[2 Tiến độ] Câu hỏi: chưa có dữ liệu (%s)' % q['reason'])
    td = p['today']
    if td['milestone']:
        L.append('  Hôm nay: mốc %s%s' % (td['milestone'], ' [%s]' % td['checkpoint'] if td['checkpoint'] else ''))

    if h['status'] != 'ok':
        L.append('[3 Heatmap] chưa đủ dữ liệu (%s)' % h['reason'])
    else:
        L.append('[3 Heatmap] %d/%d task đủ dữ liệu' % (h['measured_tasks'], len(h['tasks'])))
        for x in rep['priorities'][:3]:
            L.append('  Ưu tiên %d: %s %s, %s%% (%d câu, mất khoảng %s điểm)' % (
                x['rank'], x['task_code'], x['title'], num(x['pct']), x['n'], num(x['expected_loss_pts'], 2)))

    if e['status'] != 'ok':
        L.append('[4 Nguyên nhân sai] %s' % e['reason'])
    else:
        top = e['by_cause'][0]
        g = e['groups']
        L.append('[4 Nguyên nhân sai] %d lượt sai đã phân loại (trên %d lượt sai); nhiều nhất: %s %s (%s%%)' % (
            e['total'], e['wrong_total'], top['code'], top['label'], num(top['pct'])))
        L.append('  Hiểu đề (R1+R2) %s%% · Kiến thức (R3) %s%% · Từ khóa (R4+R5) %s%%' % (
            num(g['comprehension']['pct']), num(g['knowledge']['pct']), num(g['keyword']['pct'])))
        if e['incomplete_entries']:
            L.append('  %d lượt sai chưa có why_best (dòng "Câu hỏi thực chất là gì?")' % e['incomplete_entries'])

    rq = rep['review_queue']
    parts = []
    sb = rq['sets']
    if sb['status'] == 'ok':
        parts.append('đề: %d đến hạn, %d quá hạn%s' % (
            len(sb['due']), len(sb['overdue']),
            ' (quá hạn lâu: %s)' % ', '.join(sb['overdue_warn']) if sb['overdue_warn'] else ''))
        if sb['not_started']:
            parts.append('chưa bắt đầu: %s' % ', '.join(sb['not_started']))
    oc = rq['question_outcomes']
    if oc.get('status') == 'ok':
        parts.append('câu sai dai dẳng %d, quên lại %d' % (oc['counts']['persistent'], oc['counts']['regressed']))
    L.append('[5 Ôn tập ngắt quãng] ' + ('; '.join(parts) if parts else 'chưa có đề hay câu làm lại nào'))
    for x in sb.get('items', []):
        if x['status'] == 'active' and x['next']:
            L.append('  %s: lượt %d đến hạn %s%s' % (
                x['set_id'], x['next']['round'], vn(x['next']['due_date']),
                ' (trễ %d ngày)' % x['overdue_days'] if x['overdue_days'] else ''))

    rm = rep['roadmap']
    if rm.get('status') == 'ok':
        cur = [x for x in rm['phases'] if x['status'] == 'current']
        head = 'giai đoạn %s (D%s-D%s)' % (cur[0]['phase'], cur[0]['day_from'], cur[0]['day_to']) if cur else 'ngoài các giai đoạn'
        L.append('[6 ROADMAP] %s' % head)
        gp = rm.get('goal_phase')
        if gp:
            L.append('  Theo tiêu chí hoàn thành: %s (đạt %d/%d)%s' % (
                gp['phase'], gp['met'], gp['total'], ('; còn thiếu: ' + '; '.join(gp['missing'])) if gp['missing'] else ''))
        td = rm['todo']
        L.append('  To-do tuần hiện tại (%s đến %s): %d việc chưa xong, %d quá hạn, %d đã xong; %d tag quá hạn ôn' % (
            vn(td['from']), vn(td['to']), td['open'], td['overdue'], td['done'], len(td['tags_overdue'])))
        for m in rm['milestones'][:3]:
            L.append('  %s: %s (còn %d ngày)' % (vn(m['date']), m['label'], m['days_to']))
        sg = rm.get('suggestion')
        L.append('  Gợi ý hôm nay: %s' % ('đã có (out/suggestion.md)' if sg and sg['fresh'] else 'chưa có'))

    tg = rep['tag_review']
    if tg['status'] != 'ok':
        L.append('[7 Ôn kiến thức theo tag] chưa có dữ liệu (%s)' % tg['reason'])
    else:
        L.append('[7 Ôn kiến thức theo tag] %d/%d tag đã học; %d đến hạn ôn (%d quá hạn); ôn %d lần trong 7 ngày qua' % (
            tg['learned'], tg['total'], tg['due'], tg['overdue'], tg['reviews_7d']))
        if tg['queue']:
            L.append('  Ôn hôm nay: %s%s' % (', '.join(x['tag_id'] for x in tg['queue']),
                                              ' (còn %d tag chưa hiện)' % tg['queue_hidden'] if tg['queue_hidden'] else ''))
        if tg['to_learn']:
            L.append('  Nên học trước (hay sai): %s' % ', '.join(
                '%s (sai %d/%d)' % (x['tag_id'], x['questions_wrong'], x['questions_n']) for x in tg['to_learn']))
        if tg['forgetful']:
            L.append('  Hay quên (quên ≥2 lần, nên học lại bài): %s' % ', '.join(x['tag_id'] for x in tg['forgetful']))

    trig = rep['triggered_rules']
    if trig:
        L.append('Quy tắc kích hoạt (đề xuất, chờ anh duyệt):')
        for r in trig:
            L.append('  %s %s: %s -> %s' % (r['code'], r['title'], r['detail'], r['action']))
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
