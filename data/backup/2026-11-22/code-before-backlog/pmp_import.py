"""pmp_import.py - chuyen ket qua tu nen tang luyen de thanh dong attempts.csv (DATABASE.md muc 4.4).

Ham thuan tuy: nhan du lieu da doc san, tra ve dong da chuan hoa va danh sach loi theo dong.
Khong doc/ghi file, khong import pmp.py. Hai nguon:

  convert_csv   file CSV xuat tu nen tang (cot tu nhan dang theo ten, hoac chi ro bang --map)
  answer_rows   mot bai test trong question-bank/ (ten thu muc = set_id): question.md (parse_question_file) +
                questions.csv (read_questions, check_bank) + file CSV tam q_no,answer (parse_answers_csv);
                dap an dung o questions.csv, dap an da chon o attempts.answer, Markdown chi giu noi dung

Nguyen tac: khong bia du lieu. Cau khong xac dinh duoc domain hoac task thi bao loi (khong doan);
moi gia tri la ket qua cua mot quy tac co ten, in ro trong thong bao loi.
"""
import hashlib
import re
import unicodedata
from datetime import date

DOMAINS = ('people', 'process', 'be')
CHANGED = ('none', 'r2w', 'w2r')
APPROACHES = ('predictive', 'agile', 'hybrid')
DOMAIN_PREFIX = {'people': 'PE', 'process': 'PR', 'be': 'BE'}


def norm_key(s):
    """Chuan hoa ten cot/nhan: bo dau, chu thuong, ky tu la thanh gach duoi."""
    s = str(s).replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')


# Ten cot (da chuan hoa) duoc nhan dang tu dong cho tung truong.
ALIASES = {
    'date': ['date', 'ngay', 'date_taken', 'attempt_date', 'completed', 'completed_at', 'completed_on', 'timestamp',
             'taken_on', 'date_completed'],
    'question_ref': ['question_ref', 'question_id', 'qid', 'question', 'question_number', 'question_no', 'ref',
                     'ma_cau', 'item_id', 'id'],
    'correct': ['correct', 'is_correct', 'iscorrect', 'result', 'outcome', 'answered_correctly', 'dung_sai', 'ket_qua',
                'graded', 'status'],
    'task_code': ['task_code', 'task', 'eco_task', 'task_id', 'task_name'],
    'domain': ['domain', 'eco_domain', 'domain_name', 'area', 'linh_vuc'],
    'approach': ['approach', 'methodology', 'method', 'delivery', 'delivery_approach'],
    'item_type': ['item_type', 'question_type', 'type', 'format', 'dang_cau'],
    'time_sec': ['time_sec', 'time', 'time_spent', 'time_taken', 'seconds', 'duration', 'thoi_gian'],
    'confidence': ['confidence', 'confidence_level', 'do_tu_tin'],
    'changed_answer': ['changed_answer', 'answer_changed', 'changed'],
    'recall_pre': ['recall_pre'],
    'round': ['round', 'attempt', 'attempt_no', 'attempt_number', 'luot'],
    'mock_id': ['mock_id', 'mock', 'exam_id'],
}
REQUIRED = ('correct',)
TRUE_WORDS = set(['1', 'true', 'yes', 'y', 'correct', 'right', 'dung', 'pass', 'passed', 't', 'ok'])
FALSE_WORDS = set(['0', 'false', 'no', 'n', 'incorrect', 'wrong', 'sai', 'fail', 'failed', 'f', 'missed'])


def detect_columns(headers, overrides=None):
    """headers: ten cot goc. overrides: {ten_cot_goc: truong}. Tra ve ({truong: ten_cot_goc}, [loi])."""
    by_norm = {}
    for h in headers:
        by_norm.setdefault(norm_key(h), h)
    colmap, errors = {}, []
    for header, field in (overrides or {}).items():
        real = by_norm.get(norm_key(header))
        if real is None:
            errors.append('--map: không có cột "%s" trong file (các cột: %s)' % (header, ', '.join(headers)))
        elif field not in ALIASES:
            errors.append('--map: "%s" không phải trường của attempts (%s)' % (field, ', '.join(sorted(ALIASES))))
        else:
            colmap[field] = real
    for field, names in ALIASES.items():
        if field in colmap:
            continue
        for name in names:
            if name in by_norm:
                colmap[field] = by_norm[name]
                break
    return colmap, errors


