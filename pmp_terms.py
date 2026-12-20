"""pmp_terms.py - on THUAT NGU PMP theo Spaced Repetition (DATABASE.md muc 4.20-4.21; thiet ke goc: term-practice-design.md).

Ham thuan tuy, khong doc/ghi file. Duoc pmp.py dung cho lenh `terms`, tang trung gian DUY NHAT giua AI (hai Skill
pmp-terms-setup, pmp-terms-review) va hai file CSV:

    terms.csv         (tinh)  term_id, term, vietnamese, context        -- tu dien + ghi chu ca nhan cua anh
    term_reviews.csv  (dong)  term_id, stage, last_reviewed_at, next_review_at, results   -- mot dong moi term

Ba ham cua thiet ke ung voi ba lenh: bulk_add_terms -> `terms add` (plan_add), get_due_terms -> `terms due`
(due_terms), commit_review_result -> `terms commit` (apply_review).

Lich: moi term qua len(gaps) + 1 = 3 moc. `stage` la moc DANG CHO. Term moi: stage 1, den han ngay khi them. On xong
moc 1 -> stage 2, han sau it nhat gaps[0] = 7 ngay; on xong moc 2 -> stage 3, han sau it nhat gaps[1] = 14 ngay
(tinh tu ngay on THAT, khong vuot review_cutoff_date). On xong moc 3 -> het lich (next_review_at trong).
Ket qua dat / chua dat (anh xac nhan) chi ghi vao `results` (vi du "1;0;1"), KHONG doi lich (anh chot 19/12/2026,
giong quy tac on tag). Con kem sau moc 3 thi anh tu quyet on them (--force).
"""
import re
import unicodedata
from datetime import date, timedelta

DEFAULT_GAPS = [7, 14]
DEFAULT_SESSION_MAX = 10
ID_MAX = 40
ID_RE = re.compile(r'^[a-z0-9][a-z0-9_-]*$')
RESULT_LABELS = {1: 'đạt', 0: 'chưa đạt'}


def settings(cfg):
    """(gaps, cutoff | None, session_max) tu config.json."""
    cutoff = date.fromisoformat(cfg['review_cutoff_date']) if cfg.get('review_cutoff_date') else None
    return (list(cfg.get('term_review_gaps_days', DEFAULT_GAPS)), cutoff,
            int(cfg.get('term_session_max', DEFAULT_SESSION_MAX)))


def max_stage(gaps):
    return len(gaps) + 1


# ------------------------------------------------------------------ them term
def normalize(term):
    """Khoa so trung: khong phan biet hoa thuong, gop khoang trang."""
    return re.sub(r'\s+', ' ', term or '').strip().casefold()


def one_line(text):
    return re.sub(r'\s+', ' ', text or '').strip()


def slugify(text):
    """'Servant Leadership' -> 'servant-leadership'; bo dau tieng Viet; toi da ID_MAX ky tu."""
    s = unicodedata.normalize('NFKD', (text or '').replace('đ', 'd').replace('Đ', 'D'))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return s[:ID_MAX].strip('-') or 'term'


def make_id(term, taken):
    base = slugify(term)
    if base not in taken:
        return base
    k = 2
    while '%s-%d' % (base, k) in taken:
        k += 1
    return '%s-%d' % (base, k)


def plan_add(terms, items, today):
    """Chuan bi them nhieu term moi cung luc (bulk_add_terms).

    terms : list dict terms.csv hien co
    items : list dict, moi dict co `term` (bat buoc), `vietnamese` (hoac `vi`), `context` (deu tuy chon)
    today : date them; dong theo doi moi co stage 1 va next_review_at = today (den han ngay)
    Tra ve (new_terms, new_reviews, skipped, errors):
      skipped : list (term, term_id da co) cho term trung (voi file hoac trong chinh lo nay), khong phai loi
      errors  : list chuoi "muc N: ..."; co loi thi CLI khong ghi gi (tat ca hoac khong gi)
    """
    taken = set(t['term_id'] for t in terms)
    seen = dict((normalize(t['term']), t['term_id']) for t in terms)
    new_terms, new_reviews, skipped, errors = [], [], [], []
    for i, it in enumerate(items, 1):
        if not isinstance(it, dict):
            errors.append('mục %d: cần một đối tượng có trường "term"' % i)
            continue
        unknown = set(it) - {'term', 'vietnamese', 'vi', 'context'}
        if unknown:
            errors.append('mục %d: trường lạ %s (chỉ nhận term, vietnamese, context)' % (i, ', '.join(sorted(unknown))))
            continue
        term = one_line(str(it.get('term') or ''))
        if not term:
            errors.append('mục %d: thiếu "term"' % i)
            continue
        key = normalize(term)
        if key in seen:
            skipped.append((term, seen[key]))
            continue
        tid = make_id(term, taken)
        taken.add(tid)
        seen[key] = tid
        context = str(it.get('context') or '').replace('\r\n', '\n').replace('\r', '\n').strip()
        new_terms.append({'term_id': tid, 'term': term,
                          'vietnamese': one_line(str(it.get('vietnamese') or it.get('vi') or '')), 'context': context})
        new_reviews.append({'term_id': tid, 'stage': '1', 'last_reviewed_at': '',
                            'next_review_at': today.isoformat(), 'results': ''})
    return new_terms, new_reviews, skipped, errors


