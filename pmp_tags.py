"""pmp_tags.py - on tap ngat quang KIEN THUC theo tag, DATABASE.md muc 4.18-4.19.

Ham thuan tuy, khong doc/ghi file. Duoc pmp.py dung cho lenh `tags`.

Mo hinh: moi tag hoc len(gaps) + 1 lan (`tag_review_gaps_days` = [7, 14] -> 3 lan). Lan 1 la ngay bat ky; lan 2 cach lan 1
it nhat 7 ngay; lan 3 cach lan 2 it nhat 14 ngay (tinh tu ngay on THAT cua lan truoc, khong qua ngay chot on). Du 3 lan thi
het lich. Cham 0 (quen) / 1 (mo ho) / 2 (nho chac) chi de theo doi, KHONG doi lich; muon on lan 4 thi anh tu on.
Luu tru (DATABASE.md muc 4.18-4.19): tags.csv chi la danh muc; tag_reviews.csv la NHAT KY, moi dong mot lan hoc/on, co
`learned`, `date` (ngay hoc/on cua chinh dong do), `grade` (trong o dong hoc lan 1), `next_date` (han on ke tiep sau lan do,
trong khi het lich).
Ngay hoc lan 1 (`learned_date`) KHONG co cot rieng: la `date` cua dong hoc lan 1 (grade trong).
So lan da hoc, so lan quen van TINH LAI tu nhat ky; ngay den han lay tu `next_date` cua dong moi nhat cua tag (thieu thi tinh lai).
"""
from datetime import date, timedelta

DEFAULT_GAPS = [7, 14]
DEFAULT_DAILY_MAX = 10

AGAIN, HARD, GOOD = 0, 1, 2
GRADES = (AGAIN, HARD, GOOD)
GRADE_LABELS = {AGAIN: 'quên', HARD: 'mơ hồ', GOOD: 'nhớ chắc'}


def _clamp(due, cutoff):
    return min(due, cutoff) if cutoff else due


def tag_state(learned_date, reviews, gaps, cutoff=None):
    """Trang thai hien tai cua mot tag da hoc.

    learned_date : date hoc xong lan dau
    reviews      : list (date, grade) cua tag nay, bat ky thu tu
    gaps         : so ngay toi thieu giua cac lan, vi du [7, 14]
    cutoff       : date chot on (khong dat han sau ngay nay); None = khong chot
    Tra ve dict: times (so lan da hoc, tinh ca lan 1), last, last_grade, due (None khi het lich), n_reviews, lapses,
    finished (du len(gaps) + 1 lan, hoac da on den/qua cutoff).
    """
    ordered = sorted(reviews, key=lambda r: r[0])
    times = 1 + len(ordered)
    last = ordered[-1][0] if ordered else learned_date
    due = None
    if times <= len(gaps) and not (cutoff and last >= cutoff):
        due = _clamp(last + timedelta(days=gaps[times - 1]), cutoff)
    return {'times': times, 'last': last, 'last_grade': ordered[-1][1] if ordered else None, 'due': due,
            'n_reviews': len(ordered), 'lapses': sum(1 for _, g in ordered if g == AGAIN), 'finished': due is None}


def tag_accuracy(tags, questions, attempts):
    """Do chinh xac luot dau theo tag, noi tag voi cau hoi qua cot `qtags` cua tags.csv.

    tags      : list dict tags.csv (can `tag_id`, `qtags` cach nhau `;`)
    questions : list dict questions.csv (can `question_ref`, `tags`)
    attempts  : list dict attempts.csv (can `question_ref`, `first_attempt`, `correct`)
    Tra ve {tag_id: {'n': so cau luot dau, 'wrong': so cau sai}}; tag khong co cau nao thi n = 0.
    """
    by_qtag = {}
    for t in tags:
        for q in (t.get('qtags') or '').split(';'):
            if q.strip():
                by_qtag.setdefault(q.strip(), []).append(t['tag_id'])
    refs = {}
    for q in questions:
        mapped = set()
        for name in (q.get('tags') or '').split(';'):
            mapped.update(by_qtag.get(name.strip(), []))
        if mapped:
            refs[q['question_ref']] = mapped
    out = dict((t['tag_id'], {'n': 0, 'wrong': 0}) for t in tags)
    for a in attempts:
        if a.get('first_attempt') != '1':
            continue
        for tid in refs.get(a['question_ref'], ()):
            out[tid]['n'] += 1
            if a.get('correct') == '0':
                out[tid]['wrong'] += 1
    return out