# ------------------------------------------------------------ chuan hoa gia tri
def parse_correct(v):
    s = norm_key(v)
    if s in TRUE_WORDS:
        return 1
    if s in FALSE_WORDS:
        return 0
    raise ValueError('không hiểu kết quả "%s" (dùng 1/0, correct/incorrect, đúng/sai, true/false)' % v)


def parse_date_any(v, today):
    s = str(v).strip()
    d = None
    m = re.match(r'^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})', s)
    if m:
        y, mo, da = int(m.group(1)), int(m.group(2)), int(m.group(3))
    else:
        m = re.match(r'^(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})', s)
        if not m:
            raise ValueError('ngày "%s" không đúng dạng (dùng YYYY-MM-DD hoặc DD/MM/YYYY)' % v)
        da, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))  # ngay truoc, thang sau
    try:
        d = date(y, mo, da)
    except ValueError:
        raise ValueError('ngày "%s" không tồn tại' % v)
    if d > today:
        raise ValueError('ngày %s ở tương lai (hôm nay là %s)' % (d.isoformat(), today.isoformat()))
    return d


def parse_domain(v):
    s = norm_key(v)
    if not s:
        return ''
    if 'people' in s:
        return 'people'
    if 'process' in s:
        return 'process'
    if 'business' in s or s in ('be', 'bus_env', 'business_env'):
        return 'be'
    raise ValueError('không nhận ra domain "%s" (People, Process, Business Environment)' % v)


def parse_task(v, valid_codes, task_domain, legacy, eco_version):
    """Tra ve ma task ECO 2026 (PE1.., PR1.., BE1..) hoac raise ValueError."""
    s = str(v).strip()
    m = re.fullmatch(r'(?i)(PE|PR|BE)\s*0*(\d{1,2})', s)
    if m:
        code = '%s%d' % (m.group(1).upper(), int(m.group(2)))
        if code in valid_codes:
            return code
        raise ValueError('mã task "%s" không có trong eco_tasks.csv' % s)
    label = norm_key(s)
    if label in legacy:
        return legacy[label]
    if eco_version == '2026':
        m = re.search(r'(people|process|business(?:[\s_]*environment)?|\bbe\b)[^0-9]{0,14}?(?:task)?[^0-9]{0,6}0*(\d{1,2})\s*$', s, re.I)
        if m:
            dom = parse_domain(m.group(1))
            code = '%s%d' % (DOMAIN_PREFIX[dom], int(m.group(2)))
            if code in valid_codes:
                return code
            raise ValueError('"%s" không ứng với task nào của ECO 2026 (%s%s không tồn tại)' % (s, DOMAIN_PREFIX[dom], m.group(2)))
    hint = ('Nhãn ECO 2021 cần điền cột legacy_code trong eco_tasks.csv'
            if eco_version == '2021' else 'dùng PE1-PE8, PR1-PR10, BE1-BE8, "People Task 3", hoặc điền legacy_code trong eco_tasks.csv')
    raise ValueError('không nhận ra nhãn task "%s" (%s)' % (s, hint))


def parse_approach(v):
    s = norm_key(v)
    if not s:
        return ''
    if s in ('predictive', 'waterfall', 'traditional', 'plan_driven'):
        return 'predictive'
    if s in ('agile', 'adaptive', 'scrum', 'kanban', 'agile_adaptive'):
        return 'agile'
    if s == 'hybrid':
        return 'hybrid'
    raise ValueError('không nhận ra approach "%s" (predictive, agile, hybrid)' % v)


def parse_item_type(v):
    s = norm_key(v)
    if not s:
        return ''
    if s in ('multiple_choice', 'mcq', 'single', 'single_choice', 'single_select', 'radio', 'single_answer'):
        return 'mcq'
    if s in ('multiple_response', 'multi', 'multi_select', 'multiple_select', 'checkbox', 'select_all', 'multi_response',
             'multiple_answer'):
        return 'multi'
    return s[:30]


