#!/usr/bin/env python3
"""pmp.py - CLI cho dashboard on thi PMP.

Buoc 2: cac lenh NHAP LIEU.

    log      ghi mot phien hoc               -> data/study_log.csv
    well     ghi ngu / met / tai cong viec   -> data/wellbeing.csv
    error    ghi mot cau sai vao so loi      -> data/errors.csv
    retest   ghi ket qua lam lai cau loi     -> data/errors.csv (sua tai cho)
    mock     ghi mot bai mock                -> data/mocks.csv

Buoc 3-4: lenh BAO CAO (logic tinh nam o pmp_report.py).

    report   tinh module 1-8 va quy tac R1-R9, G1-G2, in tom tat; --json ghi out/report.json
             (chi DOC data/, khong bao gio ghi vao data/)

Buoc 4: ON TAP NGAT QUANG (quy tac lap lich nam o pmp_sr.py).

    sets     dang ky bai test (moi thu muc trong question-bank/ la mot bai test, ten thu muc = set_id):
             scan, add, list -> data/sets.csv, data/questions.csv;
             `sets check` kiem tra question.md / answer-v{x}.md / questions.csv / attempts.csv
    review   ghi mot luot lam lai ca de va xep lich luot sau -> review_sessions.csv, review_schedule.csv
    card     the Active Recall hop Leitner (add, review, list) -> cards.csv, card_reviews.csv
    plan     --show N: xem N ngay toi va viec den han (chi doc)

Buoc 5: DASHBOARD (logic ve nam o pmp_dashboard.py).

    dashboard  sinh out/dashboard.md: mot file Markdown (bang so lieu, khong co bieu do ve; chi doc data/)

Buoc 6: IMPORT ket qua tung cau (chuan hoa nam o pmp_import.py).

    import   <file.csv> --source <ten>   CSV tu nen tang luyen de -> data/attempts.csv
             --set <set_id> --answers <file.csv> [--round N] [--date D]   mot luot cua bai test
             (file CSV tam q_no,answer; dap an dung lay tu questions.csv, dap an da chon luu o attempts.answer);
             --set <set_id> --answer-template [--out FILE]   tao file CSV tam mau cho luot ke tiep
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

import pmp_sr  # noqa: E402

# Thu tu cot theo DATABASE.md muc 4.
SCHEMAS = {
    'study_log': ['date', 'minutes', 'activity', 'focus_1to5', 'task_codes'],
    'wellbeing': ['date', 'sleep_h', 'fatigue_1to5', 'work_load', 'note'],
    'errors': ['attempt_ref', 'date', 'task_code', 'root_cause', 'trap_type',
               'key_phrase', 'why_best', 'action', 'repeat', 'retest_d2', 'retest_d7'],
    'mocks': ['mock_id', 'date', 'source', 'total_pct', 'people_pct', 'process_pct',
              'be_pct', 'predictive_pct', 'agile_pct', 'hybrid_pct', 'minutes',
              'sec_per_q_s1', 'sec_per_q_s2', 'sec_per_q_s3', 'flagged', 'energy_pre'],
    # attempts.csv do lenh `import` tao; `report`, `dashboard` va `error` chi doc.
    # Domain, task, tag cua tung cau nam o questions.csv (tham chieu bang question_ref).
    'attempts': ['date', 'session_id', 'round', 'question_ref', 'first_attempt', 'item_type', 'answer', 'correct',
                 'time_sec', 'confidence', 'changed_answer', 'recall_pre'],
    # On tap ngat quang (DATABASE.md muc 4.7, 4.10-4.14)
    'sets': ['set_id', 'title', 'source', 'n_questions', 'minutes', 'status'],
    'questions': ['question_ref', 'set_id', 'q_no', 'select_n', 'correct_answer', 'tags', 'domain', 'task_code'],
    'review_sessions': ['session_id', 'set_id', 'round', 'date', 'scope', 'n_questions', 'n_correct'],
    'review_schedule': ['set_id', 'round', 'due_date', 'interval_days', 'status', 'session_id', 'note'],
    'cards': ['card_id', 'task_code', 'source_ref', 'origin', 'created', 'front', 'back', 'box',
              'last_review', 'next_due'],
    'card_reviews': ['card_id', 'date', 'result'],
    'adjustments': ['date', 'rule_code', 'trigger_value', 'action', 'approved', 'result_after_7d'],
}
TABLE_FILES = {
    'study_log': 'study_log.csv',
    'wellbeing': 'wellbeing.csv',
    'errors': 'errors.csv',
    'mocks': 'mocks.csv',
    'attempts': 'attempts.csv',
    'plan': 'plan.csv',
    'eco_tasks': 'eco_tasks.csv',
    'sets': 'sets.csv',
    'questions': 'questions.csv',
    'review_sessions': 'review_sessions.csv',
    'review_schedule': 'review_schedule.csv',
    'cards': 'cards.csv',
    'card_reviews': 'card_reviews.csv',
    'adjustments': 'adjustments.csv',
    'tag_map': 'tag_map.csv',
}

ACTIVITIES = ['read', 'video', 'questions', 'anki', 'error_review', 'mock']
WORK_LOADS = ['L', 'M', 'H']
ROOT_CAUSES = {
    1: 'hổng kiến thức',
    2: 'đọc sai/bỏ sót từ khóa',
    3: 'sai mindset PMI',
    4: 'bẫy đáp án gần đúng',
    5: 'áp lực thời gian/mệt',
    6: 'công thức/tính toán',
}
TRAP_TYPES = {
    1: 'bẫy từ khóa',
    2: 'chi tiết gây nhiễu',
    3: 'nhảy cóc',
    4: 'sai cấp',
    5: 'nhìn lại quá khứ',
}
CAUSES_WITH_TRAP = (2, 3, 4)
REPEAT_WINDOW_DAYS = 7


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
        return read_rows(self.path(name), SCHEMAS.get(name))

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


def check_study_window(ctx, d):
    start = date.fromisoformat(ctx.cfg['study_start'])
    end = date.fromisoformat(ctx.cfg['study_end'])
    if d == date.fromisoformat(ctx.cfg['rest_day']):
        warn('%s là ngày nghỉ hẳn trước kỳ thi.' % vn(d))
    elif d < start or d > end:
        warn('%s nằm ngoài khoảng ôn %s đến %s.' % (vn(d), vn(start), vn(end)))


def date_default(ctx):
    return ctx.today.isoformat()


# ------------------------------------------------------------------------ log
LOG_FIELDS = [
    F('date', 'date', p_date, 'Ngày (YYYY-MM-DD)', default=date_default,
      help='Ngày học, mặc định hôm nay (YYYY-MM-DD)'),
    F('minutes', 'minutes', p_int(1, 720), 'Số phút học'),
    F('activity', 'activity', p_choice(ACTIVITIES), 'Hoạt động (%s)' % '/'.join(ACTIVITIES)),
    F('focus', 'focus', p_int(1, 5), 'Mức tập trung 1-5',
      help='Mức tập trung 1-5 (giờ hiệu quả = phút x tập trung / 5)'),
    F('tasks', 'tasks', p_tasks, 'Mã task, ví dụ PR1;PR2', required=False,
      help='Mã task đã học, cách nhau bằng ; hoặc dấu phẩy (không bắt buộc)'),
]


def cmd_log(ctx, ns):
    vals, errs = resolve(ctx, LOG_FIELDS, ns)
    if errs:
        return fail(errs)
    d = vals['date']
    check_study_window(ctx, d)
    row = {
        'date': d.isoformat(),
        'minutes': vals['minutes'],
        'activity': vals['activity'],
        'focus_1to5': vals['focus'],
        'task_codes': vals['tasks'] or '',
    }
    ctx.save_new('study_log', row)
    # Tong ket ngay: hien thi de anh thay ngay tien do so voi ke hoach.
    rows = [r for r in ctx.table('study_log') if r['date'] == row['date']]
    if ctx.dry_run:
        rows.append(dict((k, str(v)) for k, v in row.items()))
    minutes = sum(int(r['minutes']) for r in rows)
    effective = sum(int(r['minutes']) * int(r['focus_1to5']) / 5.0 for r in rows)
    plan = ctx.plan.get(row['date'])
    line = 'Ngày %s: %d phút, giờ hiệu quả %s phút' % (vn(d), minutes, fmt_num(round(effective, 1)))
    if plan:
        line += ', kế hoạch %s phút' % plan['planned_min']
        if plan['is_buffer'] == '1':
            line += ' (ngày dự phòng)'
    print(line + '.')
    if minutes > 600:
        warn('tổng %d phút trong một ngày; kiểm tra lại có nhập trùng không.' % minutes)
    return 0


# ----------------------------------------------------------------------- well
WELL_FIELDS = [
    F('date', 'date', p_date, 'Ngày (YYYY-MM-DD)', default=date_default,
      help='Ngày, mặc định hôm nay (YYYY-MM-DD)'),
    F('sleep', 'sleep', p_float(0, 24), 'Số giờ ngủ đêm qua', help='Số giờ ngủ, ví dụ 6.5'),
    F('fatigue', 'fatigue', p_int(1, 5), 'Mức mệt 1-5'),
    F('work', 'work', p_choice(WORK_LOADS, upper=True), 'Tải công việc (L/M/H)',
      help='Tải công việc hôm nay: L thấp, M vừa, H cao'),
    F('note', 'note', p_text(), 'Ghi chú', required=False, help='Ghi chú tự do (ốm, đi công tác...)'),
]


def cmd_well(ctx, ns):
    vals, errs = resolve(ctx, WELL_FIELDS, ns)
    if errs:
        return fail(errs)
    d = vals['date']
    check_study_window(ctx, d)
    row = {
        'date': d.isoformat(),
        'sleep_h': fmt_num(vals['sleep']),
        'fatigue_1to5': vals['fatigue'],
        'work_load': vals['work'],
        'note': vals['note'] or '',
    }
    rows = ctx.table('wellbeing')
    exists = any(r['date'] == row['date'] for r in rows)
    if exists and not ns.replace:
        return fail(['đã có dòng ngày %s trong %s; thêm --replace nếu muốn thay.' % (vn(d), ctx.rel('wellbeing'))])
    if exists:
        if ctx.dry_run:
            print('[dry-run] Sẽ thay dòng ngày %s: %s' % (vn(d), row_preview('wellbeing', row)))
        else:
            new_rows = [row if r['date'] == row['date'] else r for r in rows]
            backup = rewrite_rows(ctx, ctx.path('wellbeing'), SCHEMAS['wellbeing'], new_rows)
            print('Đã thay dòng ngày %s trong %s: %s' % (vn(d), ctx.rel('wellbeing'), row_preview('wellbeing', row)))
            print('Bản sao lưu: %s' % os.path.relpath(backup, ctx.root))
    else:
        ctx.save_new('wellbeing', row)
    if vals['sleep'] < ctx.cfg['sleep_warn_h'] or vals['fatigue'] >= ctx.cfg['fatigue_warn']:
        print('Lưu ý: chạm ngưỡng quy tắc R5 (ngủ <%s giờ hoặc mệt >=%s). '
              '`report` sẽ xét thêm điều kiện hai ngày liền.' % (ctx.cfg['sleep_warn_h'], ctx.cfg['fatigue_warn']))
    return 0


# ---------------------------------------------------------------------- error
ERROR_FIELDS = [
    F('ref', 'ref', p_ref, 'Mã câu sai, ví dụ domain-people-Q6'),
    F('task', 'task', p_task, 'Mã task, ví dụ BE3'),
    F('cause', 'cause', p_int(1, 6), 'Nguyên nhân 1-6',
      help='Nguyên nhân: ' + '; '.join('%d=%s' % kv for kv in sorted(ROOT_CAUSES.items()))),
    F('trap', 'trap', p_int(1, 5), 'Loại bẫy 1-5 (chỉ khi nguyên nhân 2/3/4)', required=False,
      help='Loại bẫy: ' + '; '.join('%d=%s' % kv for kv in sorted(TRAP_TYPES.items()))),
    F('phrase', 'phrase', p_text(), 'Cụm từ then chốt trong đề (bắt buộc khi nguyên nhân 2/3/4)',
      required=False),
    F('why', 'why', p_text(), 'Vì sao đáp án đúng nhất ở đúng thời điểm đó',
      help='Vì sao đáp án đúng là đúng nhất tại thời điểm đề hỏi (dòng "Câu hỏi thực chất là gì?")'),
    F('action', 'action', p_text(), 'Việc cụ thể sẽ làm để sửa lỗi này'),
    F('date', 'date', p_date, 'Ngày (YYYY-MM-DD)', default=date_default,
      help='Ngày ghi lỗi, mặc định hôm nay'),
    F('repeat', 'repeat', p_int(0, 1), 'Lỗi lặp (0/1)', required=False, default=None,
      help='0/1; bỏ trống để script tự xác định theo quy tắc lỗi lặp 7 ngày'),
]


def is_repeat(ctx, rows, d, ref, task, cause, trap):
    """Loi lap: trong 7 ngay truoc co cung cau sai, hoac cung task + nguyen nhan (+ loai bay)."""
    lo = d - timedelta(days=REPEAT_WINDOW_DAYS)
    for r in rows:
        rd = date.fromisoformat(r['date'])
        if not lo <= rd <= d:
            continue
        if r['attempt_ref'] == ref:
            return True
        same_trap = (r['trap_type'] or '') == ('' if trap is None else str(trap))
        if r['task_code'] == task and r['root_cause'] == str(cause) and same_trap:
            return True
    return False


def cmd_error(ctx, ns):
    vals, errs = resolve(ctx, ERROR_FIELDS, ns)
    cause, trap = vals['cause'], vals['trap']
    if cause is not None:
        if trap is not None and cause not in CAUSES_WITH_TRAP:
            errs.append('--trap chỉ dùng khi nguyên nhân là 2, 3 hoặc 4 (nhận được nguyên nhân %d).' % cause)
        if cause in CAUSES_WITH_TRAP and not vals['phrase']:
            errs.append('nguyên nhân %d cần --phrase: cụm từ then chốt anh đã bỏ sót hoặc bị lừa.' % cause)
    if errs:
        return fail(errs)
    d = vals['date']
    check_study_window(ctx, d)
    ref = vals['ref']

    # Khoa ngoai: attempt_ref phai co trong attempts.csv hoac mocks.csv (khi bang do da co du lieu).
    attempts = read_rows(ctx.path('attempts'))
    mocks = ctx.table('mocks')
    if attempts or mocks:
        known = set(r.get('question_ref', '') for r in attempts) | set(r['mock_id'] for r in mocks)
        if ref not in known and not ctx.force:
            return fail(['mã câu "%s" chưa có trong attempts.csv hoặc mocks.csv; '
                         'nhập (import) kết quả làm bài trước, hoặc dùng --force.' % ref])
    else:
        warn('attempts.csv chưa có dữ liệu nên chưa kiểm tra được mã câu "%s".' % ref)

    rows = ctx.table('errors')
    if any(r['attempt_ref'] == ref and r['date'] == d.isoformat() for r in rows) and not ctx.force:
        return fail(['đã có lỗi của câu "%s" ngày %s; dùng --force nếu thật sự muốn ghi thêm.' % (ref, vn(d))])

    if vals['repeat'] is None:
        repeat = 1 if is_repeat(ctx, rows, d, ref, vals['task'], cause, trap) else 0
        repeat_note = ' (tự xác định)'
    else:
        repeat = vals['repeat']
        repeat_note = ''
    row = {
        'attempt_ref': ref,
        'date': d.isoformat(),
        'task_code': vals['task'],
        'root_cause': cause,
        'trap_type': trap if trap is not None else '',
        'key_phrase': vals['phrase'] or '',
        'why_best': vals['why'],
        'action': vals['action'],
        'repeat': repeat,
        'retest_d2': '',
        'retest_d7': '',
    }
    ctx.save_new('errors', row)
    print('Nguyên nhân %d: %s%s. Lỗi lặp: %s%s.'
          % (cause, ROOT_CAUSES[cause], ' / bẫy %d: %s' % (trap, TRAP_TYPES[trap]) if trap else '',
             'có' if repeat else 'không', repeat_note))
    if cause in CAUSES_WITH_TRAP and trap is None:
        warn('chưa chọn --trap; điền loại bẫy (1-5) để Pareto chỉ ra loại bẫy anh hay dính.')
    print('Làm lại câu này: D+2 vào %s, D+7 vào %s (ghi kết quả bằng `retest`).'
          % (vn(d + timedelta(days=2)), vn(d + timedelta(days=7))))
    return 0


# --------------------------------------------------------------------- retest
RETEST_FIELDS = [
    F('ref', 'ref', p_ref, 'Mã câu đã làm lại'),
    F('stage', 'stage', p_choice(['d2', 'd7']), 'Lần làm lại (d2 hoặc d7)'),
    F('result', 'result', p_int(0, 1), 'Kết quả (1 đúng, 0 sai)'),
]


def retest_due(row, stage):
    return date.fromisoformat(row['date']) + timedelta(days=2 if stage == 'd2' else 7)


def cmd_retest(ctx, ns):
    rows = ctx.table('errors')
    if ns.list:
        pending = []
        upcoming = 0
        for r in rows:
            for stage in ('d2', 'd7'):
                if r['retest_' + stage] != '':
                    continue
                due = retest_due(r, stage)
                if due <= ctx.today:
                    pending.append((due, r['attempt_ref'], stage, r['task_code']))
                else:
                    upcoming += 1
        pending.sort()
        if not pending:
            print('Không có câu lỗi nào đến hạn làm lại hôm nay (%s).' % vn(ctx.today))
        else:
            print('Câu lỗi đến hạn làm lại (tính đến %s):' % vn(ctx.today))
            for due, ref, stage, task in pending:
                late = (ctx.today - due).days
                print('  %-4s %-28s %-5s hạn %s%s' % (stage.upper(), ref, task, vn(due),
                                                     ' (trễ %d ngày)' % late if late else ''))
        if upcoming:
            print('Còn %d lượt làm lại chưa đến hạn.' % upcoming)
        return 0

    vals, errs = resolve(ctx, RETEST_FIELDS, ns)
    if errs:
        return fail(errs)
    ref, stage, result = vals['ref'], vals['stage'], vals['result']
    matches = [r for r in rows if r['attempt_ref'] == ref]
    if not matches:
        return fail(['không thấy câu "%s" trong %s; ghi lỗi bằng `error` trước.' % (ref, ctx.rel('errors'))])
    target = matches[-1]
    field = 'retest_' + stage
    if target[field] != '' and not ctx.force:
        return fail(['%s của câu "%s" đã ghi là %s; dùng --force nếu muốn ghi đè.' % (field, ref, target[field])])
    due = retest_due(target, stage)
    if due > ctx.today:
        warn('chưa đến hạn %s (%s); vẫn ghi nhận kết quả.' % (stage.upper(), vn(due)))
    if ctx.dry_run:
        print('[dry-run] Sẽ đặt %s = %d cho câu %s' % (field, result, ref))
        return 0
    target[field] = str(result)
    backup = rewrite_rows(ctx, ctx.path('errors'), SCHEMAS['errors'], rows)
    print('Đã ghi %s = %d cho câu %s trong %s.' % (field, result, ref, ctx.rel('errors')))
    print('Bản sao lưu: %s' % os.path.relpath(backup, ctx.root))
    if result == 0:
        print('Vẫn sai: xem lại nguyên nhân và `why_best` của câu này, cân nhắc tạo thẻ ôn.')
    return 0


# ----------------------------------------------------------------------- mock
MOCK_FIELDS = [
    F('date', 'date', p_date, 'Ngày làm mock (YYYY-MM-DD)', default=date_default),
    F('source', 'source', p_source, 'Nguồn đề (study_hall, prepcast, tia, lms...)'),
    F('total', 'total', p_float(0, 100, '%'), '% đúng tổng'),
    F('people', 'people', p_float(0, 100, '%'), '% đúng domain People'),
    F('process', 'process', p_float(0, 100, '%'), '% đúng domain Process'),
    F('be', 'be', p_float(0, 100, '%'), '% đúng domain Business Environment'),
    F('predictive', 'predictive', p_float(0, 100, '%'), '% đúng nhóm predictive', required=False),
    F('agile', 'agile', p_float(0, 100, '%'), '% đúng nhóm agile', required=False),
    F('hybrid', 'hybrid', p_float(0, 100, '%'), '% đúng nhóm hybrid', required=False),
    F('minutes', 'minutes', p_int(1, 600), 'Tổng số phút làm bài', required=False),
    F('s1', 's1', p_float(1, 600), 'Giây/câu phần 1', required=False),
    F('s2', 's2', p_float(1, 600), 'Giây/câu phần 2', required=False),
    F('s3', 's3', p_float(1, 600), 'Giây/câu phần 3', required=False),
    F('flagged', 'flagged', p_int(0, 200), 'Số câu đánh dấu', required=False),
    F('energy', 'energy', p_int(1, 5), 'Năng lượng trước khi làm 1-5', required=False),
    F('id', 'id', p_ref, 'Mã mock (bỏ trống để tự đánh số mock-N)', required=False),
]


def next_mock_id(rows):
    top = 0
    for r in rows:
        m = re.match(r'^mock-(\d+)$', r['mock_id'])
        if m:
            top = max(top, int(m.group(1)))
    return 'mock-%d' % (top + 1)


def num_or_blank(v):
    return '' if v is None else fmt_num(v)


def cmd_mock(ctx, ns):
    vals, errs = resolve(ctx, MOCK_FIELDS, ns)
    rows = ctx.table('mocks')
    mock_id = vals['id'] or next_mock_id(rows)
    if any(r['mock_id'] == mock_id for r in rows):
        errs.append('mã mock "%s" đã tồn tại trong %s.' % (mock_id, ctx.rel('mocks')))
    if errs:
        return fail(errs)
    d = vals['date']
    check_study_window(ctx, d)
    row = {
        'mock_id': mock_id,
        'date': d.isoformat(),
        'source': vals['source'],
        'total_pct': num_or_blank(vals['total']),
        'people_pct': num_or_blank(vals['people']),
        'process_pct': num_or_blank(vals['process']),
        'be_pct': num_or_blank(vals['be']),
        'predictive_pct': num_or_blank(vals['predictive']),
        'agile_pct': num_or_blank(vals['agile']),
        'hybrid_pct': num_or_blank(vals['hybrid']),
        'minutes': num_or_blank(vals['minutes']),
        'sec_per_q_s1': num_or_blank(vals['s1']),
        'sec_per_q_s2': num_or_blank(vals['s2']),
        'sec_per_q_s3': num_or_blank(vals['s3']),
        'flagged': num_or_blank(vals['flagged']),
        'energy_pre': num_or_blank(vals['energy']),
    }
    ctx.save_new('mocks', row)

    weights = ctx.cfg['domain_weights']
    weighted = (weights['people'] * vals['people'] + weights['process'] * vals['process']
                + weights['be'] * vals['be'])
    if abs(weighted - vals['total']) > 5:
        warn('%% tổng %s lệch %s điểm so với trung bình có trọng số của 3 domain (%s); '
             'kiểm tra lại số liệu hoặc ghi chú vì câu pretest.'
             % (fmt_num(vals['total']), fmt_num(round(abs(weighted - vals['total']), 1)),
                fmt_num(round(weighted, 1))))
    planned = sorted(k for k, r in ctx.plan.items() if r['checkpoint'] == 'mock')
    if row['date'] not in planned:
        print('Lưu ý: %s không phải ngày mock theo plan.csv (mock theo kế hoạch: %s).'
              % (vn(d), ', '.join(vn(date.fromisoformat(k)) for k in planned)))
    if vals['source'] not in ctx.cfg['readiness_by_source']:
        print('Lưu ý: nguồn "%s" chưa có ngưỡng riêng trong config.json; sẽ dùng ngưỡng "other".' % vals['source'])
    print('Nhớ ghi giờ học của bài mock để tính vào SPI: '
          'python pmp.py log --date %s --activity mock --minutes <số phút> --focus <1-5>' % row['date'])
    return 0


# ------------------------------------------------------ sets / review / card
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
ACTION_TEXT = {
    'start': 'lượt đầu',
    'advance': 'điểm đạt ngưỡng nên giãn khoảng cách',
    'reset': 'điểm thấp nên quay về khoảng cách đầu',
    'repeat': 'điểm ở giữa nên lặp lại khoảng cách',
}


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
    if s['status'] != 'active' and not ctx.force:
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
    current = None
    if round_no >= 2:
        current = int(due_row['interval_days']) if due_row is not None and due_row['interval_days'] != '' \
            else gaps[min(round_no - 2, len(gaps) - 1)]
    interval, action = pmp_sr.next_interval(gaps, current, score, cfg['set_review_advance_pct'],
                                            cfg['set_review_reset_pct'])
    new_rows, status_changed = [], False
    msg = head
    if notes:
        msg += ' (' + '; '.join(notes) + ')'
    if interval is None:
        s['status'] = 'mastered'
        status_changed = True
        msg += '. Đạt ngưỡng ở khoảng cách cuối: đề chuyển sang mastered, không xếp lịch nữa.'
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
            plan_minutes = dict((date.fromisoformat(k), int(v['planned_min'])) for k, v in ctx.plan.items())
            due, shift_notes = pmp_sr.place_due(
                d + timedelta(days=interval), int(s.get('minutes') or 0) or est_minutes(ctx, set_n), cutoff, cfg['set_review_max_per_day'],
                cfg['set_review_max_shift_days'], load, plan_minutes)
            if due is None:
                msg += '. Không xếp được lượt sau: %s.' % '; '.join(shift_notes)
            else:
                note_parts = [ACTION_TEXT[action]] + shift_notes
                if round_no == 1 and score < cfg['set_review_reset_pct']:
                    note_parts.append('điểm lượt 1 dưới %d%%: nên xem lại kiến thức trước khi làm lại'
                                      % cfg['set_review_reset_pct'])
                new_rows.append({'set_id': sid, 'round': round_no + 1, 'due_date': due.isoformat(),
                                 'interval_days': interval, 'status': 'pending', 'session_id': '',
                                 'note': '; '.join(note_parts)})
                msg += '. Khoảng cách tiếp theo %d ngày (%s) -> lượt %d hạn %s' % (
                    interval, ACTION_TEXT[action], round_no + 1, vn(due))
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


CARD_ORIGINS = ['knowledge', 'error', 'leech', 'manual']
CARD_FIELDS = [
    F('id', 'id', p_ref, 'Mã thẻ, ví dụ c-1'),
    F('task', 'task', p_task, 'Mã task, ví dụ PR5'),
    F('front', 'front', p_text(), 'Mặt trước (câu hỏi)'),
    F('back', 'back', p_text(), 'Mặt sau (đáp án)'),
    F('source', 'source', p_text(), 'Nguồn: file knowledge/pmp_*.md hoặc mã câu', required=False),
    F('origin', 'origin', p_choice(CARD_ORIGINS), 'Nguồn gốc (%s)' % '/'.join(CARD_ORIGINS),
      required=False, default='manual'),
    F('result', 'result', p_int(0, 1), 'Kết quả tự nhớ (1 nhớ đúng, 0 không nhớ)'),
    F('date', 'date', p_date, 'Ngày (YYYY-MM-DD)', default=date_default),
]
CARD_ACTION_FIELDS = {'add': ('task', 'front', 'back', 'source', 'origin', 'date'),
                      'review': ('id', 'result', 'date'), 'list': ()}


def cmd_card(ctx, ns):
    cfg = ctx.cfg
    cards = ctx.table('cards')
    if ns.action == 'list':
        pool = cards if ns.all else [c for c in cards if c['next_due'] and date.fromisoformat(c['next_due']) <= ctx.today]
        pool = sorted(pool, key=lambda c: (c['next_due'], c['card_id']))
        overdue = [c for c in cards if c['next_due'] and date.fromisoformat(c['next_due']) < ctx.today]
        if not pool:
            print('Không có thẻ nào đến hạn hôm nay (%s).' % vn(ctx.today))
        for c in pool:
            late = (ctx.today - date.fromisoformat(c['next_due'])).days
            front = c['front'] if len(c['front']) <= 60 else c['front'][:57] + '...'
            print('%-8s %-5s hộp %s  hạn %s%s  %s' % (c['card_id'], c['task_code'], c['box'],
                                                      vn(date.fromisoformat(c['next_due'])),
                                                      ' (trễ %d ngày)' % late if late > 0 else '', front))
        print('Tổng %d thẻ, %d quá hạn (khối lượng một ngày: %d).' % (len(cards), len(overdue), cfg['card_daily_volume']))
        return 0

    wanted = CARD_ACTION_FIELDS[ns.action]
    vals, errs = resolve(ctx, [f for f in CARD_FIELDS if f.name in wanted], ns)
    if errs:
        return fail(errs)
    d = vals['date']
    if ns.action == 'add':
        top = 0
        for c in cards:
            m = re.match(r'^c-(\d+)$', c['card_id'])
            if m:
                top = max(top, int(m.group(1)))
        card_id = 'c-%d' % (top + 1)
        ctx.save_new('cards', {
            'card_id': card_id, 'task_code': vals['task'], 'source_ref': vals['source'] or '',
            'origin': vals['origin'], 'created': d.isoformat(), 'front': vals['front'], 'back': vals['back'],
            'box': 1, 'last_review': '', 'next_due': d.isoformat()})
        print('Thẻ %s đến hạn ôn đầu tiên: %s.' % (card_id, vn(d)))
        return 0

    # review
    card = next((c for c in cards if c['card_id'] == vals['id']), None)
    if card is None:
        return fail(['không thấy thẻ "%s" trong cards.csv.' % vals['id']])
    reviews = ctx.table('card_reviews')
    if any(r['card_id'] == card['card_id'] and r['date'] == d.isoformat() for r in reviews) and not ctx.force:
        return fail(['thẻ %s đã được ôn ngày %s; dùng --force nếu ôn thêm lần nữa.' % (card['card_id'], vn(d))])
    box = pmp_sr.card_next_box(int(card['box']), vals['result'])
    due = pmp_sr.card_next_due(d, box, cfg['card_box_gaps_days'])
    summary = 'Thẻ %s: %s -> hộp %d, ôn lại ngày %s.' % (card['card_id'], 'nhớ đúng' if vals['result'] else 'chưa nhớ',
                                                         box, vn(due))
    if ctx.dry_run:
        print('[dry-run] ' + summary)
        return 0
    card.update({'box': box, 'last_review': d.isoformat(), 'next_due': due.isoformat()})
    rewrite_rows(ctx, ctx.path('cards'), SCHEMAS['cards'], cards)
    ctx.save_new('card_reviews', {'card_id': card['card_id'], 'date': d.isoformat(), 'result': vals['result']})
    print(summary)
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
        print('%s %s D%s %s: %s phút%s - %s' % (vn(d)[:5], WEEKDAYS[d.weekday()], r['day_no'], r['phase'],
                                                r['planned_min'], tag, r['focus']))
        for s in sched:
            if s['due_date'] == r['date']:
                print('    Làm lại đề %s lượt %s (hạn hôm nay)' % (s['set_id'], s['round']))
    overdue = [s for s in sched if date.fromisoformat(s['due_date']) < ctx.today]
    for s in overdue:
        print('Quá hạn: đề %s lượt %s (hạn %s)' % (s['set_id'], s['round'], vn(date.fromisoformat(s['due_date']))))
    cards = ctx.table('cards')
    due_cards = [c for c in cards if c['next_due'] and date.fromisoformat(c['next_due']) <= ctx.today]
    if cards:
        print('Thẻ đến hạn hôm nay: %d (chạy `card list`).' % len(due_cards))
    errs = ctx.table('errors')
    pending = 0
    for e in errs:
        for stage, k in (('retest_d2', 2), ('retest_d7', 7)):
            if e[stage] == '' and date.fromisoformat(e['date']) + timedelta(days=k) <= ctx.today:
                pending += 1
    if pending:
        print('Câu lỗi đến hạn làm lại: %d (chạy `retest --list`).' % pending)
    return 0


# --------------------------------------------------------------------- report
def build_report_for(ctx):
    """Doc cac bang trong data/ (chi doc) va tinh bao cao day du."""
    import pmp_report

    tables = {}
    for name in ('study_log', 'wellbeing', 'attempts', 'questions', 'errors', 'mocks', 'sets', 'review_sessions',
                 'review_schedule', 'cards', 'card_reviews', 'adjustments'):
        tables[name] = ctx.table(name)
    inp = {
        'cfg': ctx.cfg, 'today': ctx.today,
        'tasks': list(ctx.tasks.values()), 'plan': list(ctx.plan.values()),
        'table_status': dict((k, len(v)) for k, v in tables.items()),
        'generated_at': datetime.now().isoformat(timespec='seconds'),
    }
    inp.update(tables)
    return pmp_report.build_report(inp)


def cmd_report(ctx, ns):
    """Tinh so lieu module 1-8 va quy tac tu data/; CHI DOC data/, chi ghi out/report.json."""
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
             'nhưng không nối được với sổ lỗi.' % stats['generated_refs'])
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
        'existing': existing, 'existing_keys': keys, 'set_type': ns.set_type, 'mock_id': ns.mock_id,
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


def write_answer_template(ctx, imp, s, round_no, d, out):
    """Tao file CSV tam q_no,answer mau cho luot tiep theo (cot answer de trong)."""
    sid = s['set_id']
    target = os.path.abspath(out) if out else os.path.join(ctx.root, 'out', 'answers-%s-v%d.csv' % (sid, round_no))
    rel = os.path.relpath(target, ctx.root).replace(os.sep, '/')
    if os.path.exists(target):
        return fail(['%s đã có. Điền cột answer trong file đó rồi chạy `python pmp.py import --set %s --answers %s`; '
                     'không ghi đè file đã có.' % (rel, sid, rel)])
    n = int(s['n_questions'])
    if ctx.dry_run:
        print('[dry-run] Sẽ tạo %s (%d câu, lượt %d, ngày %s).' % (rel, n, round_no, vn(d)))
        return 0
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with io.open(target, 'w', encoding='utf-8', newline='\n') as f:
        f.write(imp.answers_template(n))
    print('Đã tạo %s (%d câu, lượt %d). File tạm này không phải dữ liệu lưu trữ: sau khi nhập, đáp án nằm ở attempts.csv.'
          % (rel, n, round_no))
    print('Điền cột answer cho từng câu (A-F, nhiều đáp án cách nhau bằng ;), rồi chạy: '
          'python pmp.py import --set %s --answers %s --date %s' % (sid, rel, d.isoformat()))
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
        changed = 0
        qrows = ctx.table('questions')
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

    if not ns.answers:
        return fail(['cần --answers <file.csv> (cột q_no,answer). Tạo bản mẫu bằng: '
                     'python pmp.py import --set %s --answer-template' % sid])
    if problems:
        for name, errs in problems:
            print_bank_errors(name, errs)
        return fail(['bài test %s chưa hợp lệ (%d lỗi); sửa theo DATABASE.md mục 4.15–4.16 (hoặc chạy `sets check`) '
                     'rồi chạy lại. Không ghi gì.' % (sid, sum(len(e) for _, e in problems))])
    apath = os.path.abspath(ns.answers)
    if not os.path.isfile(apath):
        return fail(['không thấy file đáp án %s.' % ns.answers])
    aname = os.path.relpath(apath, ctx.root).replace(os.sep, '/') if apath.startswith(ctx.root) else apath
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
    if sess is None:
        rc = record_set_round(ctx, s, sets, 'full', correct, n, d)
        if rc:
            return rc
    if ctx.dry_run:
        import_summary(ctx, out, stats, '[dry-run] Sẽ ghi')
        return 0
    backup_file(ctx, ctx.path('attempts'))
    append_rows(ctx.path('attempts'), SCHEMAS['attempts'], out)
    import_summary(ctx, out, stats, 'Đã ghi')
    return 0


def sets_check(ctx):
    """Kiem tra moi bai test: question.md, answer-v{x}.md, questions.csv, khop attempts.csv / review_sessions.csv.
    0 neu khong co van de."""
    import pmp_import as imp

    sets = ctx.table('sets')
    if not sets:
        print('Chưa có bài test nào trong sets.csv. Chạy `python pmp.py sets scan` để đăng ký các thư mục trong question-bank/.')
        return 0
    attempts = ctx.table('attempts')
    sessions = ctx.table('review_sessions')
    problems = 0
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
            answers, aerrs = imp.parse_answer_file(read_text_any(files[rnd])[0])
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
    res = lh.parse_attempt(html, os.path.dirname(os.path.abspath(path)))
    if res['problems']:
        print('File %s không đọc được hoàn toàn:' % path, file=sys.stderr)
        for q, msg in res['problems'][:25]:
            print('  %s%s' % ('câu %d: ' % q if q else '', msg), file=sys.stderr)
        return fail(['%d vấn đề khi đọc trang LMS. Không ghi gì.' % len(res['problems'])])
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
        if s['status'] != 'active' and not ctx.force:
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
                    'answer': lh.letters(chosen), 'correct': ok, 'time_sec': '', 'confidence': '',
                    'changed_answer': '', 'recall_pre': '', '_domain': dom})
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


# ------------------------------------------------------------------ dashboard
def cmd_dashboard(ctx, ns):
    """Sinh out/dashboard.md (mot file Markdown). Chi doc data/."""
    import pmp_dashboard

    rep = build_report_for(ctx)
    page = pmp_dashboard.render(rep)
    out_path = ns.out if os.path.isabs(ns.out) else os.path.join(ctx.root, ns.out)
    try:
        rel = os.path.relpath(out_path, ctx.root)
    except ValueError:                      # Windows: file nam o o dia khac thu muc du an
        rel = out_path
    kb = max(1, len(page.encode('utf-8')) // 1024)
    if ctx.dry_run:
        print('[dry-run] Sẽ ghi %s (%d KB).' % (rel, kb))
        return 0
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
        prog='pmp.py', description='Dashboard ôn thi PMP: nhập liệu, ôn tập ngắt quãng, báo cáo.')
    sub = parser.add_subparsers(dest='command', metavar='LỆNH')
    sub.required = True

    sp = sub.add_parser('log', parents=[common], help='ghi một phiên học')
    add_args(sp, LOG_FIELDS)
    sp.set_defaults(func=cmd_log)

    sp = sub.add_parser('well', parents=[common], help='ghi giấc ngủ, mệt, tải công việc')
    add_args(sp, WELL_FIELDS)
    sp.add_argument('--replace', action='store_true', help='thay dòng của ngày đã có (có sao lưu)')
    sp.set_defaults(func=cmd_well)

    sp = sub.add_parser('error', parents=[common], help='ghi một câu sai vào sổ lỗi')
    add_args(sp, ERROR_FIELDS)
    sp.set_defaults(func=cmd_error)

    sp = sub.add_parser('retest', parents=[common], help='ghi kết quả làm lại câu lỗi (D+2, D+7) hoặc liệt kê câu đến hạn')
    add_args(sp, RETEST_FIELDS)
    sp.add_argument('--list', action='store_true', help='liệt kê các câu lỗi đến hạn làm lại')
    sp.set_defaults(func=cmd_retest)

    sp = sub.add_parser('mock', parents=[common], help='ghi một bài mock')
    add_args(sp, MOCK_FIELDS)
    sp.set_defaults(func=cmd_mock)

    sp = sub.add_parser('sets', parents=[common],
                        help='đăng ký, liệt kê và kiểm tra các đề có thể làm lại (scan, add, list, check)')
    sp.add_argument('action', choices=['scan', 'add', 'list', 'check'])
    add_args(sp, SET_FIELDS)
    sp.set_defaults(func=cmd_sets)

    sp = sub.add_parser('review', parents=[common], help='ghi một lượt làm lại cả đề và xếp lịch lượt sau')
    add_args(sp, REVIEW_FIELDS)
    sp.set_defaults(func=cmd_review)

    sp = sub.add_parser('card', parents=[common], help='thẻ Active Recall (add, review, list)')
    sp.add_argument('action', choices=['add', 'review', 'list'])
    add_args(sp, CARD_FIELDS)
    sp.add_argument('--all', action='store_true', help='card list: liệt kê cả thẻ chưa đến hạn')
    sp.set_defaults(func=cmd_card)

    sp = sub.add_parser('plan', parents=[common], help='xem kế hoạch N ngày tới và việc đến hạn')
    sp.add_argument('--show', default='3', metavar='N', help='số ngày hiển thị (mặc định 3)')
    sp.set_defaults(func=cmd_plan)

    sp = sub.add_parser('import', parents=[common],
                        help='nhập kết quả từng câu: file CSV từ nền tảng luyện đề, hoặc --set một lượt làm bài test trong question-bank/')
    sp.add_argument('file', nargs='?', help='file CSV xuất từ nền tảng luyện đề')
    sp.add_argument('--source', help='tên nguồn đề (study_hall, prepcast, tia, ...); bắt buộc với file CSV')
    sp.add_argument('--set', metavar='TÊN_BÀI_TEST',
                    help='nhập một lượt làm bài test đã đăng ký (tên thư mục trong question-bank/, ví dụ domain-people)')
    sp.add_argument('--answers', metavar='FILE',
                    help='--set: file CSV tạm q_no,answer (đáp án đã chọn của mọi câu); mẫu tạo bằng --answer-template')
    sp.add_argument('--out', help='--set --answer-template: nơi ghi file mẫu (mặc định out/answers-<bài test>-v<lượt>.csv)')
    sp.add_argument('--round', type=int, metavar='N',
                    help='--set: lượt cần nhập (mặc định: lượt kế tiếp sau lượt cuối đã có trong attempts.csv)')
    sp.add_argument('--date', help='ngày làm (YYYY-MM-DD): cho các dòng CSV không có cột ngày, hoặc ngày của lượt --set (mặc định hôm nay)')
    sp.add_argument('--map', help='chỉ rõ cột: "tên cột=trường,tên cột=trường" (trường: %s)'
                    % ', '.join(['date', 'question_ref', 'correct', 'task_code', 'domain', 'approach', 'item_type',
                                 'time_sec', 'confidence', 'changed_answer', 'round', 'mock_id']))
    sp.add_argument('--set-type', default='practice', choices=['practice', 'block', 'mock', 'review', 'retest'],
                    help='loại lượt làm (mặc định practice)')
    sp.add_argument('--mock-id', help='mã mock trong mocks.csv khi --set-type mock')
    sp.add_argument('--eco', default='2026', choices=['2026', '2021'],
                    help='nhãn task trong file theo ECO 2026 (mặc định) hay 2021 (cần legacy_code trong eco_tasks.csv)')
    sp.add_argument('--skip-invalid', action='store_true', help='bỏ qua các dòng lỗi và nhập các dòng còn lại')
    sp.add_argument('--answer-template', action='store_true',
                    help='--set: tạo file CSV tạm q_no,answer mẫu cho lượt kế tiếp (cột answer để trống)')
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
    sp.add_argument('--classify', metavar='FILE', help='CSV q_no,task_code,tags[,domain] để gán task và tag cho từng câu (bài test mới)')
    sp.set_defaults(func=cmd_import_lms)

    sp = sub.add_parser('dashboard', parents=[common],
                        help='sinh out/dashboard.md (Markdown, chỉ đọc data/)')
    sp.add_argument('--out', default=os.path.join('out', 'dashboard.md'),
                    help='đường dẫn file Markdown (mặc định out/dashboard.md)')
    sp.add_argument('--open', action='store_true', help='mở file bằng ứng dụng mặc định của .md sau khi ghi')
    sp.set_defaults(func=cmd_dashboard)

    sp = sub.add_parser('report', parents=[common],
                        help='tính số liệu module 1-8 và quy tắc (chỉ đọc data/); --json ghi out/report.json')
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