def due_queue(states, today, accuracy=None):
    """Tag den han (due <= today), thu tu on: qua han lau nhat truoc, roi tag co nhieu cau sai hon.

    states   : {tag_id: tag_state(...)} chi gom tag da hoc
    accuracy : ket qua tag_accuracy (tuy chon, dung de phan xu hoa)
    Tra ve list (tag_id, so_ngay_qua_han) da xep.
    """
    items = []
    for tid, s in states.items():
        if s['finished'] or s['due'] > today:
            continue
        items.append((tid, (today - s['due']).days))
    wrong = lambda tid: (accuracy or {}).get(tid, {}).get('wrong', 0)
    items.sort(key=lambda it: (-it[1], -wrong(it[0]), it[0]))
    return items


def learn_queue(tags, accuracy):
    """Tag chua hoc, xep theo so cau sai luot dau giam dan (hoc cai dang lam anh sai nhieu truoc)."""
    rest = [t['tag_id'] for t in tags if t.get('learned') != '1']
    rest.sort(key=lambda tid: (-accuracy.get(tid, {}).get('wrong', 0), tid))
    return rest


def wrong_attempts(tag, questions, attempts, first_only=False):
    """Cac luot lam SAI cua cac cau gan voi mot tag (noi `questions` va `attempts` qua `question_ref`).

    tag        : dict tags.csv (can `qtags`, cac ten cach nhau `;`)
    questions  : list dict questions.csv (can `question_ref`, `tags`, ...)
    attempts   : list dict attempts.csv
    first_only : True thi chi lay luot lam dau (`first_attempt = 1`)
    Tra ve (so cau co tag, list luot sai) ; moi luot sai la dict gom cac cot cua attempts va cua questions
    (set_id, q_no, correct_answer, domain, task_code), xep theo bai test, so cau, luot.
    """
    names = set(n.strip() for n in (tag.get('qtags') or '').split(';') if n.strip())
    by_ref = {}
    for q in questions:
        if names & set(n.strip() for n in (q.get('tags') or '').split(';')):
            by_ref[q['question_ref']] = q

    def num(v):
        try:
            return int(v)
        except (TypeError, ValueError):
            return 0

    rows = []
    for a in attempts:
        q = by_ref.get(a.get('question_ref'))
        if q is None or a.get('correct') != '0':
            continue
        if first_only and a.get('first_attempt') != '1':
            continue
        row = dict(a)
        row.update({'set_id': q.get('set_id', ''), 'q_no': q.get('q_no', ''), 'correct_answer': q.get('correct_answer', ''),
                    'domain': q.get('domain', ''), 'task_code': q.get('task_code', '')})
        rows.append(row)
    rows.sort(key=lambda r: (r['set_id'], num(r['q_no']), num(r.get('round')), r.get('date', '')))
    return len(by_ref), rows


def parse_grade(raw):
    """'0'/'1'/'2' hoac 'again'/'hard'/'good' -> int; ValueError neu khong hop le."""
    names = {'again': AGAIN, 'hard': HARD, 'good': GOOD}
    v = str(raw).strip().lower()
    if v in names:
        return names[v]
    try:
        g = int(v)
    except ValueError:
        g = None
    if g not in GRADES:
        raise ValueError('"%s" không hợp lệ; chấm 0 (quên), 1 (mơ hồ) hoặc 2 (nhớ chắc)' % raw)
    return g