def parse_time(v):
    s = str(v).strip().lower()
    if not s:
        return ''
    m = re.fullmatch(r'(\d+):(\d{1,2})', s)
    if m:
        return int(m.group(1)) * 60 + int(m.group(2))
    m = re.fullmatch(r'(?:(\d+)\s*m(?:in)?)?\s*(?:(\d+(?:\.\d+)?)\s*s(?:ec)?)?', s)
    if m and (m.group(1) or m.group(2)):
        return int(round(int(m.group(1) or 0) * 60 + float(m.group(2) or 0)))
    try:
        x = float(s.replace(',', '.'))
    except ValueError:
        raise ValueError('thời gian "%s" không hiểu (số giây, mm:ss, hoặc 1m15s)' % v)
    if x < 0 or x > 3600:
        raise ValueError('thời gian %s giây ngoài khoảng 0-3600' % v)
    return int(round(x))


def parse_conf(v):
    s = str(v).strip()
    if not s:
        return ''
    try:
        x = int(float(s))
    except ValueError:
        raise ValueError('độ tự tin "%s" không phải số 1-5' % v)
    if not 1 <= x <= 5:
        raise ValueError('độ tự tin %d ngoài khoảng 1-5' % x)
    return x


def parse_changed(v):
    s = norm_key(v)
    if not s:
        return ''
    table = {'none': 'none', 'no': 'none', 'r2w': 'r2w', 'right_to_wrong': 'r2w', 'w2r': 'w2r', 'wrong_to_right': 'w2r'}
    if s in table:
        return table[s]
    raise ValueError('changed_answer "%s" không hợp lệ (none, r2w, w2r)' % v)


def parse_recall(v):
    s = norm_key(v)
    if not s:
        return ''
    if s in ('none', 'match', 'miss'):
        return s
    raise ValueError('recall_pre "%s" không hợp lệ (none, match, miss)' % v)


def set_of_ref(ref, set_ids):
    best = None
    for sid in set_ids:
        if ref.startswith(sid + '-') and (best is None or len(sid) > len(best)):
            best = sid
    return best