def find_duplicate(terms, term, exclude_id=None):
    """term_id cua term khac co cung ten (so khong phan biet hoa thuong), hoac None."""
    key = normalize(term)
    for t in terms:
        if t['term_id'] != exclude_id and normalize(t['term']) == key:
            return t['term_id']
    return None


def resolve_term(terms, token):
    """Tim term theo `term_id` chinh xac, neu khong thi theo chuoi con (khong phan biet hoa thuong) cua term_id hoac
    term. ValueError neu khong thay hoac mo ho."""
    tok = (token or '').strip().lower()
    if not tok:
        raise ValueError('thiếu mã term')
    for t in terms:
        if t['term_id'].lower() == tok:
            return t
    hits = [t for t in terms if tok in t['term_id'].lower() or tok in t['term'].lower()]
    if not hits:
        raise ValueError('không có term nào khớp "%s" (xem `python pmp.py terms list`)' % token)
    if len(hits) > 1:
        raise ValueError('"%s" khớp nhiều term: %s; gõ rõ hơn' % (token, ', '.join(t['term_id'] for t in hits[:6])))
    return hits[0]


# ------------------------------------------------------------------ trang thai
def _date(raw, field):
    raw = (raw or '').strip()
    if not raw:
        return None
    try:
        return date.fromisoformat(raw)
    except ValueError:
        raise ValueError('%s "%s" không phải ngày YYYY-MM-DD' % (field, raw))


def parse_results(raw):
    """'1;0;1' -> [1, 0, 1]; ValueError neu co gia tri khac 0/1."""
    out = []
    for part in (raw or '').split(';'):
        part = part.strip()
        if not part:
            continue
        if part not in ('0', '1'):
            raise ValueError('results "%s" chỉ được gồm 1 (đạt) và 0 (chưa đạt), cách nhau ;' % raw)
        out.append(int(part))
    return out


def term_status(review, today, gaps=DEFAULT_GAPS):
    """Trang thai mot term tu dong term_reviews (None = chua co dong: coi nhu term moi, moc 1, den han).

    Tra ve dict: stage, last (date|None), next (date|None), results (list 0/1), new (chua on lan nao),
    finished (da on va het lich), due (bool), overdue_days (so ngay tre, 0 neu chua tre hoac chua den han).
    ValueError neu dong sai mau.
    """
    if review is None:
        return {'stage': 1, 'last': None, 'next': None, 'results': [], 'new': True, 'finished': False,
                'due': True, 'overdue_days': 0}
    raw_stage = (review.get('stage') or '').strip()
    if raw_stage not in [str(s) for s in range(1, max_stage(gaps) + 1)]:
        raise ValueError('stage "%s" phải là số từ 1 đến %d' % (raw_stage, max_stage(gaps)))
    last = _date(review.get('last_reviewed_at'), 'last_reviewed_at')
    nxt = _date(review.get('next_review_at'), 'next_review_at')
    results = parse_results(review.get('results'))
    new = last is None
    finished = not new and nxt is None
    due = not finished and (new or nxt <= today)
    overdue = (today - nxt).days if (due and nxt is not None and nxt < today) else 0
    return {'stage': int(raw_stage), 'last': last, 'next': nxt, 'results': results, 'new': new,
            'finished': finished, 'due': due, 'overdue_days': overdue}


def due_terms(terms, reviews, today, gaps=DEFAULT_GAPS):
    """Term den han hom nay (get_due_terms): next_review_at <= today hoac chua tung on.

    Tra ve (items, bad): items = list (term_dict, status) xep qua han lau nhat truoc, hoa thi theo thu tu trong
    terms.csv; bad = list (term_id, loi) cua dong term_reviews sai mau (bo qua, `terms check` bao chi tiet).
    """
    by_id = dict((r['term_id'], r) for r in reviews)
    items, bad = [], []
    for t in terms:
        try:
            st = term_status(by_id.get(t['term_id']), today, gaps)
        except ValueError as e:
            bad.append((t['term_id'], str(e)))
            continue
        if st['due']:
            items.append((t, st))
    items.sort(key=lambda it: -it[1]['overdue_days'])
    return items, bad


