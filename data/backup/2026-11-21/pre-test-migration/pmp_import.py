"""pmp_import.py - chuyen ket qua tu nen tang luyen de thanh dong attempts.csv (DATABASE.md muc 4.4).

Ham thuan tuy: nhan du lieu da doc san, tra ve dong da chuan hoa va danh sach loi theo dong.
Khong doc/ghi file, khong import pmp.py. Hai nguon:

  convert_csv   file CSV xuat tu nen tang (cot tu nhan dang theo ten, hoac chi ro bang --map)
  lms_rows      file de + file dap an markdown cua bo LMS trong question-bank/ (parse_question_file,
                parse_answer_file; moi cau deu co My Answer nen luu duoc dap an da chon cua tung luot)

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
        row.update({
            'date': d.isoformat(), 'source': env['source'], 'set_type': env['set_type'], 'mock_id': mock_id,
            'session_id': session_id, 'round': round_no, 'question_ref': ref, 'first_attempt': 1 if round_no == 1 else 0,
            'domain': domain, 'task_code': task, 'approach': approach, 'item_type': item_type, 'correct': correct,
            'time_sec': '' if time_sec is None else time_sec, 'confidence': '' if conf is None else conf,
            'changed_answer': changed, 'recall_pre': recall})
        out.append(row)
        stats['imported'] += 1
    return out, errors, stats


# --------------------------------------------------------------------- LMS md
# Dinh dang file trong question-bank/domain-*/ (DATABASE.md muc 4.15 la mau MOI; ham o day van doc mau CU, chua chuyen). Moi de co:
#   question.md   de: header '- Set: <set_id>'; moi cau '## Question N', '- Tags:' (tuy chon), '- Select: N',
#                 doan van cau hoi, '- A. ...' (moi lua chon mot dong)
#   answer-vN.md  luot N: header '- Set', '- Round', '- Date', '- Minutes' (tuy chon); moi cau '## Question N',
#                 '- Correct Answer: B, D', '- My Answer: B'; phan con lai cua khoi la loi giai (van xuoi, khong parse)
# Parser nghiem: sai mau thi bao loi theo dong, khong doan.
QUESTION_HEADING = re.compile(r'^##\s+Question\s+(\d+)\s*$')
QUESTION_HEADING_LOOSE = re.compile(r'^##\s+Question\b')
FIELD_LINE = re.compile(r'^\s*-\s*([A-Za-z][A-Za-z ]*?)\s*:\s*(.*?)\s*$')
OPTION_LINE = re.compile(r'^-\s+([A-F])\.\s+(\S.*?)\s*$')
OPTION_LETTERS = 'ABCDEF'
ANSWER_FILE = re.compile(r'^answer-v(\d+)\.md$')


def answer_file_name(round_no):
    return 'answer-v%d.md' % round_no


def parse_letters(text):
    """'B & D', 'b, d', 'B;D', 'B and D' -> ['B', 'D'] (A-F, sap xep, khong trung); rong -> []. Sai thi ValueError."""
    s = re.sub(r'\bAND\b', ',', (text or '').strip().upper())
    parts = [p for p in re.split(r'[\s,;&]+', s) if p]
    for p in parts:
        if not re.fullmatch(r'[A-F]', p):
            raise ValueError('đáp án "%s" không hợp lệ: chỉ nhận chữ A-F, nhiều đáp án cách nhau bằng dấu phẩy (ví dụ B, D)'
                             % (text or '').strip()[:30])
    if len(set(parts)) != len(parts):
        raise ValueError('đáp án "%s" có chữ lặp lại' % (text or '').strip()[:30])
    return sorted(parts)


def fmt_letters(letters, sep=', '):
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


def _pos_int(v):
    if not re.fullmatch(r'\d+', v) or int(v) < 1:
        raise ValueError('"%s" phải là số nguyên dương' % v)
    return int(v)


def _iso_date(v):
    try:
        return date.fromisoformat(v).isoformat()
    except ValueError:
        raise ValueError('"%s" phải là ngày dạng YYYY-MM-DD' % v)


def _parse_header(lines, spec, required):
    """spec: {khoa: (ham_chuyen, cho_phep_trong)}. Dong khong phai '- Khoa: gia tri' (tieu de, ghi chu) bi bo qua."""
    out, errors = {}, []
    for no, line in lines:
        m = FIELD_LINE.match(line)
        if not m:
            continue
        key, val = m.group(1).strip().lower(), m.group(2)
        if key not in spec:
            errors.append((no, 'trường "%s" không hợp lệ ở đầu file (chỉ có: %s)' % (m.group(1).strip(), ', '.join(sorted(spec)))))
            continue
        if key in out:
            errors.append((no, 'trường "%s" bị lặp ở đầu file' % key))
            continue
        conv, may_blank = spec[key]
        if val == '':
            if not may_blank:
                errors.append((no, 'trường "%s" ở đầu file đang để trống' % key))
            out[key] = None
            continue
        try:
            out[key] = conv(val)
        except ValueError as e:
            errors.append((no, 'trường "%s": %s' % (key, e)))
    for key in required:
        if key not in out:
            errors.append((1, 'thiếu dòng "- %s: ..." ở đầu file' % key.capitalize()))
    return out, errors


def _take_fields(body, allowed, strict):
    """Doc cac dong '- Khoa: gia tri' lien tiep o dau khoi (bo qua dong trong truoc truong dau tien, dung o dong trong
    sau truong cuoi). strict: khoa la bi bao loi; khong strict: khoa la la dau phan loi giai nen dung lai.
    Tra ve ({khoa: (so_dong, gia_tri)}, chi_so_dong_tiep_theo, loi [(so_dong, thong_bao)])."""
    fields, errs, i = {}, [], 0
    while i < len(body):
        no, line = body[i]
        if not line.strip():
            if fields:
                break
            i += 1
            continue
        m = FIELD_LINE.match(line)
        if not m:
            break
        key = m.group(1).strip().lower()
        if key not in allowed:
            if not strict:
                break
            errs.append((no, 'trường "%s" không hợp lệ (chỉ có: %s)' % (m.group(1).strip(), ', '.join(allowed))))
        elif key in fields:
            errs.append((no, 'trường "%s" bị lặp' % m.group(1).strip()))
        else:
            fields[key] = (no, m.group(2))
        i += 1
    return fields, i, errs


def _parse_question_block(hno, body):
    """-> (cau | None, loi [(so_dong, thong_bao)]) cho mot khoi '## Question N' cua file de."""
    fields, i, errs = _take_fields(body, ('tags', 'select'), True)
    text_lines, options, first_opt = [], [], None
    for no, line in body[i:]:
        om = OPTION_LINE.match(line)
        if om:
            first_opt = first_opt or no
            options.append((no, om.group(1), om.group(2)))
        elif not line.strip():
            if first_opt is None:
                text_lines.append('')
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
    select = None
    if 'select' not in fields:
        errs.append((hno, 'thiếu dòng "- Select: N" (số đáp án phải chọn)'))
    else:
        try:
            select = _pos_int(fields['select'][1])
            if len(options) >= 2 and select > len(options):
                errs.append((fields['select'][0], 'Select %d lớn hơn số lựa chọn (%d)' % (select, len(options))))
        except ValueError as e:
            errs.append((fields['select'][0], 'Select %s' % e))
    tags = []
    if 'tags' in fields:
        raw = fields['tags'][1]
        tags = [t.strip() for t in re.findall(r'`([^`]+)`', raw) if t.strip()]
        if raw and not tags:
            errs.append((fields['tags'][0], 'Tags phải đặt trong dấu ` ` (ví dụ: `Risk Register`, `Stakeholder`)'))
    if errs:
        return None, errs
    return {'tags': tags, 'select': select, 'text': qtext, 'line': hno,
            'options': dict((o[1], o[2]) for o in options)}, []


def parse_question_file(text):
    """File de. Tra ve (header {'set'}, {so_cau: {'tags', 'select', 'text', 'options' {chu: noi dung}, 'line'}},
    loi [(so_dong, thong_bao)] sap theo dong)."""
    header_lines, blocks, errors = _split_blocks(text)
    header, herrs = _parse_header(header_lines, {'set': (str, False)}, ('set',))
    errors += herrs
    questions = {}
    for n, hno, body in blocks:
        q, errs = _parse_question_block(hno, body)
        errors += [(no, 'câu %d: %s' % (n, msg)) for no, msg in errs]
        if q is not None:
            questions[n] = q
    return header, questions, sorted(errors)


def _parse_answer_block(hno, body):
    """-> (cau | None, loi) cho mot khoi '## Question N' cua file dap an."""
    fields, i, errs = _take_fields(body, ('correct answer', 'my answer'), False)
    parsed = {}
    for key, label, blank_msg in (('correct answer', 'Correct Answer', 'đáp án đúng đang để trống'),
                                  ('my answer', 'My Answer', 'chưa điền My Answer')):
        if key not in fields:
            errs.append((hno, 'thiếu dòng "- %s: ..." ngay dưới tiêu đề câu' % label))
            continue
        try:
            letters = parse_letters(fields[key][1])
        except ValueError as e:
            errs.append((fields[key][0], '%s: %s' % (label, e)))
            continue
        if not letters:
            errs.append((fields[key][0], blank_msg))
            continue
        parsed[key] = letters
    if errs:
        return None, errs
    return {'correct': parsed['correct answer'], 'mine': parsed['my answer'], 'line': hno,
            'has_notes': any(line.strip() for _, line in body[i:])}, []


def parse_answer_file(text):
    """File dap an mot luot. Tra ve (header {'set','round','date','minutes'},
    {so_cau: {'correct': [chu], 'mine': [chu], 'line', 'has_notes'}}, loi [(so_dong, thong_bao)])."""
    header_lines, blocks, errors = _split_blocks(text)
    header, herrs = _parse_header(header_lines, {'set': (str, False), 'round': (_pos_int, False),
                                                 'date': (_iso_date, False), 'minutes': (_pos_int, True)},
                                  ('set', 'round', 'date'))
    errors += herrs
    answers = {}
    for n, hno, body in blocks:
        a, errs = _parse_answer_block(hno, body)
        errors += [(no, 'câu %d: %s' % (n, msg)) for no, msg in errs]
        if a is not None:
            answers[n] = a
    return header, answers, sorted(errors)


def tag_key(tag):
    """'Stakeholder (Bên liên quan)' -> 'stakeholder' (phan tieng Anh truoc dau ngoac)."""
    t = str(tag).strip().strip('`').strip()
    t = re.split(r'\s+\(', t, 1)[0]
    return norm_key(t)


def lms_rows(set_row, questions, answers, tag_map, env, fields):
    """Dung dong attempts cho MOT LUOT cua bo LMS tu file de + file dap an (moi cau deu co My Answer).

    env: date (date), round (int >= 1), task_domain. `correct` = tap dap an chon trung khit tap dap an dung.
    Tra ve (dong, loi[(so_cau, thong_bao)], thong_ke).
    """
    sid = set_row['set_id']
    n = int(set_row['n_questions'])
    round_no = env['round']
    errors, rows = [], []
    dom = set_row['domain_focus']
    if dom not in DOMAINS:
        return [], [(0, 'đề %s có domain_focus "%s": cần people, process hoặc be để gán domain cho từng câu' % (sid, dom))], {}
    stats = {'questions': n, 'wrong': 0, 'with_task': 0, 'tags_without_map': 0}
    for q in range(1, n + 1):
        qq, a = questions.get(q), answers.get(q)
        if qq is None:
            errors.append((q, 'câu %d không có trong file đề' % q))
            continue
        if a is None:
            errors.append((q, 'câu %d không có (hoặc sai mẫu) trong file đáp án' % q))
            continue
        bad = sorted(set(a['correct'] + a['mine']) - set(qq['options']))
        if bad:
            errors.append((q, 'câu %d: đáp án %s không có trong các lựa chọn của đề (%s)'
                           % (q, ', '.join(bad), ', '.join(sorted(qq['options'])))))
            continue
        if len(a['correct']) != qq['select']:
            errors.append((q, 'câu %d: đề yêu cầu chọn %d đáp án nhưng Correct Answer có %d' % (q, qq['select'], len(a['correct']))))
            continue
        if len(a['mine']) > qq['select']:
            errors.append((q, 'câu %d: đề chỉ cho chọn %d đáp án nhưng My Answer có %d' % (q, qq['select'], len(a['mine']))))
            continue
        correct = 1 if a['mine'] == a['correct'] else 0
        task = ''
        for t in qq['tags']:
            code = tag_map.get(tag_key(t))
            if code:
                task = code
                break
        if qq['tags'] and not task:
            stats['tags_without_map'] += 1
        if not correct:
            stats['wrong'] += 1
        if task:
            stats['with_task'] += 1
        row = dict.fromkeys(fields, '')
        row.update({
            'date': env['date'].isoformat(), 'source': 'lms', 'set_type': 'practice' if round_no == 1 else 'review',
            'session_id': '%s-r%d' % (sid, round_no), 'round': round_no, 'question_ref': '%s-Q%d' % (sid, q),
            'first_attempt': 1 if round_no == 1 else 0,
            'domain': env['task_domain'][task] if task else dom, 'task_code': task,
            'item_type': 'multi' if qq['select'] > 1 else 'mcq', 'answer': ';'.join(a['mine']), 'correct': correct})
        rows.append(row)
    extra = sorted(k for k in set(answers) | set(questions) if k > n or k < 1)
    if extra:
        errors.append((0, 'file đề hoặc file đáp án có câu ngoài khoảng 1-%d: %s' % (n, ', '.join(str(k) for k in extra[:5]))))
    return rows, errors, stats


def key_conflicts(rounds):
    """rounds: {luot: {so_cau: answer}} -> [(so_cau, luot_dau, dap_an_dau, luot, dap_an)] khi Correct Answer doi giua cac luot."""
    ordered = sorted(rounds)
    out = []
    for r in ordered[1:]:
        for q, a in sorted(rounds[r].items()):
            b = rounds[ordered[0]].get(q)
            if b and b['correct'] != a['correct']:
                out.append((q, ordered[0], b['correct'], r, a['correct']))
    return out


def answer_template(title, set_id, round_no, date_iso, n_questions, keys):
    """Noi dung answer-vN.md mau: Correct Answer dien san tu luot truoc (keys {so_cau: [chu]}), My Answer de trong."""
    lines = ['# %s — Answer v%d' % (title, round_no), '', '- Set: %s' % set_id, '- Round: %d' % round_no,
             '- Date: %s' % date_iso, '- Minutes:', '']
    for q in range(1, n_questions + 1):
        lines += ['## Question %d' % q, '', ('- Correct Answer: %s' % fmt_letters(keys.get(q, []))).rstrip(),
                  '- My Answer:', '']
    return '\n'.join(lines).rstrip('\n') + '\n'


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