# --------------------------------------------------------------------- CSV
def convert_csv(rows, colmap, env, fields):
    """rows: list dict (DictReader). Tra ve (dong_dau_ra, loi[(dong, thong_bao)], thong_ke).

    env: source, default_date, today, valid_codes, task_domain, legacy, eco_version, set_ids,
         sessions (tap (set_id, round)), existing (ref -> [(date, round)]), existing_keys (tap (ref, date, correct)),
         set_type, mock_id.
    """
    out, errors = [], []
    stats = {'rows': len(rows), 'imported': 0, 'duplicates': 0, 'retakes': 0, 'domain_only': 0, 'generated_refs': 0}
    history = dict((k, list(v)) for k, v in env['existing'].items())
    seen_keys = set(env['existing_keys'])

    def get(raw, field):
        col = colmap.get(field)
        if col is None:
            return ''
        return (raw.get(col) or '').strip()

    for idx, raw in enumerate(rows):
        line = idx + 2   # dong 1 la tieu de
        errs = []

        def attempt(fn, *args):
            try:
                return fn(*args)
            except ValueError as e:
                errs.append(str(e))
                return None

        correct = attempt(parse_correct, get(raw, 'correct')) if get(raw, 'correct') != '' else None
        if get(raw, 'correct') == '':
            errs.append('thiếu kết quả đúng/sai')
        d = None
        if get(raw, 'date'):
            d = attempt(parse_date_any, get(raw, 'date'), env['today'])
        elif env['default_date'] is not None:
            d = env['default_date']
        else:
            errs.append('thiếu ngày (không có cột ngày và không có --date)')
        domain = attempt(parse_domain, get(raw, 'domain')) if get(raw, 'domain') else ''
        task = ''
        if get(raw, 'task_code'):
            task = attempt(parse_task, get(raw, 'task_code'), env['valid_codes'], env['task_domain'], env['legacy'],
                           env['eco_version']) or ''
        if task:
            tdom = env['task_domain'][task]
            if domain and domain != tdom:
                errs.append('domain "%s" mâu thuẫn với task %s (thuộc %s)' % (domain, task, tdom))
            domain = tdom
        if not task and not domain and not errs:
            errs.append('không xác định được domain hoặc task (cần ít nhất cột domain hoặc task)')
        approach = attempt(parse_approach, get(raw, 'approach')) or ''
        item_type = attempt(parse_item_type, get(raw, 'item_type')) or ''
        time_sec = attempt(parse_time, get(raw, 'time_sec'))
        conf = attempt(parse_conf, get(raw, 'confidence'))
        changed = attempt(parse_changed, get(raw, 'changed_answer')) or ''
        recall = attempt(parse_recall, get(raw, 'recall_pre')) or ''
        mock_id = get(raw, 'mock_id') or env['mock_id'] or ''
        if env['set_type'] == 'mock' and not mock_id:
            errs.append('set_type mock cần mã mock (cột mock_id hoặc --mock-id)')
        round_col = None
        if get(raw, 'round'):
            round_col = attempt(lambda v: int(float(v)), get(raw, 'round'))
            if round_col is not None and round_col < 1:
                errs.append('round phải từ 1 trở lên')

        ref = get(raw, 'question_ref')
        if not ref:
            digest = hashlib.sha1(('|'.join('%s=%s' % (k, raw.get(k)) for k in sorted(raw)) + '#%d' % line).encode('utf-8')).hexdigest()[:8]
            ref = '%s-%s' % (env['source'], digest)
            stats['generated_refs'] += 1
        elif re.search(r'\s', ref) or len(ref) > 80:
            errs.append('mã câu "%s" không được chứa khoảng trắng và dài tối đa 80 ký tự' % ref[:40])

        if errs:
            errors.append((line, '; '.join(errs)))
            continue

        key = (ref, d.isoformat(), correct)
        if key in seen_keys:
            stats['duplicates'] += 1
            continue
        prior = history.get(ref, [])
        if round_col is not None:
            round_no = round_col
        else:
            round_no = (max(r for _, r in prior) + 1) if prior else 1
            if prior and d.isoformat() < max(pd for pd, _ in prior):
                errors.append((line, 'câu %s đã có lượt làm muộn hơn ngày %s; nhập theo thứ tự thời gian' % (ref, d.isoformat())))
                continue
        if any(r == round_no for _, r in prior):
            errors.append((line, 'câu %s đã có lượt %d' % (ref, round_no)))
            continue
        sid = set_of_ref(ref, env['set_ids'])
        session_id = ''
        if sid:
            if (sid, round_no) not in env['sessions']:
                errors.append((line, 'đề %s chưa có lượt %d trong review_sessions; ghi lượt đó bằng `review --set %s '
                                     '--correct N --date %s` trước' % (sid, round_no, sid, d.isoformat())))
                continue
            session_id = '%s-r%d' % (sid, round_no)
        seen_keys.add(key)
        history.setdefault(ref, []).append((d.isoformat(), round_no))
        if round_no > 1:
            stats['retakes'] += 1
        if not task:
            stats['domain_only'] += 1
        row = dict.fromkeys(fields, '')
        row.update(dict((k, v) for k, v in {
            'date': d.isoformat(), 'session_id': session_id, 'round': round_no, 'question_ref': ref,
            'first_attempt': 1 if round_no == 1 else 0, 'item_type': item_type, 'correct': correct,
            'time_sec': '' if time_sec is None else time_sec, 'confidence': '' if conf is None else conf,
            'changed_answer': changed, 'recall_pre': recall}.items() if k in fields))
        # domain/task cua cau khong con nam o attempts.csv: tra ve rieng de ghi vao questions.csv
        stats.setdefault('question_info', {}).setdefault(ref, {'domain': domain, 'task_code': task})
        out.append(row)
        stats['imported'] += 1
    return out, errors, stats