# ------------------------------------------------------------------ ghi ket qua
def apply_review(review, term_id, passed, d, gaps=DEFAULT_GAPS, cutoff=None):
    """Tinh dong term_reviews moi sau mot phien on da duoc anh xac nhan (commit_review_result).

    review : dong hien tai (None neu term chua co dong theo doi)
    passed : True/False; chi ghi vao `results`, KHONG doi lich
    d      : ngay on that
    Tra ve (row, info). info: old_stage, stage, next (date|None), finished, extra (term da het lich: lan on them do
    anh tu quyet), early_days (> 0 khi on truoc han), passed.
    ValueError neu dong cu sai mau hoac d truoc lan on gan nhat.
    """
    st = term_status(review, d, gaps)
    if st['last'] and d < st['last']:
        raise ValueError('ngày ôn %s trước lần ôn gần nhất %s' % (d.isoformat(), st['last'].isoformat()))
    results = st['results'] + [1 if passed else 0]
    early = (st['next'] - d).days if (not st['finished'] and st['next'] and d < st['next']) else 0
    stage, nxt = st['stage'], None
    if not st['finished']:
        if st['stage'] <= len(gaps) and not (cutoff and d >= cutoff):
            nxt = d + timedelta(days=gaps[st['stage'] - 1])
            if cutoff and nxt > cutoff:
                nxt = cutoff
        stage = min(st['stage'] + 1, max_stage(gaps))
    row = {'term_id': term_id, 'stage': str(stage), 'last_reviewed_at': d.isoformat(),
           'next_review_at': nxt.isoformat() if nxt else '', 'results': ';'.join(str(r) for r in results)}
    info = {'old_stage': st['stage'], 'stage': stage, 'next': nxt, 'finished': nxt is None,
            'extra': st['finished'], 'early_days': early, 'passed': bool(passed)}
    return row, info


# ------------------------------------------------------------------ kiem tra
def check(terms, reviews, today, gaps=DEFAULT_GAPS):
    """Kiem tra hai bang. Tra ve (errors, warnings), moi phan tu la mot chuoi."""
    errors, warnings = [], []
    ids, names = {}, {}
    for i, t in enumerate(terms, 2):
        tid = (t.get('term_id') or '').strip()
        if not ID_RE.match(tid):
            errors.append('terms.csv dòng %d: term_id "%s" chỉ gồm chữ thường, số, - và _' % (i, tid))
        if tid in ids:
            errors.append('terms.csv dòng %d: term_id "%s" trùng dòng %d' % (i, tid, ids[tid]))
        ids.setdefault(tid, i)
        key = normalize(t.get('term'))
        if not key:
            errors.append('terms.csv dòng %d: thiếu term' % i)
        elif key in names:
            warnings.append('terms.csv dòng %d: term "%s" trùng tên với dòng %d' % (i, t['term'], names[key]))
        names.setdefault(key, i)
        if not (t.get('vietnamese') or '').strip():
            warnings.append('terms.csv dòng %d: %s chưa có nghĩa tiếng Việt' % (i, tid))
    seen = {}
    for i, r in enumerate(reviews, 2):
        tid = (r.get('term_id') or '').strip()
        where = 'term_reviews.csv dòng %d (%s)' % (i, tid)
        if tid not in ids:
            errors.append('%s: không có term này trong terms.csv' % where)
        if tid in seen:
            errors.append('%s: trùng dòng %d (mỗi term chỉ một dòng)' % (where, seen[tid]))
        seen.setdefault(tid, i)
        try:
            st = term_status(r, today, gaps)
        except ValueError as e:
            errors.append('%s: %s' % (where, e))
            continue
        if st['new'] and st['results']:
            errors.append('%s: có results nhưng chưa có last_reviewed_at' % where)
        if st['last'] and st['next'] and st['next'] < st['last']:
            errors.append('%s: next_review_at trước last_reviewed_at' % where)
        if not st['finished'] and len(st['results']) != st['stage'] - 1:
            warnings.append('%s: stage %d nhưng đã ghi %d lần ôn (results); kỳ vọng %d'
                            % (where, st['stage'], len(st['results']), st['stage'] - 1))
    missing = [tid for tid in ids if tid not in seen]
    if missing:
        warnings.append('%d term chưa có dòng trong term_reviews.csv (coi như term mới, mốc 1; dòng được tạo khi '
                        'commit lần đầu): %s' % (len(missing), ', '.join(missing[:10])))
    return errors, warnings