def resolve_tag(tags, token):
    """Tim mot tag theo `tag_id` chinh xac, neu khong thi theo chuoi con (khong phan biet hoa thuong) cua tag_id
    hoac keyword. Tra ve dict tag; ValueError neu khong thay hoac mo ho."""
    tok = token.strip().lower()
    if not tok:
        raise ValueError('thiếu mã tag')
    for t in tags:
        if t['tag_id'].lower() == tok:
            return t
    hits = [t for t in tags if tok in t['tag_id'].lower() or tok in t['keyword'].lower()]
    if not hits:
        raise ValueError('không có tag nào khớp "%s" (xem `python pmp.py tags list`)' % token)
    if len(hits) > 1:
        raise ValueError('"%s" khớp nhiều tag: %s; gõ rõ hơn' % (token, ', '.join(t['tag_id'] for t in hits[:6])))
    return hits[0]


def heading(text):
    """Dong tieu de H1 dau tien cua file knowledge (dinh nghia ngan), bo dau # va **."""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith('# '):
            return s[2:].replace('**', '').strip()
    return ''


# ------------------------------------------------------------ tu du lieu tho
def settings(cfg):
    """(gaps, cutoff | None, daily_max) tu config.json."""
    cutoff = date.fromisoformat(cfg['review_cutoff_date']) if cfg.get('review_cutoff_date') else None
    return (cfg.get('tag_review_gaps_days', DEFAULT_GAPS), cutoff,
            int(cfg.get('tag_daily_max', DEFAULT_DAILY_MAX)))


def is_review_row(r):
    """Dong tag_reviews la mot LAN ON (co grade 0/1/2); dong hoc lan 1 co grade trong."""
    return (r.get('grade') or '').strip() in ('0', '1', '2')


def _iso(raw):
    try:
        return date.fromisoformat((raw or '').strip())
    except ValueError:
        return None


def join_learning(tags, reviews):
    """Danh muc tag (tags.csv) kem `learned`, `learned_date` suy ra tu nhat ky tag_reviews.csv.
    Tag co dong hoc lan 1 (`learned = 1`, grade trong) la da hoc; ngay hoc lan 1 la `date` som nhat hop le cua cac dong do
    (khong hop le thi giu chuoi goc de `tags check` bao loi). Tra ve list dict moi, khong sua dau vao."""
    first = {}
    for r in reviews:
        tid = r.get('tag_id')
        if not tid or r.get('learned') != '1' or is_review_row(r):
            continue
        raw = (r.get('date') or '').strip()
        cur = first.get(tid)
        if _iso(raw) is not None and (cur is None or _iso(cur) is None or _iso(raw) < _iso(cur)):
            first[tid] = raw
        elif tid not in first:
            first[tid] = raw
    out = []
    for t in tags:
        row = dict(t)
        row['learned'], row['learned_date'] = ('1', first[t['tag_id']]) if t['tag_id'] in first else ('0', '')
        out.append(row)
    return out


def restamp_next_dates(rows, gaps, cutoff):
    """Tinh lai `next_date` cho cac dong nhat ky CUA MOT TAG (sua tai cho): sau moi su kien (hoc lan 1, tung lan on theo
    thu tu ngay), han on ke tiep = han cua tag_state tinh den su kien do. Tra ve chinh `rows`."""
    learned = None
    for r in rows:                                          # ngay hoc lan 1 = date cua dong hoc lan 1
        d = _iso(r.get('date')) if not is_review_row(r) else None
        if d is not None and (learned is None or d < learned):
            learned = d
    if learned is None:
        return rows
    ordered = sorted(rows, key=lambda r: (_iso(r.get('date')) or date.max, 1 if is_review_row(r) else 0))
    done = []
    for r in ordered:
        if is_review_row(r) and _iso(r.get('date')) is not None:
            done.append((_iso(r['date']), int(r['grade'])))
        due = tag_state(learned, done, gaps, cutoff)['due']
        r['next_date'] = due.isoformat() if due else ''
    return rows