# ------------------------------------------------------------ bai test: Markdown + questions.csv
# Moi thu muc trong question-bank/ la mot bai test, ten thu muc = set_id (DATABASE.md muc 2 va 4.15-4.16).
#   question.md   noi dung de: moi cau '## Question N', doan van cau hoi, '- A. ...' (moi lua chon mot dong).
#   answer-v{x}.md  loi giai luot x: moi cau can giai thich '## Question N' roi van xuoi (khong parse).
# Metadata (dap an dung, so dap an phai chon, tag, dap an da chon, ngay, so phut) nam o CSV, khong o Markdown.
# Parser nghiem: file Markdown con dong metadata cu (Set, Tags, Select, Correct Answer, My Answer, Round, Date, Minutes)
# bi bao loi theo dong, khong doan.
QUESTION_HEADING = re.compile(r'^##\s+Question\s+(\d+)\s*$')
QUESTION_HEADING_LOOSE = re.compile(r'^##\s+Question\b')
OPTION_LINE = re.compile(r'^-\s+([A-F])\.\s+(\S.*?)\s*$')
OPTION_LETTERS = 'ABCDEF'
ANSWER_FILE = re.compile(r'^answer-v(\d+)\.md$')
METADATA_LINE = re.compile(r'^\s*-\s*(set|tags?|select|correct answer|my answer|round|date|minutes)\s*:', re.IGNORECASE)
METADATA_HINT = ('dòng "%s" là metadata, không được ghi trong file Markdown: tên bài test là tên thư mục (sets.csv); '
                 'đáp án đúng, số đáp án phải chọn và tag ở questions.csv; đáp án đã chọn ở attempts.csv; '
                 'ngày và số phút ở review_sessions.csv')


def answer_file_name(round_no):
    return 'answer-v%d.md' % round_no


def parse_letters(text):
    """'B & D', 'b, d', 'B;D', 'B and D' -> ['B', 'D'] (A-F, sap xep, khong trung); rong -> []. Sai thi ValueError."""
    s = re.sub(r'\bAND\b', ',', (text or '').strip().upper())
    parts = [p for p in re.split(r'[\s,;&]+', s) if p]
    for p in parts:
        if not re.fullmatch(r'[A-F]', p):
            raise ValueError('đáp án "%s" không hợp lệ: chỉ nhận chữ A-F, nhiều đáp án cách nhau bằng dấu chấm phẩy (ví dụ B;D)'
                             % (text or '').strip()[:30])
    if len(set(parts)) != len(parts):
        raise ValueError('đáp án "%s" có chữ lặp lại' % (text or '').strip()[:30])
    return sorted(parts)


def fmt_letters(letters, sep=';'):
    return sep.join(letters)


def _split_blocks(text):
    """-> (dong_header[(so_dong, dong)], khoi[(so_cau, so_dong_tieu_de, [(so_dong, dong)...])], loi)."""
    header, blocks, errors, seen = [], [], [], {}
    started, cur = False, None
    for no, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip()
        if QUESTION_HEADING_LOOSE.match(line):
            started, cur = True, None
            m = QUESTION_HEADING.match(line)
            if not m:
                errors.append((no, 'tiêu đề câu phải có dạng "## Question N" (nhận: "%s")' % line.strip()[:40]))
                continue
            n = int(m.group(1))
            if n in seen:
                errors.append((no, 'câu %d bị trùng với tiêu đề ở dòng %d' % (n, seen[n])))
                continue
            seen[n] = no
            cur = (n, no, [])
            blocks.append(cur)
        elif not started:
            header.append((no, line))
        elif cur is not None:
            cur[2].append((no, line))
    return header, blocks, errors


def _metadata_errors(lines, leading_only):
    """Dong metadata cu trong file Markdown. leading_only: chi xet cac dong dau khoi (truoc dong van xuoi dau tien)."""
    out = []
    for no, line in lines:
        if not line.strip():
            continue
        m = METADATA_LINE.match(line)
        if m:
            out.append((no, METADATA_HINT % m.group(0).strip(' -:').strip()))
        elif leading_only:
            break
    return out


