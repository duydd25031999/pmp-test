#!/usr/bin/env python3
"""pmp.py - CLI cho dashboard on thi PMP.

Buoc 2: cac lenh NHAP LIEU.

    error    ghi nguyen nhan sai (R1-R5), key_phrase, why_best vao dong attempts.csv cua luot sai (sua tai cho,
             co sao luu); khong con bang errors.csv va lenh retest
    (log, well, mock, card da chuyen sang BACKLOG.md: chua co lenh)

Buoc 3-4: lenh BAO CAO (logic tinh nam o pmp_report.py).

    report   tinh tong quan, tien do, heatmap, nguyen nhan sai, on tap ngat quang, ROADMAP va quy tac R1-R2, G1-G2,
             in tom tat; --json ghi out/report.json (chi DOC data/ va out/suggestion.md, khong bao gio ghi vao data/)

Buoc 4: ON TAP NGAT QUANG (quy tac lap lich nam o pmp_sr.py).

    sets     dang ky bai test (moi thu muc trong question-bank/ la mot bai test, ten thu muc = set_id):
             scan, add, list -> data/sets.csv, data/questions.csv;
             `sets check` kiem tra question.md / answer-v{x}.md / questions.csv / attempts.csv
    review   ghi mot luot lam lai ca de va xep lich luot sau -> review_sessions.csv, review_schedule.csv
    plan     --show N: xem N ngay toi va viec den han (chi doc)
    tags     on tap KIEN THUC theo tag (hop Leitner, logic o pmp_tags.py): list, due, learn, review, quiz, check
             -> data/tags.csv (danh muc), data/tag_reviews.csv (lich su on)
    terms    on THUAT NGU PMP (logic o pmp_terms.py; tang trung gian cua 2 Skill pmp-terms-setup / pmp-terms-review):
             add, due [--json], commit, list, edit, check -> data/terms.csv (tinh), data/term_reviews.csv (lich)

Buoc 5: DASHBOARD (logic ve nam o pmp_dashboard.py).

    dashboard  sinh out/dashboard.md: mot file Markdown (bang so lieu, khong co bieu do ve; chi doc data/)

Buoc 6: IMPORT ket qua tung cau (chuan hoa nam o pmp_import.py).

    import   <file.csv> --source <ten>   CSV tu nen tang luyen de -> data/attempts.csv
             --set <set_id> [--answers FILE] [--round N] [--date D]   mot luot cua bai test
             (file tam question-bank/<set>/answer-v<luot>.md hoac CSV q_no,answer; dap an dung lay tu questions.csv,
             dap an da chon luu o attempts.answer; nhap xong file .md duoc chuyen vao data/backup/);
             --set <set_id> --answer-template [--out FILE]   tao answer-v<luot ke tiep>.md mau (--out x.csv: file CSV)
             (tat ca hoac khong gi; bo qua dong trung; sao luu truoc khi ghi)

Thiet ke: CLAUDE.md (logic, hanh vi) va DATABASE.md (bang, truong, rang buoc).
Chi dung thu vien chuan. Chay: python pmp.py <lenh> --help

Tuy chon chung: --root DIR (thu muc du an), --dry-run (chi kiem tra, khong ghi),
--force (bo qua cac canh bao co the bo qua). Bien moi truong PMP_TODAY=YYYY-MM-DD
doi "hom nay" (dung cho test).
"""
import argparse
import csv
import io
import json
import math
import os
import re
import shutil
import sys
from datetime import date, datetime, timedelta

ROOT_DEFAULT = os.path.dirname(os.path.abspath(__file__))
if ROOT_DEFAULT not in sys.path:  # de `python -I pmp.py` van tim thay pmp_report / pmp_sr
    sys.path.insert(0, ROOT_DEFAULT)

import pmp_report  # noqa: E402
import pmp_sr  # noqa: E402
import pmp_tags  # noqa: E402
import pmp_terms  # noqa: E402

# Thu tu cot theo DATABASE.md muc 4.
SCHEMAS = {
    # attempts.csv do lenh `import` tao (3 cot cuoi de trong); lenh `error` dien trap_type, key_phrase, why_best
    # cho luot sai. Domain, task, tag cua tung cau nam o questions.csv (tham chieu bang question_ref).
    'attempts': ['date', 'session_id', 'round', 'question_ref', 'first_attempt', 'item_type', 'answer', 'correct',
                 'trap_type', 'key_phrase', 'why_best'],
    # On tap ngat quang (DATABASE.md muc 4.10-4.14)
    'sets': ['set_id', 'title', 'source', 'n_questions', 'minutes', 'status'],
    'questions': ['question_ref', 'set_id', 'q_no', 'select_n', 'correct_answer', 'tags', 'domain', 'task_code'],
    'review_sessions': ['session_id', 'set_id', 'round', 'date', 'scope', 'n_questions', 'n_correct'],
    'review_schedule': ['set_id', 'round', 'due_date', 'interval_days', 'status', 'session_id', 'note'],
    # Cac viec trong to-do ROADMAP anh da tich (DATABASE.md muc 4.17); chi `dashboard` ghi, tu dau tich trong dashboard.md
    'todo': ['key', 'done_date'],
    # On tap kien thuc theo tag (DATABASE.md muc 4.18-4.19): tags = danh muc; tag_reviews = nhat ky tung lan hoc/on
    # (dong hoc lan 1 co grade trong); `learned`, `learned_date` cua tag suy ra tu nhat ky (pmp_tags.join_learning):
    # ngay hoc lan 1 = `date` cua dong hoc lan 1
    'tags': ['tag_id', 'keyword', 'file', 'audio', 'qtags'],
    'tag_reviews': ['tag_id', 'learned', 'date', 'grade', 'next_date'],
    # On thuat ngu PMP (DATABASE.md muc 4.20-4.21): terms = tu dien + ghi chu (tinh, anh sua tay thoai mai);
    # term_reviews = MOT dong moi term (moc dang cho, lan on gan nhat, han ke tiep, ket qua tung lan), chi lenh `terms` ghi
    'terms': ['term_id', 'term', 'vietnamese', 'context'],
    'term_reviews': ['term_id', 'stage', 'last_reviewed_at', 'next_review_at', 'results'],
}
TABLE_FILES = {
    'attempts': 'attempts.csv',
    'plan': 'plan.csv',
    'eco_tasks': 'eco_tasks.csv',
    'sets': 'sets.csv',
    'questions': 'questions.csv',
    'review_sessions': 'review_sessions.csv',
    'review_schedule': 'review_schedule.csv',
    'tag_map': 'tag_map.csv',
    'todo': 'todo.csv',
    'tags': 'tags.csv',
    'tag_reviews': 'tag_reviews.csv',
    'terms': 'terms.csv',
    'term_reviews': 'term_reviews.csv',
}

TRAP_CODES = pmp_report.TRAP_CODES  # R1-R5: nguyên nhân trả lời sai, lưu ở attempts.trap_type


class CliError(Exception):
    """Loi dung chuong trinh voi thong bao ro rang (khong in traceback)."""


# ------------------------------------------------------------------ tien ich
def today():
    env = os.environ.get('PMP_TODAY')
    if env:
        return date.fromisoformat(env)
    return date.today()


def vn(d):
    return d.strftime('%d/%m/%Y')


def fmt_num(x):
    return '%g' % x


def one_line(s):
    return re.sub(r'\s+', ' ', s).strip()


def setup_stdio():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except (AttributeError, ValueError):
            pass


# ----------------------------------------------------------------- doc / ghi
def check_header(path, fields):
    with open(path, 'r', encoding='utf-8-sig', newline='') as f:
        first = next(csv.reader(f), [])
    if first != fields:
        raise CliError(
            '%s: tiêu đề cột không khớp thiết kế.\n  kỳ vọng: %s\n  thực tế: %s\n'
            'Không ghi thêm để tránh làm lệch dữ liệu; sửa file hoặc đối chiếu DATABASE.md.'
            % (os.path.basename(path), ','.join(fields), ','.join(first)))