def states_from_rows(tags, reviews, gaps, cutoff):
    """{tag_id: tag_state} cho cac tag da hoc, tu danh muc tag (da kem learned/learned_date, xem join_learning) va nhat ky
    tag_reviews.csv (dict chuoi). Chi dong co grade la lan on; han on (`due`) lay tu `next_date` cua dong MOI NHAT cua tag
    neu hop le (thieu hoac hong thi tinh lai tu lich su). Tag da du lan ma dong moi nhat van co `next_date` (anh tu dat de on
    them) thi van den han theo ngay do. Dong loi bi bo qua; `pmp.py tags check` se bao."""
    by_tag, latest = {}, {}
    for r in reviews:
        tid, d = r.get('tag_id'), _iso(r.get('date'))
        if not tid or d is None:
            continue
        if is_review_row(r):
            by_tag.setdefault(tid, []).append((d, int(r['grade'])))
        if tid not in latest or (d, is_review_row(r)) >= latest[tid][0]:
            latest[tid] = ((d, is_review_row(r)), _iso(r.get('next_date')))
    out = {}
    for t in tags:
        if t.get('learned') != '1':
            continue
        learned = _iso(t.get('learned_date'))
        if learned is None:
            continue
        st = tag_state(learned, by_tag.get(t['tag_id'], []), gaps, cutoff)
        stored = latest.get(t['tag_id'], (None, None))[1]
        if stored is not None:
            st['due'], st['finished'] = stored, False
        out[t['tag_id']] = st
    return out


def build_block(tags, reviews, questions, attempts, cfg, today):
    """Khoi `tag_review` cua report.json (CLAUDE.md muc 8): tien do hoc, hang doi on hom nay, tag nen hoc truoc.
    Chua co tag nao -> {'status': 'insufficient_data', 'reason': ...}."""
    if not tags:
        return {'status': 'insufficient_data', 'reason': 'chưa có data/tags.csv hoặc file rỗng'}
    gaps, cutoff, daily_max = settings(cfg)
    states = states_from_rows(tags, reviews, gaps, cutoff)
    acc = tag_accuracy(tags, questions, attempts)
    by_id = dict((t['tag_id'], t) for t in tags)

    def item(tid, late=None):
        a = acc.get(tid, {'n': 0, 'wrong': 0})
        out = {'tag_id': tid, 'keyword': by_id[tid]['keyword'], 'file': by_id[tid]['file'],
               'questions_n': a['n'], 'questions_wrong': a['wrong']}
        s = states.get(tid)
        if s:
            out.update({'times': s['times'], 'due': s['due'].isoformat() if s['due'] else None, 'overdue_days': late,
                        'n_reviews': s['n_reviews'], 'lapses': s['lapses']})
        return out

    queue = due_queue(states, today, acc)
    by_times = dict((k, 0) for k in range(1, len(gaps) + 2))
    for s in states.values():
        by_times[min(s['times'], len(gaps) + 1)] += 1
    since = today - timedelta(days=7)
    reviewed = 0
    for r in reviews:
        try:
            if is_review_row(r) and since < date.fromisoformat(r['date']) <= today:
                reviewed += 1
        except (ValueError, KeyError):
            pass
    weak = sorted((tid for tid, s in states.items() if s['lapses'] >= 2), key=lambda t: (-states[t]['lapses'], t))
    return {
        'status': 'ok', 'total': len(tags), 'learned': len(states),
        'unlearned': sum(1 for t in tags if t.get('learned') != '1'),
        'due': len(queue), 'overdue': sum(1 for _, late in queue if late > 0),
        'daily_max': daily_max, 'gaps_days': list(gaps), 'by_times': by_times, 'reviews_7d': reviewed,
        'queue': [item(tid, late) for tid, late in queue[:daily_max]],
        'queue_hidden': max(0, len(queue) - daily_max),
        'overdue_items': [item(tid, late) for tid, late in queue if late > 0],
        'to_learn': [item(tid) for tid in learn_queue(tags, acc)[:5]],
        'forgetful': [item(tid) for tid in weak[:5]],
    }