def _parse_question_block(hno, body):
    """-> (cau | None, loi [(so_dong, thong_bao)]) cho mot khoi '## Question N' cua file de."""
    errs = _metadata_errors([(no, ln) for no, ln in body if not OPTION_LINE.match(ln)], False)
    text_lines, options, first_opt = [], [], None
    for no, line in body:
        om = OPTION_LINE.match(line)
        if om:
            first_opt = first_opt or no
            options.append((no, om.group(1), om.group(2)))
        elif not line.strip():
            if first_opt is None:
                text_lines.append('')
        elif METADATA_LINE.match(line):
            continue                                     # da bao loi o tren
        elif first_opt is None:
            text_lines.append(line.strip())
        else:
            errs.append((no, 'dòng "%s..." nằm sau các lựa chọn; mỗi lựa chọn viết trên một dòng "- A. nội dung" và không có '
                             'gì khác sau đó' % line.strip()[:30]))
    qtext = '\n'.join(text_lines).strip()
    if not qtext:
        errs.append((hno, 'không có nội dung câu hỏi'))
    letters = [o[1] for o in options]
    if len(options) < 2:
        errs.append((hno, 'cần ít nhất 2 lựa chọn dạng "- A. nội dung" (có %d)' % len(options)))
    elif letters != list(OPTION_LETTERS[:len(options)]):
        errs.append((options[0][0], 'các lựa chọn phải đi liên tiếp từ A (nhận: %s)' % ', '.join(letters)))
    if errs:
        return None, errs
    return {'text': qtext, 'line': hno, 'options': dict((o[1], o[2]) for o in options)}, []


def parse_question_file(text):
    """question.md. Tra ve ({so_cau: {'text', 'options' {chu: noi dung}, 'line'}}, loi [(so_dong, thong_bao)] sap theo dong)."""
    header_lines, blocks, errors = _split_blocks(text)
    errors += _metadata_errors(header_lines, False)
    questions = {}
    for n, hno, body in blocks:
        q, errs = _parse_question_block(hno, body)
        errors += [(no, 'câu %d: %s' % (n, msg)) for no, msg in errs]
        if q is not None:
            questions[n] = q
    return questions, sorted(errors)


def parse_answer_file(text):
    """answer-v{x}.md. Tra ve ({so_cau: {'line', 'has_notes'}}, loi [(so_dong, thong_bao)] sap theo dong).
    Chi kiem tra tieu de cau va khong co dong metadata cu o dau file / dau khoi; noi dung loi giai khong doc."""
    header_lines, blocks, errors = _split_blocks(text)
    errors += _metadata_errors(header_lines, False)
    answers = {}
    for n, hno, body in blocks:
        errs = _metadata_errors(body, True)
        errors += [(no, 'câu %d: %s' % (n, msg)) for no, msg in errs]
        answers[n] = {'line': hno, 'has_notes': any(ln.strip() for _, ln in body)}
    return answers, sorted(errors)


def tag_key(tag):
    """'Stakeholder (Bên liên quan)' -> 'stakeholder' (phan tieng Anh truoc dau ngoac)."""
    t = str(tag).strip().strip('`').strip()
    t = re.split(r'\s+\(', t, 1)[0]
    return norm_key(t)


def read_questions(rows, set_id, valid_codes):
    """Cac dong questions.csv cua mot bai test. Tra ve ({so_cau: {'select', 'correct', 'tags', 'domain', 'task_code',
    'approach', 'line'}}, loi [str]). select/correct de trong (chua dien) -> None / [] va do check_bank bao."""
    out, errors = {}, []
    for i, r in enumerate(rows, start=2):
        if (r.get('set_id') or '').strip() != set_id:
            continue
        where = 'questions.csv dòng %d' % i
        raw = (r.get('q_no') or '').strip()
        if not re.fullmatch(r'\d+', raw) or int(raw) < 1:
            errors.append('%s: q_no "%s" phải là số nguyên dương' % (where, raw))
            continue
        q = int(raw)
        if q in out:
            errors.append('%s: câu %d bị trùng với dòng %d' % (where, q, out[q]['line']))
            continue
        if (r.get('question_ref') or '').strip() != '%s-Q%d' % (set_id, q):
            errors.append('%s: question_ref phải là %s-Q%d' % (where, set_id, q))
            continue
        meta = {'line': i, 'select': None, 'correct': [], 'tags': [], 'domain': '', 'task_code': '', 'approach': ''}
        sel = (r.get('select_n') or '').strip()
        if sel:
            if re.fullmatch(r'\d+', sel) and int(sel) >= 1:
                meta['select'] = int(sel)
            else:
                errors.append('%s: select_n "%s" phải là số nguyên dương' % (where, sel))
        try:
            meta['correct'] = parse_letters(r.get('correct_answer') or '')
        except ValueError as e:
            errors.append('%s: correct_answer: %s' % (where, e))
        meta['tags'] = [t.strip() for t in (r.get('tags') or '').split(';') if t.strip()]
        dom = (r.get('domain') or '').strip().lower()
        if dom and dom not in DOMAINS:
            errors.append('%s: domain "%s" phải là people, process hoặc be' % (where, dom))
        meta['domain'] = dom if dom in DOMAINS else ''
        code = (r.get('task_code') or '').strip().upper()
        if code and code not in valid_codes:
            errors.append('%s: mã task "%s" không có trong eco_tasks.csv' % (where, code))
        else:
            meta['task_code'] = code
        appr = (r.get('approach') or '').strip().lower()
        if appr and appr not in APPROACHES:
            errors.append('%s: approach "%s" phải là predictive, agile hoặc hybrid' % (where, appr))
        meta['approach'] = appr if appr in APPROACHES else ''
        out[q] = meta
    return out, errors