def read_rows(path, fields=None):
    """Doc file CSV thanh list dict; file chua co thi tra list rong."""
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    if fields is not None:
        check_header(path, fields)
    with open(path, 'r', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def append_row(path, fields, row):
    values = ['' if row.get(k) is None else row.get(k) for k in fields]
    exists = os.path.exists(path) and os.path.getsize(path) > 0
    if exists:
        check_header(path, fields)
        with open(path, 'rb') as f:
            f.seek(-1, os.SEEK_END)
            needs_newline = f.read(1) != b'\n'
        with open(path, 'a', encoding='utf-8', newline='') as f:
            if needs_newline:
                f.write('\n')
            csv.writer(f, lineterminator='\n').writerow(values)
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(fields)
            w.writerow(values)


def append_rows(path, fields, rows):
    """Them nhieu dong vao cuoi file (tao file voi tieu de + BOM neu chua co)."""
    for r in rows:
        append_row(path, fields, r)


def backup_file(ctx, path):
    """Sao luu vao data/backup/<ngay>/ truoc khi sua tai cho (DATABASE.md muc 6)."""
    if not os.path.exists(path):
        return None
    folder = os.path.join(ctx.data, 'backup', ctx.today.isoformat())
    os.makedirs(folder, exist_ok=True)
    name = os.path.basename(path)
    target = os.path.join(folder, name)
    if os.path.exists(target):
        stem, ext = os.path.splitext(name)
        target = os.path.join(folder, '%s-%s%s' % (stem, datetime.now().strftime('%H%M%S'), ext))
    shutil.copy2(path, target)
    return target


def rewrite_rows(ctx, path, fields, rows):
    backup = backup_file(ctx, path)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(fields)
        for r in rows:
            w.writerow(['' if r.get(k) is None else r.get(k) for k in fields])
    os.replace(tmp, path)
    return backup


# ------------------------------------------------------------------- ngu canh
class Ctx(object):
    def __init__(self, root, dry_run=False, force=False):
        self.root = os.path.abspath(root)
        self.data = os.path.join(self.root, 'data')
        self.dry_run = dry_run
        self.force = force
        self.today = today()
        self.interactive = sys.stdin.isatty() and sys.stdout.isatty()
        cfg_path = os.path.join(self.root, 'config.json')
        if not os.path.exists(cfg_path):
            raise CliError('Không thấy config.json trong %s' % self.root)
        with open(cfg_path, encoding='utf-8') as f:
            self.cfg = json.load(f)
        tasks_path = self.path('eco_tasks')
        if not os.path.exists(tasks_path):
            raise CliError('Không thấy data/eco_tasks.csv; cần có trước khi nhập liệu.')
        self.tasks = dict((r['task_code'], r) for r in read_rows(tasks_path))
        self.plan = dict((r['date'], r) for r in read_rows(self.path('plan')))

    def path(self, table):
        return os.path.join(self.data, TABLE_FILES[table])

    def rel(self, table):
        return 'data/' + TABLE_FILES[table]

    def table(self, name):
        rows = read_rows(self.path(name), SCHEMAS.get(name))
        if name == 'tags':          # kem learned, learned_date suy ra tu nhat ky tag_reviews.csv
            rows = pmp_tags.join_learning(rows, read_rows(self.path('tag_reviews'), SCHEMAS['tag_reviews']))
        return rows

    def save_new(self, table, row):
        if self.dry_run:
            print('[dry-run] Sẽ ghi vào %s: %s' % (self.rel(table), row_preview(table, row)))
            return
        append_row(self.path(table), SCHEMAS[table], row)
        print('Đã ghi vào %s: %s' % (self.rel(table), row_preview(table, row)))


def row_preview(table, row):
    return ', '.join('%s=%s' % (k, row[k]) for k in SCHEMAS[table] if row.get(k) not in (None, ''))


# ------------------------------------------------------------------ phan tich
class F(object):
    """Mot truong nhap: ten, co --flag, ham parse(ctx, raw), cau hoi, bat buoc/mac dinh."""

    def __init__(self, name, flag, parse, prompt, required=True, default=None, help=None):
        self.name = name
        self.flag = flag
        self.parse = parse
        self.prompt = prompt
        self.required = required
        self.default = default
        self.help = help or prompt


def p_date(ctx, raw):
    try:
        d = date.fromisoformat(raw)
    except ValueError:
        raise ValueError('ngày phải có dạng YYYY-MM-DD, ví dụ %s' % ctx.today.isoformat())
    if d > ctx.today:
        raise ValueError('ngày %s ở tương lai (hôm nay là %s)' % (d.isoformat(), ctx.today.isoformat()))
    return d


def p_int(lo, hi):
    def parse(ctx, raw):
        try:
            v = int(raw)
        except ValueError:
            raise ValueError('"%s" không phải số nguyên' % raw)
        if not lo <= v <= hi:
            raise ValueError('%d ngoài khoảng %d-%d' % (v, lo, hi))
        return v
    return parse


def p_float(lo, hi, unit=''):
    def parse(ctx, raw):
        try:
            v = float(raw.replace(',', '.').rstrip('%'))
        except ValueError:
            raise ValueError('"%s" không phải số' % raw)
        if not lo <= v <= hi:
            raise ValueError('%s%s ngoài khoảng %s-%s%s' % (fmt_num(v), unit, fmt_num(lo), fmt_num(hi), unit))
        return v
    return parse


def p_choice(options, upper=False):
    def parse(ctx, raw):
        v = raw.upper() if upper else raw.lower()
        if v not in options:
            raise ValueError('"%s" không hợp lệ; chọn một trong: %s' % (raw, ', '.join(options)))
        return v
    return parse


def p_text(raw_ctx=None):
    def parse(ctx, raw):
        return one_line(raw)
    return parse


def p_ref(ctx, raw):
    v = one_line(raw)
    if re.search(r'\s', v) or len(v) > 80:
        raise ValueError('mã câu không chứa khoảng trắng, dài tối đa 80 ký tự (ví dụ domain-people-Q6)')
    return v


def p_source(ctx, raw):
    v = raw.strip().lower()
    if not re.match(r'^[a-z0-9][a-z0-9_]*$', v):
        raise ValueError('tên nguồn chỉ gồm chữ thường, số, gạch dưới (ví dụ study_hall, prepcast, tia, lms)')
    return v


def split_codes(raw):
    seen = []
    for c in re.split(r'[;,\s]+', raw.upper()):
        if c and c not in seen:
            seen.append(c)
    return seen


def p_task(ctx, raw):
    codes = split_codes(raw)
    if len(codes) != 1 or codes[0] not in ctx.tasks:
        raise ValueError('"%s" không phải một mã task hợp lệ (%s)' % (raw, ', '.join(list(ctx.tasks))))
    return codes[0]


def p_tasks(ctx, raw):
    codes = split_codes(raw)
    bad = [c for c in codes if c not in ctx.tasks]
    if bad:
        raise ValueError('mã task không có trong eco_tasks.csv: %s (hợp lệ: %s)'
                         % (', '.join(bad), ', '.join(list(ctx.tasks))))
    return ';'.join(codes)


def resolve(ctx, fields, ns):
    """Gom gia tri tu co dong lenh (hoac hoi tung truong neu dang o terminal)."""
    vals, errs = {}, []
    for f in fields:
        raw = getattr(ns, f.name, None)
        if raw is None and f.default is not None:
            raw = f.default(ctx) if callable(f.default) else f.default
        if raw is None and ctx.interactive:
            hint = '' if f.required else ' (Enter để bỏ qua)'
            try:
                raw = input('%s%s: ' % (f.prompt, hint)).strip() or None
            except EOFError:
                raw = None
        if raw is None or str(raw).strip() == '':
            if f.required:
                errs.append('thiếu --%s (%s)' % (f.flag, f.prompt))
            vals[f.name] = None
            continue
        try:
            vals[f.name] = f.parse(ctx, str(raw).strip())
        except ValueError as e:
            errs.append('--%s: %s' % (f.flag, e))
            vals[f.name] = None
    return vals, errs


def add_args(sp, fields):
    for f in fields:
        sp.add_argument('--' + f.flag, dest=f.name, default=None, metavar='GIÁ_TRỊ', help=f.help)


def fail(errs):
    for e in errs:
        print('Lỗi: %s' % e, file=sys.stderr)
    return 1


def warn(msg):
    print('Cảnh báo: %s' % msg)


def date_default(ctx):
    return ctx.today.isoformat()


# ---------------------------------------------------------------------- error
def p_trap_codes(ctx, raw):
    """Một hoặc nhiều mã R1-R5 (cách nhau `;`, `,` hoặc khoảng trắng); trả về chuỗi `R2;R4` sắp theo mã."""
    codes = split_codes(raw)
    bad = [c for c in codes if c not in TRAP_CODES]
    if not codes or bad:
        raise ValueError('mã nguyên nhân phải là %s (nhận: "%s")' % (', '.join(TRAP_CODES), raw))
    return ';'.join(sorted(codes))


ERROR_FIELDS = [
    F('ref', 'ref', p_ref, 'Mã câu sai, ví dụ domain-people-Q6'),
    F('trap', 'trap', p_trap_codes, 'Nguyên nhân sai (một hoặc nhiều mã R1-R5)',
      help='Nguyên nhân sai, nhiều mã cách nhau dấu phẩy: ' + '; '.join('%s=%s' % kv for kv in TRAP_CODES.items())),
    F('phrase', 'phrase', p_text(), 'Cụm từ then chốt đã bỏ sót hoặc đã lừa mình (bắt buộc khi có R4/R5)',
      required=False),
    F('why', 'why', p_text(), 'Vì sao đáp án đúng nhất ở đúng thời điểm đó',
      help='Vì sao đáp án đúng là đúng nhất tại thời điểm đề hỏi (dòng "Câu hỏi thực chất là gì?")'),
    F('round', 'round', p_int(1, 99), 'Lượt làm (mặc định: lượt mới nhất của câu này)', required=False,
      help='Lượt làm (round) của câu; bỏ trống thì lấy lượt mới nhất'),
]


def cmd_error(ctx, ns):
    """Ghi nguyên nhân sai vào CHÍNH dòng attempts.csv của lượt sai (trap_type, key_phrase, why_best); không còn
    bảng errors riêng. Sửa tại chỗ nên có sao lưu vào data/backup/<ngày>/."""
    vals, errs = resolve(ctx, ERROR_FIELDS, ns)
    traps = vals['trap'].split(';') if vals['trap'] else []
    if traps and ('R4' in traps or 'R5' in traps) and not vals['phrase']:
        errs.append('R4/R5 cần --phrase: từ khóa trong đề hoặc trong lựa chọn đã lừa anh.')
    if errs:
        return fail(errs)
    ref = vals['ref']
    rows = ctx.table('attempts')
    mine = [r for r in rows if r['question_ref'] == ref]
    if not mine:
        return fail(['mã câu "%s" chưa có trong attempts.csv; nhập (import) kết quả làm bài trước.' % ref])
    if vals['round'] is not None:
        picked = [r for r in mine if r['round'] == str(vals['round'])]
        if not picked:
            return fail(['câu "%s" không có lượt %d (các lượt đã có: %s).'
                         % (ref, vals['round'], ', '.join(r['round'] for r in mine))])
        target = picked[-1]
    else:
        target = max(mine, key=lambda r: int(r['round'] or 0))
    if target['correct'] != '0':
        return fail(['câu "%s" lượt %s làm đúng; chỉ lượt sai mới có nguyên nhân (trap_type, key_phrase, why_best).'
                     % (ref, target['round'])])
    if (target['trap_type'] or target['why_best'] or target['key_phrase']) and not ctx.force:
        return fail(['câu "%s" lượt %s đã có nguyên nhân (%s); dùng --force nếu muốn ghi đè.'
                     % (ref, target['round'], target['trap_type'] or 'chưa có mã')])
    new = {'trap_type': vals['trap'], 'key_phrase': vals['phrase'] or '', 'why_best': vals['why']}
    label = '%s lượt %s' % (ref, target['round'])
    if ctx.dry_run:
        print('[dry-run] Sẽ ghi vào %s cho %s: %s' % (ctx.rel('attempts'), label,
                                                        ', '.join('%s=%s' % kv for kv in new.items() if kv[1])))
        return 0
    target.update(new)
    backup = rewrite_rows(ctx, ctx.path('attempts'), SCHEMAS['attempts'], rows)
    print('Đã ghi vào %s cho %s: %s' % (ctx.rel('attempts'), label,
                                       ', '.join('%s=%s' % kv for kv in new.items() if kv[1])))
    print('Nguyên nhân: ' + '; '.join('%s %s' % (t, TRAP_CODES[t]) for t in traps) + '.')
    print('Bản sao lưu: %s' % os.path.relpath(backup, ctx.root))
    return 0


# ------------------------------------------------------------ sets / review
def p_set_id(ctx, raw):
    v = raw.strip().lower()
    if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$', v) or len(v) > 40:
        raise ValueError('tên bài test (= tên thư mục trong question-bank/) chỉ gồm chữ thường, số, dấu gạch ngang '
                         '(ví dụ domain-people, studyhall-01)')
    return v


SET_DOMAINS = ['people', 'process', 'be', 'mixed']
SET_FIELDS = [
    F('id', 'id', p_set_id, 'Tên bài test (= tên thư mục), ví dụ domain-people'),
    F('title', 'title', p_text(), 'Tên hiển thị (mặc định bằng tên bài test)', required=False),
    F('source', 'source', p_source, 'Nguồn đề (lms, study_hall...)'),
    F('n', 'n', p_int(1, 1000), 'Số câu của bài test'),
    F('minutes', 'minutes', p_int(1, 600), 'Số phút của bài test (bỏ trống = ước tính từ số câu)', required=False),
]
BANK_DOMAINS = {'domain-people': 'people', 'domain-process': 'process', 'domain-business': 'be'}


def question_numbers(path):
    """Cac so N cua tieu de '## Question N' trong question.md (theo thu tu xuat hien)."""
    nums = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            m = re.match(r'^##\s+Question\s+(\d+)\s*$', line)
            if m:
                nums.append(int(m.group(1)))
    return nums


def cmd_sets(ctx, ns):
    if ns.action == 'check':
        return sets_check(ctx)
    rows = ctx.table('sets')
    known = dict((r['set_id'], r) for r in rows)
    if ns.action == 'list':
        if not rows:
            print('Chưa có bài test nào trong sets.csv. Chạy `python pmp.py sets scan` để đăng ký các thư mục trong question-bank/.')
            return 0
        sched = ctx.table('review_schedule')
        sess = ctx.table('review_sessions')
        for r in rows:
            full = [s for s in sess if s['set_id'] == r['set_id'] and s['scope'] == 'full']
            pending = sorted([s for s in sched if s['set_id'] == r['set_id'] and s['status'] == 'pending'],
                             key=lambda s: s['due_date'])
            nxt = 'lượt %s hạn %s' % (pending[0]['round'], vn(date.fromisoformat(pending[0]['due_date']))) \
                if pending else ('chưa làm lượt nào' if not full else '-')
            print('%-16s %-9s %3s câu  đã làm %d lượt  %s' % (r['set_id'], r['status'], r['n_questions'], len(full), nxt))
        return 0
    if ns.action == 'add':
        vals, errs = resolve(ctx, SET_FIELDS, ns)
        if vals.get('id') and vals['id'] in known:
            errs.append('bài test "%s" đã có trong sets.csv.' % vals['id'])
        if errs:
            return fail(errs)
        ctx.save_new('sets', {'set_id': vals['id'], 'title': vals['title'] or vals['id'], 'source': vals['source'],
                              'n_questions': vals['n'], 'minutes': vals['minutes'] or est_minutes(ctx, vals['n']),
                              'status': 'active'})
        return 0
    # scan: moi thu muc trong question-bank/ co question.md la mot bai test; set_id = ten thu muc
    qb = os.path.join(ctx.root, 'question-bank')
    if not os.path.isdir(qb):
        return fail(['không thấy thư mục question-bank trong %s' % ctx.root])
    qrows = ctx.table('questions')
    added = added_q = 0
    for entry in sorted(os.listdir(qb)):
        qfile = os.path.join(qb, entry, 'question.md')
        if not os.path.isfile(qfile):
            continue
        try:
            sid = p_set_id(ctx, entry)
        except ValueError as e:
            warn('thư mục %s: %s; đổi tên thư mục rồi quét lại.' % (entry, e))
            continue
        if sid != entry:
            warn('thư mục %s: tên bài test chỉ gồm chữ thường; đổi thành %s rồi quét lại.' % (entry, sid))
            continue
        nums = question_numbers(qfile)
        n = len(nums)
        if sid in known:
            if str(n) != known[sid]['n_questions']:
                warn('bài test %s có %d câu trong question.md nhưng sets.csv ghi %s; sửa tay nếu đúng.'
                     % (sid, n, known[sid]['n_questions']))
        else:
            ctx.save_new('sets', {
                'set_id': sid, 'title': sid, 'source': 'lms', 'n_questions': n, 'minutes': est_minutes(ctx, n),
                'status': 'active'})
            added += 1
        have = set(int(r['q_no']) for r in qrows if r['set_id'] == sid and (r['q_no'] or '').isdigit())
        new_q = [{'question_ref': '%s-Q%d' % (sid, q), 'set_id': sid, 'q_no': q, 'select_n': '', 'correct_answer': '',
                  'tags': '', 'domain': '', 'task_code': ''} for q in nums if q not in have]
        if new_q:
            if not ctx.dry_run:
                append_rows(ctx.path('questions'), SCHEMAS['questions'], new_q)
            print('%s %d dòng vào %s cho bài test %s (điền select_n và correct_answer).'
                  % ('Sẽ thêm' if ctx.dry_run else 'Đã thêm', len(new_q), ctx.rel('questions'), sid))
            added_q += len(new_q)
    if added:
        print('%s %d bài test mới.' % ('Sẽ đăng ký' if ctx.dry_run else 'Đã đăng ký', added))
    elif not added_q:
        print('Không có bài test mới để đăng ký.')
    return 0


REVIEW_FIELDS = [
    F('set', 'set', p_set_id, 'Tên bài test, ví dụ domain-people'),
    F('correct', 'correct', p_int(0, 1000), 'Số câu đúng'),
    F('n', 'n', p_int(1, 1000), 'Số câu đã làm (bỏ trống = cả đề)', required=False),
    F('scope', 'scope', p_choice(['full', 'missed_only']), 'Phạm vi (full hoặc missed_only)',
      required=False, default='full', help='full = cả đề (mặc định); missed_only = chỉ các câu sai lượt trước'),
    F('date', 'date', p_date, 'Ngày làm (YYYY-MM-DD)', default=date_default),
]
def est_minutes(ctx, n_questions):
    return int(math.ceil(n_questions * ctx.cfg['target_sec_per_q'] / 60.0))


def cmd_review(ctx, ns):
    vals, errs = resolve(ctx, REVIEW_FIELDS, ns)
    if errs:
        return fail(errs)
    cfg = ctx.cfg
    sid, scope, d, correct = vals['set'], vals['scope'], vals['date'], vals['correct']
    sets = ctx.table('sets')
    s = next((r for r in sets if r['set_id'] == sid), None)
    if s is None:
        return fail(['chưa có đề "%s" trong sets.csv; chạy `sets scan` hoặc `sets add` trước.' % sid])
    if s['status'] == 'retired' and not ctx.force:
        return fail(['đề "%s" đang ở trạng thái %s; dùng --force nếu vẫn muốn ghi thêm.' % (sid, s['status'])])
    set_n = int(s['n_questions'])
    n = vals['n']
    if scope == 'full':
        n = set_n if n is None else n
        if n != set_n and not ctx.force:
            return fail(['scope full phải làm đủ %d câu của đề (nhận %d); dùng --scope missed_only nếu chỉ làm lại '
                         'câu sai, hoặc --force.' % (set_n, n)])
    else:
        if n is None:
            return fail(['scope missed_only cần --n (số câu đã làm lại).'])
        if n > set_n:
            return fail(['--n %d lớn hơn số câu của đề (%d).' % (n, set_n)])
    if correct > n:
        return fail(['--correct %d lớn hơn số câu đã làm (%d).' % (correct, n)])

    return record_set_round(ctx, s, sets, scope, correct, n, d)


def record_set_round(ctx, s, sets, scope, correct, n, d):
    """Ghi mot luot lam bai test (session + lich lan sau). Dung chung cho `review` va `import --set`.
    Tra ve 0 neu xong, 1 neu loi (da in thong bao)."""
    cfg = ctx.cfg
    sid = s['set_id']
    set_n = int(s['n_questions'])
    sessions = ctx.table('review_sessions')
    sched = ctx.table('review_schedule')
    mine = [r for r in sessions if r['set_id'] == sid]
    full_rounds = [int(r['round']) for r in mine if r['scope'] == 'full']
    if scope == 'full':
        round_no = max(full_rounds) + 1 if full_rounds else 1
        if any(r['scope'] == 'full' and r['date'] == d.isoformat() for r in mine) and not ctx.force:
            return fail(['đã có một lượt làm đủ đề %s ngày %s; dùng --force nếu thật sự làm thêm lượt nữa.' % (sid, vn(d))])
        session_id = '%s-r%d' % (sid, round_no)
    else:
        if not full_rounds:
            return fail(['đề "%s" chưa có lượt làm đủ đề nào; ghi lượt đầu (scope full) trước.' % sid])
        round_no = max(full_rounds)
        k = sum(1 for r in mine if r['scope'] == 'missed_only' and int(r['round']) == round_no) + 1
        session_id = '%s-r%dm%d' % (sid, round_no, k)
    session = {'session_id': session_id, 'set_id': sid, 'round': round_no, 'date': d.isoformat(), 'scope': scope,
               'n_questions': n, 'n_correct': correct}
    score = 100.0 * correct / n
    head = 'Lượt %d%s của %s: %d/%d (%s%%)' % (round_no, ' (chỉ câu sai)' if scope == 'missed_only' else '', sid,
                                                correct, n, fmt_num(round(score, 1)))

    if scope == 'missed_only':
        ctx.save_new('review_sessions', session)
        print(head + '. Lượt chỉ làm lại câu sai không đổi lịch làm lại cả đề.')
        return 0

    gaps = cfg['set_review_gaps_days']
    pending = sorted([r for r in sched if r['set_id'] == sid and r['status'] == 'pending'], key=lambda r: int(r['round']))
    due_row = pending[0] if pending else None
    notes = []
    if due_row is not None:
        due_d = date.fromisoformat(due_row['due_date'])
        diff = (d - due_d).days
        if int(due_row['round']) != round_no:
            warn('lịch đang chờ lượt %s nhưng đây là lượt %d.' % (due_row['round'], round_no))
        due_row['status'] = 'done'
        due_row['session_id'] = session_id
        if diff:
            due_row['note'] = (due_row['note'] + '; ' if due_row['note'] else '') + (
                'làm trễ %d ngày' % diff if diff > 0 else 'làm sớm %d ngày' % -diff)
            notes.append('so với hạn %s: %s %d ngày' % (vn(due_d), 'trễ' if diff > 0 else 'sớm', abs(diff)))
    need = pmp_sr.next_interval(gaps, round_no - 1)
    prev = [date.fromisoformat(r['date']) for r in mine if r['scope'] == 'full' and int(r['round']) == round_no - 1]
    if need and prev and (d - max(prev)).days < need:
        warn('lượt %d chỉ cách lượt %d có %d ngày (quy định ít nhất %d ngày); vẫn ghi.'
             % (round_no, round_no - 1, (d - max(prev)).days, need))
    interval = pmp_sr.next_interval(gaps, round_no)
    new_rows, status_changed = [], False
    msg = head
    if notes:
        msg += ' (' + '; '.join(notes) + ')'
    if interval is None:
        if s['status'] == 'active':
            s['status'] = 'mastered'
            status_changed = True
        msg += ('. Đã đủ %d lượt, không xếp lịch nữa; nếu thấy còn yếu, anh chủ động làm thêm lượt rồi ghi như bình thường.'
                % (len(gaps) + 1))
    else:
        cutoff = date.fromisoformat(cfg['review_cutoff_date'])
        if d >= cutoff:
            msg += '. Đã tới hạn cuối làm lại (%s), không xếp thêm lượt.' % vn(cutoff)
        else:
            load = {}
            for r in sched:
                if r['status'] == 'pending' and r is not due_row and r['due_date']:
                    dd = date.fromisoformat(r['due_date'])
                    load[dd] = load.get(dd, 0) + 1
            # plan.csv không còn phút kế hoạch: ngày dự phòng coi như 0 phút (không xếp đề vào), ngày khác không giới hạn giờ
            plan_minutes = dict((date.fromisoformat(k), 0) for k, v in ctx.plan.items() if v['is_buffer'] == '1')
            due, shift_notes = pmp_sr.place_due(
                d + timedelta(days=interval), int(s.get('minutes') or 0) or est_minutes(ctx, set_n), cutoff, cfg['set_review_max_per_day'],
                cfg['set_review_max_shift_days'], load, plan_minutes)
            if due is None:
                msg += '. Không xếp được lượt sau: %s.' % '; '.join(shift_notes)
            else:
                note_parts = ['cách lượt %d ít nhất %d ngày' % (round_no, interval)] + shift_notes
                if round_no == 1 and score < cfg['set_review_low_pct']:
                    note_parts.append('điểm lượt 1 dưới %d%%: nên xem lại kiến thức trước khi làm lại'
                                      % cfg['set_review_low_pct'])
                new_rows.append({'set_id': sid, 'round': round_no + 1, 'due_date': due.isoformat(),
                                 'interval_days': interval, 'status': 'pending', 'session_id': '',
                                 'note': '; '.join(note_parts)})
                msg += '. Lượt %d hạn %s (cách lượt %d ít nhất %d ngày)' % (round_no + 1, vn(due), round_no, interval)
                if shift_notes:
                    msg += ' [%s]' % '; '.join(shift_notes)
                msg += '.'
    if ctx.dry_run:
        print('[dry-run] ' + msg)
        return 0
    ctx.save_new('review_sessions', session)
    if due_row is not None or new_rows:
        rewrite_rows(ctx, ctx.path('review_schedule'), SCHEMAS['review_schedule'], sched + new_rows)
    if status_changed:
        rewrite_rows(ctx, ctx.path('sets'), SCHEMAS['sets'], sets)
    print(msg)
    return 0


# ------------------------------------------------------------------- plan
WEEKDAYS = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']


def cmd_plan(ctx, ns):
    try:
        count = int(ns.show)
        if count < 1 or count > 60:
            raise ValueError
    except ValueError:
        return fail(['--show phải là số nguyên từ 1 đến 60.'])
    days = [r for r in ctx.plan.values() if date.fromisoformat(r['date']) >= ctx.today][:count]
    if not days:
        print('Không còn ngày nào trong kế hoạch từ %s.' % vn(ctx.today))
        return 0
    sched = [r for r in ctx.table('review_schedule') if r['status'] == 'pending']
    print('Kế hoạch %d ngày tới (từ %s):' % (len(days), vn(ctx.today)))
    for r in days:
        d = date.fromisoformat(r['date'])
        tag = ' [%s]' % r['checkpoint'] if r['checkpoint'] else ''
        tag += ' [dự phòng]' if r['is_buffer'] == '1' else ''
        print('%s %s D%s %s%s%s' % (vn(d)[:5], WEEKDAYS[d.weekday()], r['day_no'], r['phase'],
                                    tag, ' - ' + r['milestone'] if r['milestone'] else ''))
        for s in sched:
            if s['due_date'] == r['date']:
                print('    Làm lại đề %s lượt %s (hạn hôm nay)' % (s['set_id'], s['round']))
    overdue = [s for s in sched if date.fromisoformat(s['due_date']) < ctx.today]
    for s in overdue:
        print('Quá hạn: đề %s lượt %s (hạn %s)' % (s['set_id'], s['round'], vn(date.fromisoformat(s['due_date']))))
    return 0


# --------------------------------------------------------------------- report
SUGGESTION_FILE = os.path.join('out', 'suggestion.md')


def read_suggestion(ctx):
    """Doc out/suggestion.md (do tac vu Daily PMP viet): dong dau `date: YYYY-MM-DD`, roi cac muc `## Tieu de`
    va cac dong `- y`. Tra ve {'date', 'sections': [{'title', 'items'}]} hoac None neu chua co / sai mau."""
    path = os.path.join(ctx.root, SUGGESTION_FILE)
    if not os.path.isfile(path):
        return None
    try:
        with open(path, encoding='utf-8-sig') as f:
            lines = [ln.rstrip() for ln in f.read().splitlines()]
    except (OSError, UnicodeDecodeError):
        return None
    when, sections = None, []
    for ln in lines:
        text = ln.strip()
        if not text:
            continue
        m = re.match(r'^date:\s*(\d{4}-\d{2}-\d{2})$', text)
        if m and when is None:
            when = m.group(1)
        elif text.startswith('## '):
            sections.append({'title': text[3:].strip(), 'items': []})
        else:
            if not sections:
                sections.append({'title': '', 'items': []})
            sections[-1]['items'].append(re.sub(r'^[-*]\s+', '', text))
    try:
        date.fromisoformat(when or '')
    except ValueError:
        return None
    return {'date': when, 'sections': [x for x in sections if x['items']]}


DASHBOARD_FILE = os.path.join('out', 'dashboard.md')
# Dong to-do trong dashboard.md: `- [ ] ... <!--todo:KHOA-->` (do pmp_dashboard sinh; anh doi `[ ]` thanh `[x]` de tich)
TODO_LINE = re.compile(r'^\s*[-*+]\s+\[([ xX])\]\s.*<!--todo:(\S+?)-->\s*$')


def read_dashboard_ticks(path):
    """{khoa: da tich?} cho moi dong to-do trong dashboard.md hien co (file chua co hay khong doc duoc thi rong)."""
    ticks = {}
    try:
        with open(path, encoding='utf-8-sig') as f:
            for ln in f:
                m = TODO_LINE.match(ln.rstrip('\r\n'))
                if m:
                    ticks[m.group(2)] = m.group(1) in 'xX'
    except (OSError, UnicodeDecodeError):
        pass
    return ticks


def load_ticks(ctx, md_path=None):
    """Viec da tich cua to-do: (hop nhat, da luu). Da luu = data/todo.csv. Hop nhat = da luu + dau tich anh vua go trong
    dashboard.md (`[x]` them khoa voi ngay hom nay; `[ ]` o dong dang co trong CSV nghia la anh bo tich, xoa khoa).
    Chi doc; `dashboard` moi ghi ket qua hop nhat vao data/todo.csv."""
    stored = dict((r['key'], r['done_date']) for r in ctx.table('todo') if r['key'])
    ticks = dict(stored)
    for key, checked in read_dashboard_ticks(md_path or os.path.join(ctx.root, DASHBOARD_FILE)).items():
        if checked and key not in ticks:
            ticks[key] = ctx.today.isoformat()
        elif not checked and key in ticks:
            del ticks[key]
    return ticks, stored


def save_ticks(ctx, ticks):
    """Ghi lai data/todo.csv (nguyen tu: ghi file tam roi thay). Khong sao luu: day la trang thai tich cua giao dien, khong
    phai du lieu hoc (DATABASE.md muc 4.17)."""
    path = ctx.path('todo')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(SCHEMAS['todo'])
        for key in sorted(ticks):
            w.writerow([key, ticks[key]])
    os.replace(tmp, path)


def build_report_for(ctx, ticks=None):
    """Doc cac bang trong data/ (chi doc) va tinh bao cao day du. `ticks` la viec da tich (mac dinh: load_ticks)."""
    import pmp_report

    tables = {}
    for name in ('attempts', 'questions', 'sets', 'review_sessions', 'review_schedule', 'tags', 'tag_reviews'):
        tables[name] = ctx.table(name)
    inp = {
        'cfg': ctx.cfg, 'today': ctx.today,
        'tasks': list(ctx.tasks.values()), 'plan': list(ctx.plan.values()),
        'table_status': dict((k, len(v)) for k, v in tables.items()),
        'generated_at': datetime.now().isoformat(timespec='seconds'),
        'suggestion': read_suggestion(ctx),
        'todo_done': load_ticks(ctx)[0] if ticks is None else ticks,
    }
    inp.update(tables)
    return pmp_report.build_report(inp)


def cmd_report(ctx, ns):
    """Tinh so lieu va quy tac tu data/; CHI DOC data/, chi ghi out/report.json."""
    import pmp_report

    rep = build_report_for(ctx)
    print(pmp_report.render_summary(rep))
    if not ns.json:
        return 0
    out_path = ns.out if os.path.isabs(ns.out) else os.path.join(ctx.root, ns.out)
    if ctx.dry_run:
        print('[dry-run] Sẽ ghi %s' % os.path.relpath(out_path, ctx.root))
        return 0
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='') as f:
        json.dump(rep, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(tmp, out_path)
    print('Đã ghi %s' % os.path.relpath(out_path, ctx.root))
    return 0


# ------------------------------------------------------------------ import
def read_text_any(path):
    with open(path, 'rb') as f:
        raw = f.read()
    try:
        return raw.decode('utf-8-sig'), False
    except UnicodeDecodeError:
        return raw.decode('cp1252', errors='replace'), True


def parse_map_arg(text):
    """'Question ID=question_ref,Result=correct' -> {'Question ID': 'question_ref', ...}"""
    out = {}
    for part in (text or '').split(','):
        if not part.strip():
            continue
        if '=' not in part:
            raise ValueError('--map "%s" phải có dạng "tên cột=trường"' % part.strip())
        col, field = part.rsplit('=', 1)
        out[col.strip()] = field.strip()
    return out


def legacy_map(ctx):
    import pmp_import as imp
    out = {}
    for code, row in ctx.tasks.items():
        for label in (row.get('legacy_code') or '').split(';'):
            if label.strip():
                out[imp.norm_key(label)] = code
    return out


def print_import_errors(errors, limit=25):
    for line, msg in errors[:limit]:
        print('Lỗi %s: %s' % ('dòng %d' % line if line else 'chung', msg), file=sys.stderr)
    if len(errors) > limit:
        print('... và %d lỗi nữa.' % (len(errors) - limit), file=sys.stderr)


def import_summary(ctx, rows, stats, label):
    first = sum(1 for r in rows if str(r['first_attempt']) == '1')
    by_dom = {}
    for r in rows:
        dom = stats.get('question_info', {}).get(r['question_ref'], {}).get('domain') or r.get('domain', '')
        by_dom[dom] = by_dom.get(dom, 0) + 1
    doms = ', '.join('%s %d' % (k, by_dom[k]) for k in sorted(by_dom))
    print('%s %d dòng vào %s (lượt đầu %d, làm lại %d; theo domain: %s).' % (
        label, len(rows), ctx.rel('attempts'), first, len(rows) - first, doms or '-'))
    if stats.get('duplicates'):
        print('Bỏ qua %d dòng trùng với dữ liệu đã nhập (cùng mã câu, ngày, kết quả).' % stats['duplicates'])
    if stats.get('generated_refs'):
        warn('%d dòng không có mã câu nên script tự tạo mã từ nội dung dòng; nhập lại cùng file vẫn bị bỏ qua '
             'nhưng lệnh `error` không tìm thấy mã đó.' % stats['generated_refs'])
    if stats.get('domain_only'):
        print('Lưu ý: %d câu chỉ có domain, chưa có task nên không vào heatmap theo task '
              '(vẫn vào RI, R1 và calibration).' % stats['domain_only'])


def import_csv(ctx, ns, imp):
    errs = []
    if not ns.source:
        errs.append('thiếu --source (tên nguồn đề, ví dụ study_hall, prepcast, tia)')
    else:
        try:
            ns.source = p_source(ctx, ns.source)
        except ValueError as e:
            errs.append('--source: %s' % e)
    default_date = None
    if ns.date:
        try:
            default_date = p_date(ctx, ns.date)
        except ValueError as e:
            errs.append('--date: %s' % e)
    try:
        overrides = parse_map_arg(ns.map)
    except ValueError as e:
        overrides = {}
        errs.append(str(e))
    path = os.path.abspath(ns.file)
    if not os.path.isfile(path):
        errs.append('không thấy file %s' % ns.file)
    if errs:
        return fail(errs)
    text, fallback = read_text_any(path)
    if fallback:
        warn('file không phải UTF-8; đọc bằng cp1252, kiểm tra lại chữ có dấu.')
    first_line = text.split('\n', 1)[0]
    delim = max([',', ';', '\t'], key=lambda c: first_line.count(c))
    reader = csv.DictReader(io.StringIO(text), delimiter=delim)
    headers = reader.fieldnames or []
    rows = [r for r in reader if any((v or '').strip() for v in r.values() if isinstance(v, str))]
    if not headers or not rows:
        return fail(['file %s không có dòng dữ liệu nào.' % ns.file])
    colmap, map_errs = imp.detect_columns(headers, overrides)
    if 'correct' not in colmap:
        map_errs.append('không tìm thấy cột kết quả đúng/sai; chỉ rõ bằng --map "tên cột=correct" (các cột: %s)' % ', '.join(headers))
    if 'domain' not in colmap and 'task_code' not in colmap:
        map_errs.append('không tìm thấy cột domain hoặc task; chỉ rõ bằng --map "tên cột=domain" hoặc "tên cột=task_code"')
    if map_errs:
        return fail(map_errs)
    print('Cột nhận được: %s' % ', '.join('%s <- %s' % (f, c) for f, c in sorted(colmap.items())))

    existing, keys = {}, set()
    for r in ctx.table('attempts'):
        rnd = int(r['round'] or 1)
        existing.setdefault(r['question_ref'], []).append((r['date'], rnd))
        keys.add((r['question_ref'], r['date'], int(r['correct'])))
    env = {
        'source': ns.source, 'default_date': default_date, 'today': ctx.today,
        'valid_codes': set(ctx.tasks), 'task_domain': dict((k, v['domain']) for k, v in ctx.tasks.items()),
        'legacy': legacy_map(ctx), 'eco_version': ns.eco,
        'set_ids': [r['set_id'] for r in ctx.table('sets')],
        'sessions': set((r['set_id'], int(r['round'])) for r in ctx.table('review_sessions') if r['scope'] == 'full'),
        'existing': existing, 'existing_keys': keys,
    }
    out, errors, stats = imp.convert_csv(rows, colmap, env, SCHEMAS['attempts'])
    if errors and not ns.skip_invalid:
        print_import_errors(errors)
        print('Không ghi gì (%d dòng lỗi trên %d dòng). Sửa file, hoặc dùng --skip-invalid để bỏ qua các dòng lỗi.'
              % (len(errors), len(rows)), file=sys.stderr)
        return 1
    if errors:
        print_import_errors(errors)
        warn('đã bỏ qua %d dòng lỗi (--skip-invalid).' % len(errors))
    if not out:
        print('Không có dòng mới để nhập%s.' % (' (%d dòng trùng)' % stats['duplicates'] if stats['duplicates'] else ''))
        return 0
    if ctx.dry_run:
        import_summary(ctx, out, stats, '[dry-run] Sẽ ghi')
        return 0
    new_q = new_question_rows(ctx, out, stats.get('question_info', {}))
    backup_file(ctx, ctx.path('attempts'))
    append_rows(ctx.path('attempts'), SCHEMAS['attempts'], out)
    if new_q:
        append_rows(ctx.path('questions'), SCHEMAS['questions'], new_q)
        print('Đã thêm %d câu mới vào %s (domain, task của câu nằm ở đó).' % (len(new_q), ctx.rel('questions')))
    import_summary(ctx, out, stats, 'Đã ghi')
    return 0


def new_question_rows(ctx, out, info):
    """Dong questions.csv cho cac cau (theo question_ref) trong `out` chua co trong questions.csv.
    Domain, task lay tu dong nhap; set_id chi dien khi ma cau co dang <set_id>-Q<N> cua mot bai test da dang ky."""
    have = set(r['question_ref'] for r in ctx.table('questions'))
    set_ids = set(r['set_id'] for r in ctx.table('sets'))
    rows, seen = [], set()
    for r in out:
        ref = r['question_ref']
        if ref in have or ref in seen:
            continue
        seen.add(ref)
        m = re.match(r'^(.*)-Q(\d+)$', ref)
        sid, q_no = (m.group(1), m.group(2)) if m and m.group(1) in set_ids else ('', '')
        rows.append({'question_ref': ref, 'set_id': sid, 'q_no': q_no, 'select_n': '', 'correct_answer': '', 'tags': '',
                     'domain': info.get(ref, {}).get('domain', ''), 'task_code': info.get(ref, {}).get('task_code', '')})
    return rows


def bank_files(ctx, imp, sid):
    """Tra ve (duong_dan_question.md | None, {luot: duong_dan_answer-v{x}.md}) cua bai test `sid`
    (thu muc question-bank/<sid>/)."""
    folder = os.path.join(ctx.root, 'question-bank', sid)
    qpath = os.path.join(folder, 'question.md')
    if not os.path.isfile(qpath):
        return None, {}
    files = {}
    for name in os.listdir(folder):
        m = imp.ANSWER_FILE.match(name)
        if m:
            files[int(m.group(1))] = os.path.join(folder, name)
    return qpath, files


def load_bank(ctx, imp, s):
    """Doc question.md va questions.csv cua mot bai test trong sets.csv.
    Tra ve (qpath | None, files, mdq, qmeta, problems); problems = [(ten_file, [(so_dong | 0, thong_bao)])], rong neu hop le."""
    sid = s['set_id']
    qpath, files = bank_files(ctx, imp, sid)
    if qpath is None:
        return None, files, {}, {}, []
    problems = []
    mdq, qerrs = imp.parse_question_file(read_text_any(qpath)[0])
    if qerrs:
        problems.append((os.path.relpath(qpath, ctx.root).replace(os.sep, '/'), qerrs))
    qmeta, merrs = imp.read_questions(ctx.table('questions'), sid, set(ctx.tasks))
    if merrs:
        problems.append((ctx.rel('questions'), [(0, m) for m in merrs]))
    if not qerrs and not merrs:
        cerrs = imp.check_bank(s, qmeta, mdq)
        if cerrs:
            problems.append((ctx.rel('questions'), cerrs))
    return qpath, files, mdq, qmeta, problems


def print_bank_errors(name, errors, limit=25):
    """errors: [(so_dong | 0, thong_bao)] cua mot file (question-bank/ hoac questions.csv)."""
    for line, msg in errors[:limit]:
        print('Lỗi %s%s: %s' % (name, ' dòng %d' % line if line else '', msg), file=sys.stderr)
    if len(errors) > limit:
        print('... và %d lỗi nữa trong %s.' % (len(errors) - limit, name), file=sys.stderr)


def sheet_path(ctx, sid, round_no):
    """question-bank/<bai test>/answer-v<luot>.md: file tam anh dien dap an cua mot luot."""
    return os.path.join(ctx.root, 'question-bank', sid, 'answer-v%d.md' % round_no)


def write_answer_template(ctx, imp, s, round_no, d, out):
    """Tao file tam mau cho luot tiep theo. Mac dinh la question-bank/<bai test>/answer-v<luot>.md (## Question N + - My Answer:);
    --out FILE.csv thi tao file CSV q_no,answer nhu truoc. Khong ghi de file da co."""
    sid = s['set_id']
    as_csv = bool(out) and out.lower().endswith('.csv')
    target = os.path.abspath(out) if out else sheet_path(ctx, sid, round_no)
    rel = os.path.relpath(target, ctx.root).replace(os.sep, '/')
    if os.path.exists(target):
        return fail(['%s đã có. Điền đáp án trong file đó rồi chạy `python pmp.py import --set %s`; '
                     'không ghi đè file đã có.' % (rel, sid)])
    n = int(s['n_questions'])
    if ctx.dry_run:
        print('[dry-run] Sẽ tạo %s (%d câu, lượt %d, ngày %s).' % (rel, n, round_no, vn(d)))
        return 0
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with io.open(target, 'w', encoding='utf-8', newline='\n') as f:
        f.write(imp.answers_template(n) if as_csv else imp.answer_sheet_template(n))
    print('Đã tạo %s (%d câu, lượt %d). File tạm này không phải dữ liệu lưu trữ: sau khi nhập, đáp án nằm ở attempts.csv.'
          % (rel, n, round_no))
    if as_csv:
        print('Điền cột answer cho từng câu (A-F, nhiều đáp án cách nhau bằng ;), rồi chạy: '
              'python pmp.py import --set %s --answers %s --date %s' % (sid, rel, d.isoformat()))
    else:
        print('Điền "- My Answer:" cho từng câu (A-F, nhiều đáp án cách nhau bằng ; hoặc ,), rồi chạy: '
              'python pmp.py import --set %s --date %s' % (sid, d.isoformat()))
    return 0


def round_change_summary(old_rows, new_rows, round_no):
    """So voi luot truoc: sai->dung, dung->sai, van sai (va chon lai dung dap an sai cu)."""
    prev = dict((r['question_ref'], r) for r in old_rows)
    learned = regressed = still = same_wrong = 0
    for r in new_rows:
        p = prev.get(r['question_ref'])
        if p is None:
            continue
        was, now = int(p['correct']), int(r['correct'])
        if not was and now:
            learned += 1
        elif was and not now:
            regressed += 1
        elif not was and not now:
            still += 1
            if p['answer'] and p['answer'] == r['answer']:
                same_wrong += 1
    return ('So với lượt %d: sai→đúng %d câu, đúng→sai %d câu, vẫn sai %d câu (chọn lại đúng đáp án sai cũ ở %d câu).'
            % (round_no - 1, learned, regressed, still, same_wrong))


def assign_tasks_from_tag_map(ctx, imp, sid, tags, tag_map, qrows):
    """Gan task cho cac cau cua bai test `sid` con trong task_code trong questions.csv: task cua tag dau tien co trong
    tag_map.csv (DATABASE.md muc 4.15), domain theo domain cua task (hai cot luon khop nhau, muc 4.16).
    Sua tai cho qrows (cac dong questions.csv), tra ve so cau da gan; khong ghi file."""
    changed = 0
    for r in qrows:
        if r['set_id'] != sid or r['task_code']:
            continue
        for t in tags.get(int(r['q_no'] or 0), []):
            code = tag_map.get(imp.tag_key(t))
            if code:
                r['task_code'] = code
                r['domain'] = ctx.tasks[code]['domain']
                changed += 1
                break
    return changed


def import_set(ctx, ns, imp):
    sid = ns.set.strip().lower()
    sets = ctx.table('sets')
    s = next((r for r in sets if r['set_id'] == sid), None)
    if s is None:
        return fail(['chưa có bài test "%s" trong sets.csv; chạy `sets scan` trước.' % sid])
    qpath, files, mdq, qmeta, problems = load_bank(ctx, imp, s)
    if qpath is None:
        return fail(['không thấy file đề của %s (question-bank/%s/question.md).' % (sid, sid)])
    tags = dict((n, m['tags']) for n, m in qmeta.items())
    tag_rows = read_rows(ctx.path('tag_map'))
    tag_map, tag_errs = imp.read_tag_map(tag_rows, set(ctx.tasks))
    if tag_errs:
        return fail(tag_errs)

    if ns.tag_template:
        found = {}
        for q in sorted(tags):
            for t in tags[q]:
                found.setdefault(imp.tag_key(t), t)
        have = dict((imp.tag_key(r.get('tag', '')), r) for r in tag_rows)
        merged = [dict(r) for r in tag_rows]
        added = 0
        for key in sorted(found):
            if key not in have:
                merged.append({'tag': found[key], 'task_code': ''})
                added += 1
        if ctx.dry_run:
            print('[dry-run] Sẽ thêm %d tag vào %s (đã có %d).' % (added, ctx.rel('tag_map'), len(tag_rows)))
            return 0
        rewrite_rows(ctx, ctx.path('tag_map'), ['tag', 'task_code'], merged)
        print('Đã ghi %s: %d tag mới (tổng %d). Điền cột task_code (PE1.., PR1.., BE1..) cho các tag anh muốn gán task, '
              'rồi chạy `import --set %s --update-tasks`.' % (ctx.rel('tag_map'), added, len(merged), sid))
        return 0

    attempts = ctx.table('attempts')
    mine = [r for r in attempts if r['question_ref'].startswith(sid + '-Q')]
    if ns.update_tasks:
        if not tag_map:
            return fail(['%s chưa có tag nào được gán task; chạy `import --set %s --tag-template` rồi điền cột task_code.'
                         % (ctx.rel('tag_map'), sid)])
        qrows = ctx.table('questions')
        changed = assign_tasks_from_tag_map(ctx, imp, sid, tags, tag_map, qrows)
        if not changed:
            print('Không có câu nào cần cập nhật task.')
            return 0
        if ctx.dry_run:
            print('[dry-run] Sẽ gán task cho %d câu của %s.' % (changed, sid))
            return 0
        rewrite_rows(ctx, ctx.path('questions'), SCHEMAS['questions'], qrows)
        print('Đã gán task cho %d câu của %s trong %s (có sao lưu).' % (changed, sid, ctx.rel('questions')))
        return 0

    # ---- luot can nhap: luot ke tiep sau luot cuoi da co dong trong attempts.csv
    done = set(int(r['round'] or 1) for r in mine)
    next_round = max(done) + 1 if done else 1
    round_no = ns.round or next_round
    if round_no in done:
        return fail(['bài test %s đã có %d dòng của lượt %d trong attempts.csv; lượt đó đã được nhập rồi. Sửa dòng sai '
                     'trực tiếp trong attempts.csv (có sao lưu trước).' % (sid, sum(1 for r in mine if int(r['round'] or 1) == round_no), round_no)])
    if round_no != next_round:
        return fail(['lượt tiếp theo của bài test %s là lượt %d (đã nhập tới lượt %d); không nhập nhảy cóc lượt %d.'
                     % (sid, next_round, max(done) if done else 0, round_no)])
    d = ctx.today
    if ns.date:
        try:
            d = p_date(ctx, ns.date)
        except ValueError as e:
            return fail(['--date: %s' % e])
    if ns.answer_template:
        return write_answer_template(ctx, imp, s, round_no, d, ns.out)

    default_sheet = sheet_path(ctx, sid, round_no)
    answers_arg = ns.answers or (default_sheet if os.path.isfile(default_sheet) else None)
    if not answers_arg:
        return fail(['chưa có file đáp án lượt %d. Tạo file mẫu bằng: python pmp.py import --set %s --answer-template '
                     '(ra question-bank/%s/answer-v%d.md), điền đáp án rồi chạy lại; hoặc truyền --answers <file.md|file.csv>.'
                     % (round_no, sid, sid, round_no)])
    if problems:
        for name, errs in problems:
            print_bank_errors(name, errs)
        return fail(['bài test %s chưa hợp lệ (%d lỗi); sửa theo DATABASE.md mục 4.15–4.16 (hoặc chạy `sets check`) '
                     'rồi chạy lại. Không ghi gì.' % (sid, sum(len(e) for _, e in problems))])
    apath = os.path.abspath(answers_arg)
    if not os.path.isfile(apath):
        return fail(['không thấy file đáp án %s.' % answers_arg])
    aname = os.path.relpath(apath, ctx.root).replace(os.sep, '/') if apath.startswith(ctx.root) else apath
    is_sheet = apath.lower().endswith('.md')
    if is_sheet:
        picks, aerrs = imp.parse_answer_sheet(read_text_any(apath)[0])
    else:
        picks, aerrs = imp.parse_answers_csv(read_text_any(apath)[0])
    if aerrs:
        print_bank_errors(aname, aerrs)
        return fail(['%s sai định dạng hoặc chưa điền xong (%d lỗi). Không ghi gì.' % (aname, len(aerrs))])

    env = {'date': d, 'round': round_no, 'task_domain': dict((k, v['domain']) for k, v in ctx.tasks.items())}
    out, errors, stats = imp.answer_rows(s, qmeta, mdq, picks, tag_map, env, SCHEMAS['attempts'])
    if errors:
        print_bank_errors(aname, [(0, msg) for _, msg in errors])
        return fail(['%s không khớp với bài test %s (%d lỗi). Không ghi gì.' % (aname, sid, len(errors))])
    correct = sum(int(r['correct']) for r in out)
    n = len(out)
    sessions = ctx.table('review_sessions')
    sess = next((x for x in sessions if x['set_id'] == sid and x['scope'] == 'full' and int(x['round']) == round_no), None)
    if sess is not None and (int(sess['n_correct']) != correct or int(sess['n_questions']) != n) and not ctx.force:
        return fail(['lượt %d đã ghi %s/%s đúng trong review_sessions nhưng %s cho %d/%d; sửa số liệu cho khớp hoặc dùng --force.'
                     % (round_no, sess['n_correct'], sess['n_questions'], aname, correct, n)])
    if sess is not None and sess['date'] != d.isoformat():
        warn('review_sessions đã ghi ngày %s cho lượt %d nhưng các dòng câu hỏi sẽ ghi ngày %s (theo --date hoặc hôm nay).'
             % (vn(date.fromisoformat(sess['date'])), round_no, vn(d)))
    print('Lượt %d của %s (%s): %d đúng, %d sai trên %d câu.' % (round_no, sid, vn(d), correct, n - correct, n))
    if round_no > 1:
        print(round_change_summary([r for r in mine if int(r['round'] or 1) == round_no - 1], out, round_no))
    if stats['tags_without_map']:
        print('%d câu có tag nhưng chưa gán task (dùng --tag-template rồi --update-tasks để gán sau).' % stats['tags_without_map'])
    # task lay tu tag_map duoc ghi vao questions.csv ngay luc nhap (attempts.csv khong co cot task_code, report chi doc
    # questions.csv), de heatmap va R2 tinh duoc cac cau nay ma khong phai chay --update-tasks
    qrows = ctx.table('questions')
    assigned = assign_tasks_from_tag_map(ctx, imp, sid, tags, tag_map, qrows) if tag_map else 0
    if sess is None:
        rc = record_set_round(ctx, s, sets, 'full', correct, n, d)
        if rc:
            return rc
    if ctx.dry_run:
        import_summary(ctx, out, stats, '[dry-run] Sẽ ghi')
        if assigned:
            print('[dry-run] Sẽ ghi task theo %s cho %d câu chưa có task_code vào %s.'
                  % (ctx.rel('tag_map'), assigned, ctx.rel('questions')))
        return 0
    backup_file(ctx, ctx.path('attempts'))
    append_rows(ctx.path('attempts'), SCHEMAS['attempts'], out)
    import_summary(ctx, out, stats, 'Đã ghi')
    if assigned:
        rewrite_rows(ctx, ctx.path('questions'), SCHEMAS['questions'], qrows)
        print('Đã ghi task theo %s cho %d câu chưa có task_code vào %s (có sao lưu).'
              % (ctx.rel('tag_map'), assigned, ctx.rel('questions')))
    if is_sheet and os.path.normcase(apath) == os.path.normcase(default_sheet):
        # file tam chua "My Answer" (metadata): luu ban sao vao data/backup roi go khoi question-bank/
        folder = os.path.join(ctx.data, 'backup', ctx.today.isoformat())
        os.makedirs(folder, exist_ok=True)
        keep = os.path.join(folder, '%s-answer-v%d.md' % (sid, round_no))
        if os.path.exists(keep):
            keep = keep[:-3] + '-%s.md' % datetime.now().strftime('%H%M%S')
        shutil.copy2(apath, keep)
        os.remove(apath)
        print('Đã chuyển %s vào %s (đáp án đã nằm ở attempts.csv). Viết lời giải các câu sai vào '
              'question-bank/%s/wrong-answer-v%d.md.' % (aname, os.path.relpath(keep, ctx.root).replace(os.sep, '/'),
                                                       sid, round_no))
    return 0


def check_attempt_causes(attempts):
    """Kiem tra 3 cot nguyen nhan sai cua attempts (trap_type, key_phrase, why_best): chi luot sai (correct = 0) moi co;
    trap_type la cac ma R1-R5 khong trung, sap theo ma, cach nhau `;`; R4/R5 can key_phrase. Tra ve [(dong, thong_bao)]."""
    out = []
    for i, r in enumerate(attempts, 2):
        codes = [c for c in (r['trap_type'] or '').split(';') if c]
        ref = '%s lượt %s' % (r['question_ref'], r['round'])
        if r['correct'] == '1':
            if codes or r['key_phrase'] or r['why_best']:
                out.append((i, '%s làm đúng nhưng có trap_type/key_phrase/why_best; cột này chỉ dành cho lượt sai' % ref))
            continue
        bad = [c for c in codes if c not in TRAP_CODES]
        if bad:
            out.append((i, '%s: mã nguyên nhân lạ %s (hợp lệ: %s)' % (ref, ', '.join(bad), ', '.join(TRAP_CODES))))
        elif codes != sorted(set(codes)):
            out.append((i, '%s: trap_type "%s" phải sắp theo mã và không lặp (ví dụ R2;R4)' % (ref, r['trap_type'])))
        elif ('R4' in codes or 'R5' in codes) and not r['key_phrase']:
            out.append((i, '%s: R4/R5 cần key_phrase' % ref))
    return out


def sets_check(ctx):
    """Kiem tra moi bai test: question.md, answer-v{x}.md, questions.csv, khop attempts.csv / review_sessions.csv,
    va cac cot nguyen nhan sai cua attempts.csv. 0 neu khong co van de."""
    import pmp_import as imp

    attempts = ctx.table('attempts')
    cause_errs = check_attempt_causes(attempts)
    problems = len(cause_errs)
    if cause_errs:
        print('attempts.csv: nguyên nhân sai')
        print_bank_errors('data/attempts.csv', cause_errs)
    sets = ctx.table('sets')
    if not sets:
        print('Chưa có bài test nào trong sets.csv. Chạy `python pmp.py sets scan` để đăng ký các thư mục trong question-bank/.')
        return 1 if problems else 0
    sessions = ctx.table('review_sessions')
    for s in sets:
        sid, n = s['set_id'], int(s['n_questions'])
        print('%s (%d câu)' % (sid, n))
        qpath, files, mdq, qmeta, probs = load_bank(ctx, imp, s)
        if qpath is None:
            print('  không thấy question-bank/%s/question.md' % sid)
            problems += 1
            continue
        if probs:
            for name, errs in probs:
                print_bank_errors(name, errs)
                problems += len(errs)
        else:
            print('  question.md: %d câu, khớp questions.csv' % len(mdq))
        sess_rounds = set(int(r['round']) for r in sessions if r['set_id'] == sid and r['scope'] == 'full')
        for rnd in sorted(files):
            aname = os.path.relpath(files[rnd], ctx.root).replace(os.sep, '/')
            atext = read_text_any(files[rnd])[0]
            if any(imp.SHEET_ANSWER.match(ln) for ln in atext.splitlines()):
                # file tạm anh đang điền đáp án (## Question N + - My Answer:), chưa nhập: không phải file lời giải
                sheet_picks, sheet_errs = imp.parse_answer_sheet(atext)
                print('  %s: file đáp án tạm lượt %d, %s; nhập bằng `python pmp.py import --set %s`'
                      % (os.path.basename(aname), rnd,
                         'còn %d câu chưa điền' % (int(s['n_questions']) - len(sheet_picks)) if sheet_errs else 'đã điền đủ', sid))
                continue
            answers, aerrs = imp.parse_answer_file(atext)
            errs = list(aerrs)
            if mdq:
                errs += [(a['line'], 'câu %d không có trong question.md' % q) for q, a in sorted(answers.items()) if q not in mdq]
            if rnd not in sess_rounds:
                errs.append((0, 'không có dòng review_sessions của lượt %d (answer-v%d.md chỉ ứng với một lượt đã làm)' % (rnd, rnd)))
            if errs:
                print_bank_errors(aname, errs)
                problems += len(errs)
            else:
                print('  %s: lượt %d, %d câu có lời giải' % (os.path.basename(aname), rnd, len(answers)))
        if probs:
            continue
        by_round = {}
        for r in attempts:
            if r['question_ref'].startswith(sid + '-Q'):
                by_round.setdefault(int(r['round'] or 1), []).append(r)
        for rnd in sorted(by_round):
            rows = by_round[rnd]
            drift = []
            for r in rows:
                m = re.search(r'-Q(\d+)$', r['question_ref'])
                meta = qmeta.get(int(m.group(1))) if m else None
                if meta is None:
                    drift.append(r['question_ref'])
                elif r['answer'] and (r['answer'] == ';'.join(meta['correct'])) != (int(r['correct']) == 1):
                    drift.append(r['question_ref'])
            right = sum(int(r['correct']) for r in rows)
            sess = next((x for x in sessions if x['set_id'] == sid and x['scope'] == 'full' and int(x['round']) == rnd), None)
            note = ''
            if drift:
                note = '; correct lệch đáp án đúng trong questions.csv ở %d/%d dòng (đã sửa correct_answer sau khi nhập?)' % (len(drift), len(rows))
                problems += 1
            elif sess is not None and (int(sess['n_correct']) != right or int(sess['n_questions']) != len(rows)):
                note = '; review_sessions ghi %s/%s đúng' % (sess['n_correct'], sess['n_questions'])
                problems += 1
            else:
                note = '; attempts.csv khớp %d dòng' % len(rows)
            print('  lượt %d: %d/%d đúng%s' % (rnd, right, len(rows), note))
    print('Không thấy vấn đề nào.' if not problems else 'Có %d vấn đề cần sửa.' % problems)
    return 1 if problems else 0


def cmd_import_lms(ctx, ns):
    """Nhap mot trang "Attempt review" cua Moodle LMS (file .html) thanh mot bai test day du theo DATABASE.md:
    thu muc question-bank/<ten>/ (question.md, wrong-answer-vN.md), sets, questions, review_sessions,
    review_schedule, attempts. Bai test da co (cung ten) thi file la mot luot lam lai (luot ke tiep)."""
    import pmp_lms_html as lh
    path = ns.file
    if not os.path.isfile(path):
        return fail(['không thấy file %s.' % path])
    html = read_text_any(path)[0]
    overrides = {}
    for item in (getattr(ns, 'correct', None) or '').replace(' ', '').split(','):
        if not item:
            continue
        m = re.match(r'^(\d+)=([A-Fa-f](?:;[A-Fa-f])*)$', item)
        if not m:
            return fail(['--correct "%s": cần dạng 84=A hoặc 12=B;D (số câu = chữ cái đáp án đúng).' % item])
        overrides[int(m.group(1))] = [lh.LETTERS.index(c.upper()) for c in m.group(2).split(';')]
    res = lh.parse_attempt(html, os.path.dirname(os.path.abspath(path)), overrides)
    if res['problems']:
        print('File %s không đọc được hoàn toàn:' % path, file=sys.stderr)
        for q, msg in res['problems'][:25]:
            print('  %s%s' % ('câu %d: ' % q if q else '', msg), file=sys.stderr)
        return fail(['%d vấn đề khi đọc trang LMS. Không ghi gì.' % len(res['problems'])])
    if res.get('mismatches'):
        print('LMS chấm khác đáp án in trên trang (script tính đúng/sai bằng cách so khít đáp án đã chọn với đáp án đúng):', file=sys.stderr)
        for q, msg in res['mismatches']:
            print('  câu %d: %s' % (q, msg), file=sys.stderr)
        if not ctx.force:
            return fail(['%d câu LMS chấm khác đáp án in trên trang. Dùng --force để nhập theo so khít đáp án. Không ghi gì.' % len(res['mismatches'])])
    qs = res['questions']
    n = len(qs)
    try:
        sid = p_set_id(ctx, ns.set) if ns.set else p_set_id(ctx, lh.slugify(res['title']))
    except ValueError as e:
        return fail(['tên bài test: %s (đặt bằng --set; tiêu đề trang là "%s").' % (e, res['title'])])
    d = ctx.today
    if ns.date:
        try:
            d = p_date(ctx, ns.date)
        except ValueError as e:
            return fail(['--date: %s' % e])
    else:
        warn('trang LMS không có ngày làm; dùng hôm nay (%s). Dùng --date nếu làm ngày khác.' % vn(d))
    domain = ns.domain or None
    classify = {}
    if ns.classify:
        if not os.path.isfile(ns.classify):
            return fail(['không thấy file --classify %s.' % ns.classify])
        for i, r in enumerate(csv.DictReader(io.StringIO(read_text_any(ns.classify)[0])), 2):
            try:
                classify[int(r['q_no'])] = r
            except (KeyError, ValueError, TypeError):
                return fail(['--classify dòng %d: cần cột q_no (số) và tùy chọn task_code, tags, domain.' % i])
        bad = ['câu %d: task_code "%s" không có trong eco_tasks.csv' % (k, r.get('task_code'))
               for k, r in classify.items() if (r.get('task_code') or '') and r['task_code'] not in ctx.tasks]
        bad += ['--classify có câu %d nhưng bài chỉ có %d câu' % (k, n) for k in classify if not 1 <= k <= n]
        if bad:
            return fail(bad)

    sets = ctx.table('sets')
    s = next((r for r in sets if r['set_id'] == sid), None)
    qrows = ctx.table('questions')
    bank = os.path.join(ctx.root, 'question-bank', sid)
    qpath = os.path.join(bank, 'question.md')
    stored = [r for r in qrows if r['set_id'] == sid]
    stored_by = dict((int(r['q_no']), r) for r in stored)
    is_new = s is None
    letter_map = None   # so cau -> vi tri lua chon trong trang -> vi tri lua chon da luu
    if is_new:
        if os.path.exists(bank) and os.listdir(bank) and not ctx.force:
            return fail(['thư mục question-bank/%s đã có nội dung nhưng chưa có trong sets.csv; đổi --set hoặc dùng --force.' % sid])
        if stored:
            return fail(['questions.csv đã có %d dòng của %s nhưng sets.csv chưa có; sửa dữ liệu trước.' % (len(stored), sid)])
    else:
        if s['status'] == 'retired' and not ctx.force:
            return fail(['bài test "%s" đang ở trạng thái %s; dùng --force nếu vẫn muốn nhập thêm lượt.' % (sid, s['status'])])
        if int(s['n_questions']) != n or len(stored) != n:
            return fail(['bài test %s đã có (%s câu, %d dòng questions.csv) nhưng file LMS có %d câu; không phải cùng bài.'
                         % (sid, s['n_questions'], len(stored), n)])
        if not os.path.exists(qpath):
            return fail(['thiếu %s; không đối chiếu được đề.' % qpath])
        old = lh.parse_question_md(open(qpath, encoding='utf-8').read())
        letter_map, errs = {}, []
        for q in qs:
            o = old.get(q['q_no'])
            if o is None or lh.key_text(o['stem']) != lh.key_text(q['stem']):
                errs.append('câu %d: đề khác với question.md.' % q['q_no'])
                continue
            olds = [lh.key_text(x) for x in o['options']]
            news = [lh.key_text(x) for x in q['options']]
            if olds == news:
                letter_map[q['q_no']] = list(range(len(olds)))
                right = lh.letters(q['correct'])
                if right != stored_by[q['q_no']]['correct_answer']:
                    errs.append('câu %d: đáp án đúng trên LMS (%s) khác questions.csv (%s).'
                                % (q['q_no'], right, stored_by[q['q_no']]['correct_answer']))
                continue
            if sorted(olds) != sorted(news) or len(set(olds)) != len(olds):
                errs.append('câu %d: các lựa chọn khác với question.md.' % q['q_no'])
                continue
            letter_map[q['q_no']] = [olds.index(x) for x in news]
            right = lh.letters([letter_map[q['q_no']][i] for i in q['correct']])
            if right != stored_by[q['q_no']]['correct_answer']:
                errs.append('câu %d: đáp án đúng trên LMS (%s) khác questions.csv (%s).'
                            % (q['q_no'], right, stored_by[q['q_no']]['correct_answer']))
        if errs and not ctx.force:
            for e in errs[:25]:
                print('  ' + e, file=sys.stderr)
            return fail(['file LMS không khớp bài test %s đã lưu (%d lỗi); dùng --force nếu chắc là cùng bài. Không ghi gì.'
                         % (sid, len(errs))])
        if errs:
            letter_map = None

    sessions = ctx.table('review_sessions')
    full_rounds = [int(r['round']) for r in sessions if r['set_id'] == sid and r['scope'] == 'full']
    round_no = max(full_rounds) + 1 if full_rounds else 1
    new_q, att, wrong = [], [], []
    for q in qs:
        no = q['q_no']
        mp = letter_map[no] if letter_map else list(range(len(q['options'])))
        chosen = [mp[i] for i in q['chosen']]
        correct_idx = [mp[i] for i in q['correct']]
        ok = 1 if chosen and sorted(chosen) == sorted(correct_idx) else 0
        if not ok:
            wrong.append(no)
        ref = '%s-Q%d' % (sid, no)
        if is_new:
            c = classify.get(no, {})
            task = (c.get('task_code') or '').strip()
            row = {'question_ref': ref, 'set_id': sid, 'q_no': no, 'select_n': len(correct_idx),
                   'correct_answer': lh.letters(correct_idx), 'tags': (c.get('tags') or '').strip(),
                   'domain': ctx.tasks[task]['domain'] if task in ctx.tasks else ((c.get('domain') or '').strip() or domain or ''),
                   'task_code': task}
            new_q.append(row)
        else:
            row = stored_by[no]
        dom = ctx.tasks[row['task_code']]['domain'] if row['task_code'] in ctx.tasks else (row['domain'] or domain or '')
        att.append({'date': d.isoformat(), 'session_id': '%s-r%d' % (sid, round_no), 'round': round_no,
                    'question_ref': ref, 'first_attempt': 1 if round_no == 1 else 0,
                    'item_type': 'multi' if len(correct_idx) > 1 else 'mcq',
                    'answer': lh.letters(chosen), 'correct': ok, '_domain': dom})
    correct = n - len(wrong)
    no_dom = sum(1 for a in att if not a['_domain'])
    print('%s %s: %d câu, %d đúng, %d sai (lượt %d, %s).' % (
        'Bài test mới' if is_new else 'Lượt làm lại của', sid, n, correct, len(wrong), round_no, vn(d)))
    if is_new:
        s = {'set_id': sid, 'title': ns.title or res['title'] or sid, 'source': 'lms', 'n_questions': n,
             'minutes': ns.set_minutes or est_minutes(ctx, n), 'status': 'active'}
    rc = record_set_round(ctx, s, sets + ([s] if is_new else []), 'full', correct, n, d)
    if rc:
        return rc
    wa = os.path.join(bank, 'wrong-answer-v%d.md' % round_no)
    if ctx.dry_run:
        print('[dry-run] Sẽ ghi %d dòng attempts%s, %s, và question-bank/%s/wrong-answer-v%d.md (%d câu sai).' % (
            n, ', %d dòng questions' % len(new_q) if new_q else '',
            'question-bank/%s/question.md' % sid if is_new else 'không đổi question.md', sid, round_no, len(wrong)))
        return 0
    if is_new:
        os.makedirs(bank, exist_ok=True)
        with open(qpath, 'w', encoding='utf-8', newline='\n') as f:
            f.write(lh.render_question_md(qs))
        copied = set()
        for src, name in res['images']:
            if name in copied:
                continue
            copied.add(name)
            if os.path.isfile(src):
                os.makedirs(os.path.join(bank, 'images'), exist_ok=True)
                shutil.copy2(src, os.path.join(bank, 'images', name))
            else:
                warn('không thấy ảnh %s (đề có tham chiếu images/%s); chép tay vào question-bank/%s/images/.' % (src, name, sid))
        ctx.save_new('sets', s)
        append_rows(ctx.path('questions'), SCHEMAS['questions'], new_q)
        print('Đã ghi vào %s: %d câu' % (ctx.rel('questions'), len(new_q)))
    backup_file(ctx, ctx.path('attempts'))
    append_rows(ctx.path('attempts'), SCHEMAS['attempts'], att)
    print('Đã ghi vào %s: %d dòng (lượt %d)' % (ctx.rel('attempts'), len(att), round_no))
    if wrong and not os.path.exists(wa):
        with open(wa, 'w', encoding='utf-8', newline='\n') as f:
            f.write(lh.wrong_answer_skeleton(wrong))
        print('Đã tạo question-bank/%s/wrong-answer-v%d.md: khung lời giải cho %d câu sai (%s). Viết lời giải theo CLAUDE.md mục 12.'
              % (sid, round_no, len(wrong), ', '.join(map(str, wrong))))
    if no_dom:
        warn('%d câu chưa có domain hoặc task_code (chưa vào RI/heatmap). Điền trong questions.csv, hoặc nhập lại với --domain / --classify.' % no_dom)
    return 0


def cmd_import(ctx, ns):
    import pmp_import as imp

    if ns.set:
        return import_set(ctx, ns, imp)
    if not ns.file:
        return fail(['cần đường dẫn file CSV (hoặc --set <tên bài test> --answers <file.csv> để nhập một lượt làm bài test).'])
    return import_csv(ctx, ns, imp)


# ----------------------------------------------------------------------- tags
def ask(prompt):
    """Doc mot dong tu nguoi dung (tach rieng de test thay the)."""
    return input(prompt)


def tag_settings(ctx):
    return pmp_tags.settings(ctx.cfg)


def tag_states(ctx, tags, reviews):
    """{tag_id: trang thai} cho cac tag da hoc; dong loi bi bo qua, `tags check` se bao."""
    gaps, cutoff, _ = tag_settings(ctx)
    return pmp_tags.states_from_rows(tags, reviews, gaps, cutoff)


def tag_accuracy(ctx, tags):
    return pmp_tags.tag_accuracy(tags, read_rows(ctx.path('questions')), read_rows(ctx.path('attempts')))


def tag_line(t, st, acc, today_d):
    parts = []
    if st is None:
        parts.append('chưa học')
    elif st['finished']:
        parts.append('đã học %d lần · hết lịch' % st['times'])
        if st['last_grade'] is not None:
            parts.append('lần cuối: %s' % pmp_tags.GRADE_LABELS[st['last_grade']])
    else:
        late = (today_d - st['due']).days
        parts.append('lần %d · %s' % (st['times'] + 1, 'quá hạn %d ngày' % late if late > 0
                                      else ('hôm nay' if late == 0 else 'ôn %s' % vn(st['due']))))
    if acc and acc['n']:
        parts.append('sai %d/%d câu' % (acc['wrong'], acc['n']))
    return '%s — %s   [%s]' % (t['tag_id'], t['keyword'], ' · '.join(parts))


def tags_pick(tags, ids):
    if not ids:
        raise CliError('Thiếu mã tag. Ví dụ: python pmp.py tags review icc cr --grade 2 (mã xem ở `tags list`).')
    out = []
    for token in ids:
        try:
            t = pmp_tags.resolve_tag(tags, token)
        except ValueError as e:
            raise CliError(str(e))
        if t not in out:
            out.append(t)
    return out


def tags_date(ctx, raw):
    if not raw:
        return ctx.today
    try:
        return p_date(ctx, raw)
    except ValueError as e:
        raise CliError('--date: %s' % e)


def tags_record(ctx, picked, grade, d, states):
    """Ghi grade cho cac tag da chon; tra ve cac dong thong bao. Dung chung cho `review` va `quiz`."""
    gaps, cutoff, _ = tag_settings(ctx)
    msgs = []
    rows = []
    for t in picked:
        old = states[t['tag_id']]
        new = pmp_tags.tag_state(date.fromisoformat(t['learned_date']),
                                 [(r_d, r_g) for r_d, r_g in tag_review_pairs(ctx, t['tag_id'])] + [(d, grade)],
                                 gaps, cutoff)
        need = gaps[old['times'] - 1] if old['times'] <= len(gaps) else None
        if need and (d - old['last']).days < need:
            warn('%s: lần %d chỉ cách lần %d có %d ngày (quy định ít nhất %d ngày); vẫn ghi.'
                 % (t['tag_id'], new['times'], old['times'], (d - old['last']).days, need))
        due = new['due']
        rows.append({'tag_id': t['tag_id'], 'learned': '1', 'date': d.isoformat(),
                     'grade': grade, 'next_date': due.isoformat() if due else ''})
        msgs.append('%s: %s → đã học %d lần, %s' % (
            t['tag_id'], pmp_tags.GRADE_LABELS[grade], new['times'], 'ôn tiếp %s' % vn(due) if due else 'hết lịch ôn'))
    if ctx.dry_run:
        for m in msgs:
            print('[dry-run] Sẽ ghi vào %s: %s' % (ctx.rel('tag_reviews'), m))
        return msgs
    append_rows(ctx.path('tag_reviews'), SCHEMAS['tag_reviews'], rows)
    for m in msgs:
        print('Đã ghi: ' + m)
    return msgs


def tag_review_pairs(ctx, tag_id):
    out = []
    for r in read_rows(ctx.path('tag_reviews'), SCHEMAS['tag_reviews']):
        if r['tag_id'] == tag_id:
            try:
                out.append((date.fromisoformat(r['date']), int(r['grade'])))
            except ValueError:
                pass
    return out


def tags_show_due(ctx, tags, states, acc, limit):
    queue = pmp_tags.due_queue(states, ctx.today, acc)
    overdue = sum(1 for _, late in queue if late > 0)
    print('Hôm nay %s · %d/%d tag đã học · %d đến hạn ôn (%d quá hạn)' % (
        vn(ctx.today), len(states), len(tags), len(queue), overdue))
    by_id = dict((t['tag_id'], t) for t in tags)
    if queue:
        print('Ôn hôm nay (tối đa %d, quá hạn lâu nhất và hay sai nhất trước):' % limit)
        for i, (tid, _) in enumerate(queue[:limit], 1):
            print('  %2d. %s' % (i, tag_line(by_id[tid], states[tid], acc.get(tid), ctx.today)))
        if len(queue) > limit:
            print('  … còn %d tag đến hạn chưa hiện (--limit N để xem thêm).' % (len(queue) - limit))
        print('Ôn tương tác: python pmp.py tags quiz   ·   hoặc: python pmp.py tags review <mã> --grade 0|1|2')
    else:
        print('Không có tag nào đến hạn ôn hôm nay.')
    rest = pmp_tags.learn_queue(tags, acc)
    if rest:
        print('Chưa học (%d tag; ưu tiên theo số câu sai lượt đầu):' % len(rest))
        for tid in rest[:5]:
            print('      ' + tag_line(by_id[tid], None, acc.get(tid), ctx.today))
        print('  Học xong một tag: python pmp.py tags learn <mã>')


def tags_quiz(ctx, tags, states, acc, limit):
    queue = pmp_tags.due_queue(states, ctx.today, acc)[:limit]
    if not queue:
        print('Không có tag nào đến hạn ôn hôm nay.')
        return 0
    by_id = dict((t['tag_id'], t) for t in tags)
    print('Ôn %d tag. Nhìn tên tag, TỰ NÓI ra định nghĩa và khi nào dùng, rồi mới lật. '
          'Gõ q để dừng, s để bỏ qua.\n' % len(queue))
    done = 0
    for i, (tid, late) in enumerate(queue, 1):
        t = by_id[tid]
        audio = ' (%s)' % t['audio'] if t['audio'] else ''
        try:
            first = ask('[%d/%d] %s%s — lần %d, quá hạn %d ngày\n  Nhấn Enter để lật: ' % (
                i, len(queue), t['keyword'], audio, states[tid]['times'] + 1, max(late, 0))).strip().lower()
            if first == 'q':
                break
            if first == 's':
                continue
            path = os.path.join(ctx.root, t['file'])
            if os.path.exists(path):
                with open(path, encoding='utf-8-sig') as f:
                    head = pmp_tags.heading(f.read())
                if head:
                    print('  ' + head)
            print('  Đọc kỹ hơn: %s' % t['file'])
            while True:
                g = ask('  Chấm 0=quên  1=mơ hồ  2=nhớ chắc  (s bỏ qua, q dừng): ').strip().lower()
                if g in ('q', 's'):
                    break
                try:
                    grade = pmp_tags.parse_grade(g)
                except ValueError as e:
                    print('  ' + str(e))
                    continue
                tags_record(ctx, [t], grade, ctx.today, states)
                done += 1
                break
            if g == 'q':
                break
        except EOFError:
            print('\nKhông còn dữ liệu nhập; dừng.')
            break
    print('Đã chấm %d tag. Xem lịch: python pmp.py tags list' % done)
    return 0


def tags_check(ctx, tags):
    errors, infos = [], []
    seen = set()
    questions = read_rows(ctx.path('questions'))
    qtag_names = set()
    for q in questions:
        qtag_names.update(x.strip() for x in (q.get('tags') or '').split(';') if x.strip())
    mapped = set()
    for i, t in enumerate(tags, 2):
        tid = t['tag_id']
        if not re.match(r'^[a-z0-9][a-z0-9_-]*$', tid):
            errors.append('dòng %d: tag_id "%s" chỉ gồm chữ thường, số, gạch ngang/dưới' % (i, tid))
        if tid in seen:
            errors.append('dòng %d: tag_id "%s" bị trùng' % (i, tid))
        seen.add(tid)
        if not os.path.exists(os.path.join(ctx.root, t['file'])):
            errors.append('%s: không thấy file %s' % (tid, t['file']))
        for q in (x.strip() for x in t['qtags'].split(';') if x.strip()):
            mapped.add(q)
            if q not in qtag_names:
                errors.append('%s: qtags "%s" không có trong questions.csv' % (tid, q))
    # Nhật ký tag_reviews.csv: mỗi dòng một lần học lần 1 (grade trống) hoặc một lần ôn (grade 0/1/2)
    learn_lines, learn_dates, review_dates = {}, {}, {}
    for i, r in enumerate(read_rows(ctx.path('tag_reviews'), SCHEMAS['tag_reviews']), 2):
        tid = r['tag_id']
        if tid not in seen:
            errors.append('tag_reviews dòng %d: tag_id "%s" không có trong tags.csv' % (i, tid))
            continue
        if r['learned'] != '1':
            errors.append('tag_reviews dòng %d: learned phải là 1 (đang là "%s")' % (i, r['learned']))
        if r['next_date']:
            try:
                date.fromisoformat(r['next_date'])
            except ValueError:
                errors.append('tag_reviews dòng %d: next_date "%s" không phải YYYY-MM-DD' % (i, r['next_date']))
        is_review = bool(r['grade'])
        if is_review and r['grade'] not in ('0', '1', '2'):
            errors.append('tag_reviews dòng %d: grade "%s" phải trống (học lần 1), 0, 1 hoặc 2' % (i, r['grade']))
        try:
            d = date.fromisoformat(r['date'])
        except ValueError:
            errors.append('tag_reviews dòng %d: ngày "%s" không phải YYYY-MM-DD' % (i, r['date']))
            if not is_review:
                learn_lines.setdefault(tid, []).append(i)
            continue
        if not is_review:
            learn_lines.setdefault(tid, []).append(i)
            learn_dates.setdefault(tid, []).append(d)
            if d > ctx.today:
                errors.append('tag_reviews dòng %d: ngày học lần 1 %s ở tương lai' % (i, r['date']))
        else:
            review_dates.setdefault(tid, []).append((i, d))
    for tid in sorted(set(learn_lines) | set(review_dates)):
        if len(learn_lines.get(tid, [])) > 1:
            errors.append('%s: có %d dòng học lần 1 (grade trống) ở tag_reviews dòng %s, chỉ được một' % (
                tid, len(learn_lines[tid]), ', '.join(map(str, learn_lines[tid]))))
        if review_dates.get(tid) and not learn_lines.get(tid):
            errors.append('%s: có lần ôn nhưng chưa có dòng học lần 1 (grade trống) trong tag_reviews.csv' % tid)
        if learn_dates.get(tid):
            first = min(learn_dates[tid])
            for i, d in review_dates.get(tid, []):
                if d < first:
                    errors.append('tag_reviews dòng %d: ôn ngày %s trước ngày học lần 1 %s' % (i, d.isoformat(), first.isoformat()))
    files = set(t['file'] for t in tags)
    kdir = os.path.join(ctx.root, 'knowledge')
    if os.path.isdir(kdir):
        extra = sorted(f for f in os.listdir(kdir) if f.endswith('.md') and 'knowledge/' + f not in files)
        if extra:
            infos.append('%d file knowledge chưa có trong tags.csv: %s' % (len(extra), ', '.join(extra)))
    # Moi cau hoi co dung 1 tag, tag do noi duoc voi dung 1 tag kien thuc (tags.csv)
    owners = {}
    for t in tags:
        for q in (x.strip() for x in t['qtags'].split(';') if x.strip()):
            owners.setdefault(q, []).append(t['tag_id'])
    for q in questions:
        names = [x.strip() for x in (q.get('tags') or '').split(';') if x.strip()]
        if len(names) != 1:
            errors.append('%s: phải có đúng 1 tag kiến thức, đang có %d' % (q['question_ref'], len(names)))
        elif len(owners.get(names[0], [])) != 1:
            errors.append('%s: tag "%s" phải nối với đúng 1 tag trong tags.csv (cột qtags), đang nối %d' % (
                q['question_ref'], names[0], len(owners.get(names[0], []))))
    unmapped = sorted(qtag_names - mapped)
    if unmapped:
        infos.append('%d tag của câu hỏi chưa nối với tag nào (cột qtags): %s' % (len(unmapped), '; '.join(unmapped)))
    for m in errors:
        print('LỖI  ' + m)
    for m in infos:
        print('Ghi chú  ' + m)
    print('Kiểm tra xong: %d tag, %d lỗi.' % (len(tags), len(errors)))
    return 1 if errors else 0


def tags_wrong(ctx, tags, ns):
    """`tags wrong <mã_tag>...`: liệt kê các lượt làm sai của những câu gắn với tag (chỉ đọc)."""
    if not ns.ids:
        raise CliError('Thiếu mã tag. Ví dụ: python pmp.py tags wrong stakeholder (mã xem ở `tags list`).')
    questions, attempts = read_rows(ctx.path('questions')), read_rows(ctx.path('attempts'))
    for i, t in enumerate(tags_pick(tags, ns.ids)):
        if i:
            print()
        if not (t.get('qtags') or '').strip():
            print('%s — %s: chưa nối với câu hỏi nào (cột qtags của tags.csv trống).' % (t['tag_id'], t['keyword']))
            continue
        n_questions, rows = pmp_tags.wrong_attempts(t, questions, attempts, ns.first_only)
        first = sum(1 for r in rows if r.get('first_attempt') == '1')
        print('%s — %s: %d lượt sai%s / %d câu có tag (%d sai ở lượt đầu, %d câu sai khác nhau)' % (
            t['tag_id'], t['keyword'], len(rows), ' (chỉ lượt đầu)' if ns.first_only else '', n_questions, first,
            len(set(r['question_ref'] for r in rows))))
        if not rows:
            continue
        head = ('question_ref', 'lượt', 'ngày', 'chọn → đúng', 'task', 'nguyên nhân')
        body = [(r['question_ref'], r.get('round', ''), r.get('date', ''),
                 '%s → %s' % (r.get('answer') or '?', r['correct_answer'] or '?'), r['task_code'] or '–',
                 r.get('trap_type') or 'chưa ghi') for r in rows]
        widths = [max(len(x[c]) if isinstance(x[c], str) else len(str(x[c])) for x in [head] + body) for c in range(6)]
        for line in [head] + body:
            print('  ' + '  '.join(str(v).ljust(widths[c]) for c, v in enumerate(line)).rstrip())


def cmd_tags(ctx, ns):
    if not os.path.exists(ctx.path('tags')):
        raise CliError('Không thấy %s.' % ctx.rel('tags'))
    tags = ctx.table('tags')
    reviews = ctx.table('tag_reviews')
    action = ns.action or 'due'
    if action == 'check':
        return tags_check(ctx, tags)
    if action == 'wrong':
        tags_wrong(ctx, tags, ns)
        return 0
    states = tag_states(ctx, tags, reviews)
    acc = tag_accuracy(ctx, tags)
    _, _, daily_max = tag_settings(ctx)
    limit = ns.limit or daily_max
    if action == 'due':
        tags_show_due(ctx, tags, states, acc, limit)
        return 0
    if action == 'list':
        for t in tags:
            print('  ' + tag_line(t, states.get(t['tag_id']), acc.get(t['tag_id']), ctx.today))
        return 0
    if action == 'quiz':
        return tags_quiz(ctx, tags, states, acc, limit)

    picked = tags_pick(tags, ns.ids)
    d = tags_date(ctx, ns.date)
    if action == 'learn':
        gaps, cutoff, _ = tag_settings(ctx)
        first_due = pmp_tags.tag_state(d, [], gaps, cutoff)['due']
        due_iso, due_vn = (first_due.isoformat(), vn(first_due)) if first_due else ('', 'không còn lịch')
        for t in picked:
            if t['learned'] == '1' and not ctx.force:
                raise CliError('%s đã học ngày %s; thêm --force để đổi ngày học.' % (t['tag_id'], t['learned_date']))
        log = read_rows(ctx.path('tag_reviews'), SCHEMAS['tag_reviews'])
        for t in picked:
            early = [r['date'] for r in log if r['tag_id'] == t['tag_id'] and pmp_tags.is_review_row(r) and r['date'] < d.isoformat()]
            if t['learned'] == '1' and early:
                raise CliError('%s: đã có lần ôn ngày %s trước ngày học mới %s.' % (t['tag_id'], min(early), d.isoformat()))
        if ctx.dry_run:
            for t in picked:
                print('[dry-run] Sẽ ghi học lần 1: %s (%s), ôn đầu tiên %s' % (t['tag_id'], vn(d), due_vn))
            return 0
        fresh = []
        for t in picked:
            mine = [r for r in log if r['tag_id'] == t['tag_id']]
            for r in mine:
                r['learned'] = '1'
            learn_rows = [r for r in mine if not pmp_tags.is_review_row(r)]
            for r in learn_rows:
                r['date'] = d.isoformat()
            if learn_rows:                          # học lại (--force): sửa ngày học và tính lại hạn ôn của cả tag
                pmp_tags.restamp_next_dates(mine, gaps, cutoff)
            else:
                fresh.append({'tag_id': t['tag_id'], 'learned': '1', 'date': d.isoformat(),
                              'grade': '', 'next_date': due_iso})
        if any(t['learned'] == '1' for t in picked):
            rewrite_rows(ctx, ctx.path('tag_reviews'), SCHEMAS['tag_reviews'], log)
        append_rows(ctx.path('tag_reviews'), SCHEMAS['tag_reviews'], fresh)
        for t in picked:
            print('Đã ghi học lần 1: %s (%s), ôn đầu tiên %s' % (t['tag_id'], vn(d), due_vn))
        return 0
    if action == 'review':
        if ns.grade is None:
            raise CliError('Thiếu --grade: 0 (quên), 1 (mơ hồ) hoặc 2 (nhớ chắc).')
        try:
            grade = pmp_tags.parse_grade(ns.grade)
        except ValueError as e:
            raise CliError('--grade: %s' % e)
        for t in picked:
            if t['learned'] != '1':
                raise CliError('%s chưa học; chạy `python pmp.py tags learn %s` trước.' % (t['tag_id'], t['tag_id']))
            if t['tag_id'] not in states:
                raise CliError('%s: learned_date "%s" không hợp lệ; chạy `tags check`.' % (t['tag_id'], t['learned_date']))
            if d < date.fromisoformat(t['learned_date']):
                raise CliError('%s: ngày ôn %s trước ngày học %s.' % (t['tag_id'], d.isoformat(), t['learned_date']))
            if not ctx.force and any(rd == d for rd, _ in tag_review_pairs(ctx, t['tag_id'])):
                raise CliError('%s đã ôn ngày %s rồi; thêm --force nếu muốn ghi thêm.' % (t['tag_id'], d.isoformat()))
        tags_record(ctx, picked, grade, d, states)
        return 0
    raise CliError('Lệnh con không hợp lệ: %s' % action)


# ------------------------------------------------------------- terms (thuat ngu)
# Tang trung gian giua AI (Skill pmp-terms-setup, pmp-terms-review) va data/terms.csv, data/term_reviews.csv:
# AI khong doc/ghi hai file nay truc tiep, chi goi `python pmp.py terms ...`. Logic tinh o pmp_terms.py.
def read_term_items(raw_path):
    """Danh sach term tu file .json (list {term, vietnamese, context} hoac {"terms": [...]}), .csv (cot term,
    vietnamese, context) hoac '-' (JSON tu stdin). Doc theo byte roi giai ma UTF-8 de giu dau tieng Viet tren Windows."""
    if raw_path == '-':
        data = sys.stdin.buffer.read() if hasattr(sys.stdin, 'buffer') else sys.stdin.read()
        kind = 'json'
    else:
        if not os.path.exists(raw_path):
            raise CliError('Không thấy file %s' % raw_path)
        with open(raw_path, 'rb') as f:
            data = f.read()
        kind = 'csv' if raw_path.lower().endswith('.csv') else 'json'
    text = data.decode('utf-8-sig') if isinstance(data, bytes) else data.lstrip('\ufeff')
    if kind == 'csv':
        reader = csv.DictReader(io.StringIO(text))
        if 'term' not in [(h or '').strip() for h in (reader.fieldnames or [])]:
            raise CliError('File CSV cần dòng tiêu đề có cột term (và tùy chọn vietnamese, context).')
        items = []
        for i, r in enumerate(reader, 2):
            if None in r:
                raise CliError('Dòng %d của file CSV có nhiều ô hơn tiêu đề (thiếu dấu "" quanh ô có dấu phẩy?).' % i)
            items.append(dict((k.strip(), v) for k, v in r.items() if k and k.strip()))
        return items
    try:
        obj = json.loads(text)
    except ValueError as e:
        raise CliError('JSON không hợp lệ: %s' % e)
    if isinstance(obj, dict):
        obj = obj['terms'] if 'terms' in obj else [obj]
    if not isinstance(obj, list):
        raise CliError('JSON phải là danh sách [{"term": ..., "vietnamese": ..., "context": ...}, ...].')
    return obj


def term_label(t):
    return '%s — %s%s' % (t['term_id'], t['term'], ' (%s)' % t['vietnamese'] if t.get('vietnamese') else '')


def term_results_text(results):
    return 'đạt %d/%d lần' % (sum(results), len(results)) if results else ''


def term_state_text(st, today):
    if st['finished']:
        text = 'hết lịch, đã ôn %d lần' % len(st['results'])
    elif st['new']:
        text = 'mốc 1 · chưa ôn lần nào'
    elif st['due']:
        text = 'mốc %d · %s' % (st['stage'], 'quá hạn %d ngày' % st['overdue_days'] if st['overdue_days']
                                else 'đến hạn hôm nay')
    else:
        text = 'mốc %d · ôn %s' % (st['stage'], vn(st['next']))
    res = term_results_text(st['results'])
    return text + (' · ' + res if res else '')


def term_pick(terms, ids):
    if not ids:
        raise CliError('Thiếu mã term. Ví dụ: python pmp.py terms commit servant-leadership --passed 1 '
                       '(mã xem ở `terms due` hoặc `terms list`).')
    out = []
    for token in ids:
        try:
            t = pmp_terms.resolve_term(terms, token)
        except ValueError as e:
            raise CliError(str(e))
        if t not in out:
            out.append(t)
    return out


def rewrite_rows_daily_backup(ctx, path, fields, rows):
    """Nhu rewrite_rows, nhung chi sao luu lan sua DAU TIEN trong ngay vao data/backup/<ngay>/ (mot phien on goi
    `terms commit` nhieu lan; ban dau ngay la du de khoi phuc, git giu cac ngay truoc)."""
    folder = os.path.join(ctx.data, 'backup', ctx.today.isoformat())
    target = os.path.join(folder, os.path.basename(path))
    if os.path.exists(path) and not os.path.exists(target):
        os.makedirs(folder, exist_ok=True)
        shutil.copy2(path, target)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(fields)
        for r in rows:
            w.writerow(['' if r.get(k) is None else r.get(k) for k in fields])
    os.replace(tmp, path)


def terms_add(ctx, ns, terms):
    if ns.ids:
        raise CliError('`terms add` không nhận mã term; dùng --term "..." (một term) hoặc --file FILE (nhiều term).')
    if ns.file and ns.term:
        raise CliError('Chọn một trong hai: --file hoặc --term.')
    if ns.file:
        items = read_term_items(ns.file)
    elif ns.term:
        items = [{'term': ns.term, 'vietnamese': ns.vi or '', 'context': ns.context or ''}]
    else:
        raise CliError('Thiếu term. Ví dụ: python pmp.py terms add --term "Servant leadership" --vi "Lãnh đạo phục vụ" '
                       '--context "..."; nhiều term: --file terms.json (hoặc --file - để đọc JSON từ stdin).')
    if not items:
        raise CliError('Không có term nào trong dữ liệu nhập.')
    d = tags_date(ctx, ns.date)
    new_terms, new_reviews, skipped, errors = pmp_terms.plan_add(terms, items, d)
    if errors:
        raise CliError('Không ghi gì vì có %d lỗi:\n  %s' % (len(errors), '\n  '.join(errors[:25])))
    if new_terms and not ctx.dry_run:
        append_rows(ctx.path('terms'), SCHEMAS['terms'], new_terms)
        append_rows(ctx.path('term_reviews'), SCHEMAS['term_reviews'], new_reviews)
    if new_terms:
        print('%s %d term vào %s (mốc 1, đến hạn ôn từ %s):' % (
            '[dry-run] Sẽ thêm' if ctx.dry_run else 'Đã thêm', len(new_terms), ctx.rel('terms'), vn(d)))
        for t in new_terms:
            print('  + %s%s' % (term_label(t), '' if t['context'] else '   [chưa có context]'))
    else:
        print('Không có term mới nào để thêm.')
    if skipped:
        print('Bỏ qua %d term đã có (không phân biệt hoa thường):' % len(skipped))
        for term, tid in skipped:
            print('  = "%s" (đã có: %s)' % (term, tid))
    return 0


def terms_due(ctx, ns, terms, reviews, gaps, session_max):
    limit = ns.limit if ns.limit and ns.limit > 0 else session_max
    items, bad = pmp_terms.due_terms(terms, reviews, ctx.today, gaps)
    shown = items[:limit]
    if ns.json:
        iso = lambda d: d.isoformat() if d else None
        print(json.dumps({
            'date': ctx.today.isoformat(), 'total_terms': len(terms), 'due_total': len(items), 'limit': limit,
            'hidden': max(0, len(items) - limit),
            'terms': [{'term_id': t['term_id'], 'term': t['term'], 'vietnamese': t['vietnamese'],
                       'context': t['context'], 'stage': st['stage'], 'last_reviewed_at': iso(st['last']),
                       'next_review_at': iso(st['next']), 'overdue_days': st['overdue_days'],
                       'results': st['results']} for t, st in shown],
            'bad_rows': [{'term_id': tid, 'error': err} for tid, err in bad]}, ensure_ascii=False, indent=1))
        return 0
    for tid, err in bad:
        warn('%s: dòng term_reviews.csv sai mẫu (%s), bỏ qua; chạy `python pmp.py terms check`.' % (tid, err))
    if not terms:
        print('Chưa có term nào. Thêm bằng: python pmp.py terms add --term "..." --vi "..." --context "..."')
        return 0
    overdue = sum(1 for _, st in items if st['overdue_days'])
    print('Hôm nay %s · %d term · %d đến hạn ôn (%d quá hạn)' % (vn(ctx.today), len(terms), len(items), overdue))
    if not items:
        print('Không có term nào đến hạn hôm nay.')
        return 0
    print('Phiên này (tối đa %d, quá hạn lâu nhất trước):' % limit)
    for i, (t, st) in enumerate(shown, 1):
        print('  %2d. %s   [%s]' % (i, term_label(t), term_state_text(st, ctx.today)))
        if t['context']:
            ctx_line = one_line(t['context'])
            print('      context: %s' % (ctx_line if len(ctx_line) <= 160 else ctx_line[:157] + '…'))
    if len(items) > limit:
        print('  … còn %d term đến hạn để phiên sau (--limit N để xem thêm).' % (len(items) - limit))
    print('Ghi kết quả từng term sau khi anh xác nhận: python pmp.py terms commit <mã> --passed 1|0')
    return 0


def terms_list(ctx, terms, reviews, gaps):
    by_id = dict((r['term_id'], r) for r in reviews)
    counts = {'new': 0, 'due': 0, 'finished': 0}
    lines = []
    for t in terms:
        try:
            st = pmp_terms.term_status(by_id.get(t['term_id']), ctx.today, gaps)
        except ValueError as e:
            lines.append('  %s   [lỗi dữ liệu: %s]' % (term_label(t), e))
            continue
        for k in counts:
            counts[k] += 1 if st[k] else 0
        lines.append('  %s   [%s]' % (term_label(t), term_state_text(st, ctx.today)))
    print('%d term · %d chưa ôn lần nào · %d đến hạn hôm nay · %d hết lịch' % (
        len(terms), counts['new'], counts['due'], counts['finished']))
    for line in lines:
        print(line)
    return 0


def terms_commit(ctx, ns, terms, reviews, gaps, cutoff):
    if ns.passed not in ('0', '1'):
        raise CliError('Thiếu hoặc sai --passed: 1 (đạt) hoặc 0 (chưa đạt), theo kết quả anh đã xác nhận.')
    passed = ns.passed == '1'
    picked = term_pick(terms, ns.ids)
    d = tags_date(ctx, ns.date)
    by_id = dict((r['term_id'], r) for r in reviews)
    updates, msgs = {}, []
    for t in picked:
        tid = t['term_id']
        old = by_id.get(tid)
        try:
            st = pmp_terms.term_status(old, d, gaps)
        except ValueError as e:
            raise CliError('%s: dòng term_reviews.csv sai mẫu (%s); chạy `python pmp.py terms check`.' % (tid, e))
        if st['last'] == d and not ctx.force:
            raise CliError('%s đã ghi kết quả ôn ngày %s rồi; thêm --force nếu muốn ghi thêm một lần.' % (tid, vn(d)))
        if st['finished'] and not ctx.force:
            raise CliError('%s đã hết lịch (đã ôn %d lần). Ôn thêm là anh tự quyết: thêm --force để ghi lần này.'
                           % (tid, len(st['results'])))
        try:
            row, info = pmp_terms.apply_review(old, tid, passed, d, gaps, cutoff)
        except ValueError as e:
            raise CliError('%s: %s' % (tid, e))
        if info['early_days']:
            warn('%s: ôn sớm %d ngày so với hạn %s; vẫn ghi, mốc sau tính từ ngày ôn này.'
                 % (tid, info['early_days'], vn(st['next'])))
        updates[tid] = row
        label = pmp_terms.RESULT_LABELS[1 if passed else 0]
        if info['extra']:
            step = 'lần ôn thêm (đã hết lịch), không xếp lịch mới'
        elif info['next']:
            step = 'mốc %d → mốc %d, ôn tiếp %s' % (info['old_stage'], info['stage'], vn(info['next']))
        elif info['old_stage'] >= pmp_terms.max_stage(gaps):
            step = 'xong mốc %d → hết lịch' % info['old_stage']
        else:
            step = 'xong mốc %d → hết lịch (đã tới hạn chót ôn %s)' % (info['old_stage'], vn(cutoff))
        res = pmp_terms.parse_results(row['results'])
        msgs.append('%s: %s · %s · %s' % (tid, label, step, term_results_text(res)))
    if ctx.dry_run:
        for m in msgs:
            print('[dry-run] Sẽ ghi vào %s: %s' % (ctx.rel('term_reviews'), m))
        return 0
    rows = [updates.get(r['term_id'], r) for r in reviews]
    rows += [row for tid, row in updates.items() if tid not in by_id]
    rewrite_rows_daily_backup(ctx, ctx.path('term_reviews'), SCHEMAS['term_reviews'], rows)
    for m in msgs:
        print('Đã ghi: ' + m)
    return 0


def terms_edit(ctx, ns, terms):
    if len(ns.ids) != 1:
        raise CliError('`terms edit` cần đúng một mã term. Ví dụ: python pmp.py terms edit servant-leadership --context "..."')
    t = term_pick(terms, ns.ids)[0]
    changes = {}
    if ns.term is not None:
        new = pmp_terms.one_line(ns.term)
        if not new:
            raise CliError('--term không được để trống.')
        dup = pmp_terms.find_duplicate(terms, new, t['term_id'])
        if dup:
            raise CliError('Đã có term "%s" (%s).' % (new, dup))
        changes['term'] = new
    if ns.vi is not None:
        changes['vietnamese'] = pmp_terms.one_line(ns.vi)
    if ns.context is not None:
        changes['context'] = ns.context.replace('\r\n', '\n').replace('\r', '\n').strip()
    changes = dict((k, v) for k, v in changes.items() if v != t[k])
    if not changes:
        raise CliError('Không có gì thay đổi: dùng --term, --vi hoặc --context với nội dung mới.')
    head = '[dry-run] Sẽ sửa' if ctx.dry_run else 'Đã sửa'
    print('%s %s trong %s (term_id giữ nguyên):' % (head, t['term_id'], ctx.rel('terms')))
    for k, v in changes.items():
        print('  %s: "%s" → "%s"' % (k, one_line(t[k]), one_line(v)))
    if ctx.dry_run:
        return 0
    rows = [dict(r, **changes) if r['term_id'] == t['term_id'] else r for r in terms]
    rewrite_rows(ctx, ctx.path('terms'), SCHEMAS['terms'], rows)
    return 0


def terms_check(ctx, terms, reviews, gaps):
    if not terms and not reviews:
        print('Chưa có %s và %s; thêm term đầu tiên bằng `python pmp.py terms add`.' % (ctx.rel('terms'), ctx.rel('term_reviews')))
        return 0
    errors, warnings = pmp_terms.check(terms, reviews, ctx.today, gaps)
    for e in errors:
        print('LỖI  ' + e)
    for w in warnings:
        print('lưu ý  ' + w)
    print('%d term, %d dòng theo dõi: %d lỗi, %d lưu ý.' % (len(terms), len(reviews), len(errors), len(warnings)))
    return 1 if errors else 0


def cmd_terms(ctx, ns):
    terms = read_rows(ctx.path('terms'), SCHEMAS['terms'])
    reviews = read_rows(ctx.path('term_reviews'), SCHEMAS['term_reviews'])
    gaps, cutoff, session_max = pmp_terms.settings(ctx.cfg)
    action = ns.action or 'due'
    if action == 'add':
        return terms_add(ctx, ns, terms)
    if action == 'due':
        return terms_due(ctx, ns, terms, reviews, gaps, session_max)
    if action == 'list':
        return terms_list(ctx, terms, reviews, gaps)
    if action == 'commit':
        return terms_commit(ctx, ns, terms, reviews, gaps, cutoff)
    if action == 'edit':
        return terms_edit(ctx, ns, terms)
    if action == 'check':
        return terms_check(ctx, terms, reviews, gaps)
    raise CliError('Lệnh con không hợp lệ: %s' % action)


# ------------------------------------------------------------------ dashboard
def cmd_dashboard(ctx, ns):
    """Sinh out/dashboard.md (mot file Markdown). Chi doc data/, tru mot viec: cac dau tich anh go trong dashboard.md cu
    duoc ghi vao data/todo.csv truoc khi sinh lai (de khong mat khi file bi thay moi)."""
    import pmp_dashboard

    out_path = ns.out if os.path.isabs(ns.out) else os.path.join(ctx.root, ns.out)
    ticks, stored = load_ticks(ctx, out_path)
    rep = build_report_for(ctx, ticks)
    page = pmp_dashboard.render(rep)
    try:
        rel = os.path.relpath(out_path, ctx.root)
    except ValueError:                      # Windows: file nam o o dia khac thu muc du an
        rel = out_path
    kb = max(1, len(page.encode('utf-8')) // 1024)
    added, removed = sorted(set(ticks) - set(stored)), sorted(set(stored) - set(ticks))
    if ctx.dry_run:
        if added or removed:
            print('[dry-run] Sẽ cập nhật %s: +%d tích, -%d bỏ tích.' % (ctx.rel('todo'), len(added), len(removed)))
        print('[dry-run] Sẽ ghi %s (%d KB).' % (rel, kb))
        return 0
    if added or removed:
        save_ticks(ctx, ticks)
        print('Đã cập nhật %s: +%d việc đã tích, -%d việc bỏ tích.' % (ctx.rel('todo'), len(added), len(removed)))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='') as f:
        f.write(page)
    os.replace(tmp, out_path)
    print('Đã ghi %s (%d KB). Mở bằng trình xem Markdown, hoặc thêm --open.' % (rel, kb))
    if ns.open:
        if hasattr(os, 'startfile'):
            os.startfile(out_path)          # Windows: ung dung mac dinh cua .md
        else:
            import subprocess
            subprocess.call(['open' if sys.platform == 'darwin' else 'xdg-open', out_path])
    return 0


# ----------------------------------------------------------------------- main
def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--root', default=ROOT_DEFAULT, help='thư mục dự án (mặc định: thư mục của pmp.py)')
    common.add_argument('--dry-run', action='store_true', help='chỉ kiểm tra và hiển thị, không ghi file')
    common.add_argument('--force', action='store_true', help='bỏ qua các cảnh báo có thể bỏ qua')

    parser = argparse.ArgumentParser(
        prog='pmp.py', description='Dashboard ôn thi PMP: nguyên nhân sai, ôn tập ngắt quãng, nhập kết quả bài test, báo cáo.')
    sub = parser.add_subparsers(dest='command', metavar='LỆNH')
    sub.required = True

    sp = sub.add_parser('error', parents=[common],
                        help='ghi nguyên nhân sai (R1-R5), key_phrase, why_best vào dòng attempts.csv của lượt sai')
    add_args(sp, ERROR_FIELDS)
    sp.set_defaults(func=cmd_error)

    sp = sub.add_parser('sets', parents=[common],
                        help='đăng ký, liệt kê và kiểm tra các đề có thể làm lại (scan, add, list, check)')
    sp.add_argument('action', choices=['scan', 'add', 'list', 'check'])
    add_args(sp, SET_FIELDS)
    sp.set_defaults(func=cmd_sets)

    sp = sub.add_parser('review', parents=[common], help='ghi một lượt làm lại cả đề và xếp lịch lượt sau')
    add_args(sp, REVIEW_FIELDS)
    sp.set_defaults(func=cmd_review)

    sp = sub.add_parser('plan', parents=[common], help='xem kế hoạch N ngày tới và việc đến hạn')
    sp.add_argument('--show', default='3', metavar='N', help='số ngày hiển thị (mặc định 3)')
    sp.set_defaults(func=cmd_plan)

    sp = sub.add_parser('tags', parents=[common],
                        help='ôn tập ngắt quãng kiến thức theo tag (due, list, learn, review, quiz, check, wrong)')
    sp.add_argument('action', nargs='?', choices=['due', 'list', 'learn', 'review', 'quiz', 'check', 'wrong'],
                    help='due: tag đến hạn hôm nay (mặc định) · list: mọi tag · learn: đánh dấu đã học · '
                         'review: ghi kết quả ôn · quiz: ôn tương tác · check: kiểm tra dữ liệu · '
                         'wrong: liệt kê các câu làm sai thuộc tag')
    sp.add_argument('ids', nargs='*', metavar='MÃ_TAG',
                    help='learn/review/wrong: mã tag (hoặc một phần tên), cách nhau dấu cách')
    sp.add_argument('--first-only', action='store_true', help='wrong: chỉ tính lượt làm đầu (bỏ các lượt làm lại)')
    sp.add_argument('--grade', metavar='0|1|2', help='review: 0 quên, 1 mơ hồ, 2 nhớ chắc')
    sp.add_argument('--date', help='learn/review: ngày (YYYY-MM-DD; mặc định hôm nay)')
    sp.add_argument('--limit', type=int, metavar='N', help='due/quiz: số tag tối đa (mặc định tag_daily_max trong config.json)')
    sp.set_defaults(func=cmd_tags)

    sp = sub.add_parser('terms', parents=[common],
                        help='ôn thuật ngữ PMP (add, due, commit, list, edit, check): tầng trung gian cho Skill ôn thuật ngữ')
    sp.add_argument('action', nargs='?', choices=['due', 'add', 'commit', 'list', 'edit', 'check'],
                    help='due: term đến hạn hôm nay (mặc định) · add: thêm một hoặc nhiều term · commit: ghi kết quả '
                         'ôn đã xác nhận và xếp mốc sau · list: mọi term · edit: sửa term/nghĩa/context · check: kiểm tra dữ liệu')
    sp.add_argument('ids', nargs='*', metavar='MÃ_TERM', help='commit/edit: mã term (term_id hoặc một phần tên)')
    sp.add_argument('--file', metavar='FILE',
                    help='add: nhiều term cùng lúc: .json (danh sách {"term", "vietnamese", "context"}) hoặc .csv '
                         '(cột term,vietnamese,context); "-" = JSON từ stdin')
    sp.add_argument('--term', help='add: một term (tiếng Anh) · edit: đổi tên term')
    sp.add_argument('--vi', help='add/edit: nghĩa tiếng Việt')
    sp.add_argument('--context', help='add/edit: ghi chú cá nhân (móc neo để AI đặt câu hỏi)')
    sp.add_argument('--passed', metavar='1|0', help='commit: 1 đạt, 0 chưa đạt (anh đã xác nhận); chỉ ghi nhận, không đổi lịch')
    sp.add_argument('--date', help='add/commit: ngày (YYYY-MM-DD; mặc định hôm nay)')
    sp.add_argument('--limit', type=int, metavar='N',
                    help='due: số term tối đa của một phiên (mặc định term_session_max trong config.json)')
    sp.add_argument('--json', action='store_true', help='due: in JSON ra màn hình (cho Skill ôn tập đọc)')
    sp.set_defaults(func=cmd_terms)

    sp = sub.add_parser('import', parents=[common],
                        help='nhập kết quả từng câu: file CSV từ nền tảng luyện đề, hoặc --set một lượt làm bài test trong question-bank/')
    sp.add_argument('file', nargs='?', help='file CSV xuất từ nền tảng luyện đề')
    sp.add_argument('--source', help='tên nguồn đề (study_hall, prepcast, tia, ...); bắt buộc với file CSV')
    sp.add_argument('--set', metavar='TÊN_BÀI_TEST',
                    help='nhập một lượt làm bài test đã đăng ký (tên thư mục trong question-bank/, ví dụ domain-people)')
    sp.add_argument('--answers', metavar='FILE',
                    help='--set: file đáp án tạm: .md (## Question N + - My Answer:) hoặc .csv (q_no,answer). Bỏ trống thì dùng '
                         'question-bank/<bài test>/answer-v<lượt>.md nếu có; mẫu tạo bằng --answer-template')
    sp.add_argument('--out', help='--set --answer-template: nơi ghi file mẫu (mặc định question-bank/<bài test>/answer-v<lượt>.md; đuôi .csv thì ghi CSV)')
    sp.add_argument('--round', type=int, metavar='N',
                    help='--set: lượt cần nhập (mặc định: lượt kế tiếp sau lượt cuối đã có trong attempts.csv)')
    sp.add_argument('--date', help='ngày làm (YYYY-MM-DD): cho các dòng CSV không có cột ngày, hoặc ngày của lượt --set (mặc định hôm nay)')
    sp.add_argument('--map', help='chỉ rõ cột: "tên cột=trường,tên cột=trường" (trường: %s)'
                    % ', '.join(['date', 'question_ref', 'correct', 'task_code', 'domain', 'item_type', 'round']))
    sp.add_argument('--eco', default='2026', choices=['2026', '2021'],
                    help='nhãn task trong file theo ECO 2026 (mặc định) hay 2021 (cần legacy_code trong eco_tasks.csv)')
    sp.add_argument('--skip-invalid', action='store_true', help='bỏ qua các dòng lỗi và nhập các dòng còn lại')
    sp.add_argument('--answer-template', action='store_true',
                    help='--set: tạo answer-v<lượt kế tiếp>.md mẫu trong question-bank/<bài test>/ (My Answer để trống)')
    sp.add_argument('--tag-template', action='store_true', help='--set: tạo/bổ sung data/tag_map.csv từ các tag trong questions.csv')
    sp.add_argument('--update-tasks', action='store_true', help='--set: gán task cho các câu đã nhập theo data/tag_map.csv')
    sp.set_defaults(func=cmd_import)

    sp = sub.add_parser('import-lms', parents=[common],
                        help='nhập trang "Attempt review" của Moodle LMS (file .html) thành một bài test, hoặc một lượt làm lại')
    sp.add_argument('file', help='file .html lưu từ trang Attempt review')
    sp.add_argument('--set', metavar='TÊN_BÀI_TEST', help='tên bài test = tên thư mục (mặc định lấy từ tiêu đề trang)')
    sp.add_argument('--title', help='tên hiển thị (mặc định là tiêu đề trang)')
    sp.add_argument('--date', help='ngày làm (YYYY-MM-DD; mặc định hôm nay, vì trang LMS không ghi ngày)')
    sp.add_argument('--set-minutes', type=int, metavar='M', help='bài test mới: số phút của cả bài test (mặc định ước tính từ số câu)')
    sp.add_argument('--domain', choices=['people', 'process', 'be'], help='domain cho mọi câu chưa có task (bài test mới)')
    sp.add_argument('--correct', metavar='N=X[,N=X]', help='đáp án đúng cho câu mà trang LMS không hiện dòng "The correct answer is" (ví dụ 84=A hoặc 12=B;D)')
    sp.add_argument('--classify', metavar='FILE', help='CSV q_no,task_code,tags[,domain] để gán task và tag cho từng câu (bài test mới)')
    sp.set_defaults(func=cmd_import_lms)

    sp = sub.add_parser('dashboard', parents=[common],
                        help='sinh out/dashboard.md (Markdown, chỉ đọc data/)')
    sp.add_argument('--out', default=os.path.join('out', 'dashboard.md'),
                    help='đường dẫn file Markdown (mặc định out/dashboard.md)')
    sp.add_argument('--open', action='store_true', help='mở file bằng ứng dụng mặc định của .md sau khi ghi')
    sp.set_defaults(func=cmd_dashboard)

    sp = sub.add_parser('report', parents=[common],
                        help='tính số liệu và quy tắc (chỉ đọc data/); --json ghi out/report.json')
    sp.add_argument('--json', action='store_true', help='ghi thêm out/report.json cho Claude đọc')
    sp.add_argument('--out', default=os.path.join('out', 'report.json'),
                    help='đường dẫn file JSON (mặc định out/report.json)')
    sp.set_defaults(func=cmd_report)
    return parser


def main(argv=None):
    setup_stdio()
    parser = build_parser()
    ns = parser.parse_args(argv)
    try:
        ctx = Ctx(ns.root, dry_run=ns.dry_run, force=ns.force)
        return ns.func(ctx, ns)
    except CliError as e:
        print('Lỗi: %s' % e, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