def check_bank(set_row, qmeta, mdq):
    """Doi chieu question.md (mdq) voi questions.csv (qmeta) va sets.csv. Tra ve [(so_cau | 0, thong_bao)]."""
    sid, n = set_row['set_id'], int(set_row['n_questions'])
    errs = []
    if sorted(mdq) != list(range(1, n + 1)):
        errs.append((0, 'question.md có %d câu nhưng sets.csv ghi %d (hoặc số câu không liền từ 1)' % (len(mdq), n)))
    missing = sorted(set(mdq) - set(qmeta))
    extra = sorted(set(qmeta) - set(mdq))
    if missing:
        errs.append((0, 'questions.csv thiếu %d câu có trong question.md (%s); chạy `sets scan` để thêm dòng trống'
                     % (len(missing), ', '.join(str(k) for k in missing[:5]))))
    if extra:
        errs.append((0, 'questions.csv có %d câu không có trong question.md (%s)' % (len(extra), ', '.join(str(k) for k in extra[:5]))))
    for q in sorted(set(mdq) & set(qmeta)):
        m, opts = qmeta[q], mdq[q]['options']
        if m['select'] is None:
            errs.append((q, 'câu %d: chưa điền select_n trong questions.csv' % q))
            continue
        if not m['correct']:
            errs.append((q, 'câu %d: chưa điền correct_answer trong questions.csv' % q))
            continue
        bad = sorted(set(m['correct']) - set(opts))
        if bad:
            errs.append((q, 'câu %d: correct_answer %s không có trong các lựa chọn của question.md (%s)'
                         % (q, ', '.join(bad), ', '.join(sorted(opts)))))
        elif len(m['correct']) != m['select']:
            errs.append((q, 'câu %d: select_n là %d nhưng correct_answer có %d đáp án' % (q, m['select'], len(m['correct']))))
        elif m['select'] > len(opts):
            errs.append((q, 'câu %d: select_n %d lớn hơn số lựa chọn (%d)' % (q, m['select'], len(opts))))
    return errs


def parse_answers_csv(text):
    """File CSV tam 'q_no,answer' do anh dien. Tra ve ({so_cau: [chu]}, loi [(so_dong, thong_bao)])."""
    import csv
    import io
    picks, errors = {}, []
    reader = csv.DictReader(io.StringIO(text.lstrip('﻿')))
    cols = [c.strip().lower() for c in (reader.fieldnames or [])]
    if cols[:2] != ['q_no', 'answer']:
        return {}, [(1, 'file đáp án phải có tiêu đề cột "q_no,answer" (nhận: %s)' % (','.join(cols) or 'rỗng'))]
    for i, r in enumerate(reader, start=2):
        row = dict((k.strip().lower(), (v or '').strip()) for k, v in r.items() if k)
        if not any(row.values()):
            continue
        if not re.fullmatch(r'\d+', row.get('q_no', '')):
            errors.append((i, 'q_no "%s" phải là số câu' % row.get('q_no', '')))
            continue
        q = int(row['q_no'])
        if q in picks:
            errors.append((i, 'câu %d bị lặp' % q))
            continue
        try:
            letters = parse_letters(row.get('answer', ''))
        except ValueError as e:
            errors.append((i, 'câu %d: %s' % (q, e)))
            continue
        if not letters:
            errors.append((i, 'câu %d: chưa điền đáp án' % q))
            continue
        picks[q] = letters
    return picks, errors


def answer_rows(set_row, qmeta, mdq, picks, tag_map, env, fields):
    """Dung dong attempts cho MOT LUOT cua bai test (moi cau deu co dap an da chon).

    env: date (date), round (int >= 1), task_domain. `correct` = tap dap an chon trung khit questions.correct_answer.
    Tra ve (dong, loi[(so_cau, thong_bao)], thong_ke).
    """
    sid = set_row['set_id']
    n = int(set_row['n_questions'])
    round_no = env['round']
    errors, rows = [], []
    stats = {'questions': n, 'wrong': 0, 'with_task': 0, 'tags_without_map': 0}
    for q in range(1, n + 1):
        meta, opts, pick = qmeta.get(q), mdq.get(q), picks.get(q)
        if meta is None or opts is None:
            errors.append((q, 'câu %d không có trong question.md hoặc questions.csv' % q))
            continue
        if pick is None:
            errors.append((q, 'câu %d không có đáp án đã chọn trong file đáp án' % q))
            continue
        if not meta['correct'] or meta['select'] is None:
            errors.append((q, 'câu %d: questions.csv chưa điền select_n hoặc correct_answer' % q))
            continue
        bad = sorted(set(pick) - set(opts['options']))
        if bad:
            errors.append((q, 'câu %d: đáp án %s không có trong các lựa chọn của đề (%s)'
                           % (q, ', '.join(bad), ', '.join(sorted(opts['options'])))))
            continue
        if len(pick) > meta['select']:
            errors.append((q, 'câu %d: đề chỉ cho chọn %d đáp án nhưng đáp án đã chọn có %d' % (q, meta['select'], len(pick))))
            continue
        task = meta['task_code']
        if not task:
            for t in meta['tags']:
                code = tag_map.get(tag_key(t))
                if code:
                    task = code
                    break
        if meta['tags'] and not task:
            stats['tags_without_map'] += 1
        dom = env['task_domain'][task] if task else meta['domain']
        if dom not in DOMAINS:
            errors.append((q, 'câu %d: bài test %s: câu này chưa có domain hoặc task_code trong questions.csv'
                           % (q, sid)))
            continue
        correct = 1 if pick == meta['correct'] else 0
        if not correct:
            stats['wrong'] += 1
        if task:
            stats['with_task'] += 1
        row = dict.fromkeys(fields, '')
        row.update({
            'date': env['date'].isoformat(), 'source': set_row['source'] or 'lms',
            'set_type': 'practice' if round_no == 1 else 'review',
            'session_id': '%s-r%d' % (sid, round_no), 'round': round_no, 'question_ref': '%s-Q%d' % (sid, q),
            'first_attempt': 1 if round_no == 1 else 0, 'domain': dom, 'task_code': task, 'approach': meta['approach'],
            'item_type': 'multi' if meta['select'] > 1 else 'mcq', 'answer': ';'.join(pick), 'correct': correct})
        rows.append(row)
    extra = sorted(k for k in set(picks) | set(mdq) if k > n or k < 1)
    if extra:
        errors.append((0, 'question.md hoặc file đáp án có câu ngoài khoảng 1-%d: %s' % (n, ', '.join(str(k) for k in extra[:5]))))
    return rows, errors, stats


def answers_template(n_questions):
    """File CSV tam 'q_no,answer' mau cho mot luot: moi cau mot dong, cot answer de trong."""
    return 'q_no,answer\n' + ''.join('%d,\n' % q for q in range(1, n_questions + 1))


def read_tag_map(rows, valid_codes):
    """data/tag_map.csv: cot tag, task_code. Tra ve ({khoa_tag: task}, [loi])."""
    out, errors = {}, []
    for i, r in enumerate(rows, start=2):
        tag, code = (r.get('tag') or '').strip(), (r.get('task_code') or '').strip().upper()
        if not tag or not code:
            continue
        if code not in valid_codes:
            errors.append('tag_map.csv dòng %d: mã task "%s" không có trong eco_tasks.csv' % (i, code))
            continue
        out[tag_key(tag)] = code
    return out, errors
