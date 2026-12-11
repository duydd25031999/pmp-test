"""Doc trang "Attempt review" cua Moodle LMS (file .html luu tu trinh duyet) thanh du lieu bai test.

Ham thuan tuy: khong doc hay ghi file du an (chi doc file HTML duoc truyen vao qua `parse_attempt`).
Chi dung thu vien chuan (html.parser).

Moi trang review cho: tieu de bai, tung cau (de, cac lua chon a-f, lua chon da chon, dap an dung, trang thai).
Trang khong co ngay lam va so phut; nguoi dung truyen qua --date / --minutes.
"""
import itertools
import os
import re
import unicodedata
from html.parser import HTMLParser
from urllib.parse import unquote

VOID = {'br', 'img', 'input', 'hr', 'meta', 'link', 'col', 'area', 'base', 'wbr', 'source', 'track', 'embed', 'param'}
LETTERS = 'ABCDEF'


class Node(object):
    __slots__ = ('tag', 'attrs', 'children', 'parent')

    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.children = []
        self.parent = parent

    @property
    def classes(self):
        return (self.attrs.get('class') or '').split()

    def walk(self):
        for c in self.children:
            if isinstance(c, Node):
                yield c
                for x in c.walk():
                    yield x

    def find_all(self, tag=None, cls=None):
        return [n for n in self.walk() if (tag is None or n.tag == tag) and (cls is None or cls in n.classes)]

    def find(self, tag=None, cls=None):
        r = self.find_all(tag, cls)
        return r[0] if r else None

    def text(self):
        out = []
        for c in self.children:
            out.append(c.text() if isinstance(c, Node) else c)
        return ''.join(out)


class _Builder(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.root = Node('#root')
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse_dom(html):
    b = _Builder()
    b.feed(html)
    b.close()
    return b.root


# ---------------------------------------------------------------- HTML -> Markdown
def norm_space(s):
    return re.sub(r'[ \t\r\f\v ]+', ' ', s).strip()


def to_markdown(node, images, base_dir):
    """Chuyen mot nut (qtext hoac noi dung mot lua chon) thanh Markdown don gian.
    Cac anh <img> duoc ghi vao `images` (danh sach duong dan nguon) va thay bang ![alt](images/<ten>)."""
    parts = []

    def emit(n):
        for c in n.children:
            if not isinstance(c, Node):
                parts.append(re.sub(r'\s+', ' ', c))
                continue
            t = c.tag
            if t in ('script', 'style'):
                continue
            if t == 'br':
                parts.append('\n')
            elif t == 'img':
                src = unquote(c.attrs.get('src', ''))
                name = os.path.basename(src.split('?')[0]) or 'image'
                images.append((os.path.normpath(os.path.join(base_dir, src.split('?')[0])), name))
                parts.append('![%s](images/%s)' % (c.attrs.get('alt', '').replace(']', ''), name))
            elif t in ('strong', 'b'):
                inner = to_markdown(c, images, base_dir)
                parts.append('**%s**' % inner if inner else '')
            elif t in ('em', 'i'):
                inner = to_markdown(c, images, base_dir)
                parts.append('*%s*' % inner if inner else '')
            elif t in ('p', 'div', 'ul', 'ol', 'table', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'pre', 'blockquote'):
                parts.append('\n')
                emit(c)
                parts.append('\n')
            elif t == 'li':
                parts.append('\n- ')
                emit(c)
                parts.append('\n')
            elif t in ('td', 'th'):
                emit(c)
                parts.append(' | ')
            else:
                emit(c)

    emit(node)
    text = ''.join(parts)
    lines = [norm_space(x) for x in text.split('\n')]
    out, blank = [], False
    for ln in lines:
        if ln:
            out.append(ln)
            blank = False
        elif out and not blank:
            out.append('')
            blank = True
    return '\n'.join(out).strip()


def plain(node):
    return norm_space(re.sub(r'\s+', ' ', node.text()))


def key_text(s):
    """Dang so sanh: bo dau cau, khoang trang thua, khong phan biet hoa thuong."""
    s = unicodedata.normalize('NFKC', s).replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', s)
    s = re.sub(r'[*_`]', '', s)
    return re.sub(r'\s+', ' ', s).strip().lower().rstrip('.').strip()


# ------------------------------------------------------------------- trang review
def slugify(title):
    s = unicodedata.normalize('NFKD', title)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch)).replace('đ', 'd').replace('Đ', 'D')
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return s[:40].strip('-')


def quiz_title(dom):
    t = dom.find('title')
    raw = plain(t) if t else ''
    raw = raw.split('|')[0].strip()
    raw = re.sub(r'[:\-–]?\s*Attempt review\s*$', '', raw, flags=re.I).strip(' :')
    return raw


def match_correct(opts_text, right_raw):
    """Tim tap lua chon dung tu dong 'The correct answer is: ...' / 'The correct answers are: a, b'.
    Tra ve (danh sach chi so, None) hoac (None, thong bao loi)."""
    want = key_text(right_raw)
    n = len(opts_text)
    found = []
    for size in range(1, n + 1):
        for combo in itertools.combinations(range(n), size):
            joined = ', '.join(opts_text[i] for i in combo)
            if key_text(joined) == want:
                found.append(combo)
    if not found:
        # Moodle liet ke dap an dung (nhieu dap an) theo thu tu chu cai, khong theo thu tu lua chon: thu moi hoan vi
        seen = set()
        for size in range(2, n + 1):
            for combo in itertools.combinations(range(n), size):
                for perm in itertools.permutations(combo):
                    if key_text(', '.join(opts_text[i] for i in perm)) == want:
                        seen.add(combo)
        found = sorted(seen)
    if len(found) == 1:
        return list(found[0]), None
    if not found:
        return None, 'không khớp dòng "The correct answer is" với lựa chọn nào'
    return None, 'dòng "The correct answer is" khớp nhiều tổ hợp lựa chọn (lựa chọn trùng chữ)'


def parse_attempt(html, base_dir='.', overrides=None):
    """Tra ve dict(title, questions=[...], problems=[(q_no hoac 0, thong bao)], images=[(nguon, ten)]).
    `overrides` {q_no: [chi so lua chon dung]}: dap an dung do nguoi dung cung cap cho cau ma trang LMS khong hien dap an
    (cau sai thi LMS doi khi khong in dong "The correct answer is"). Chi dung khi trang khong co dong do."""
    overrides = overrides or {}
    dom = parse_dom(html)
    title = quiz_title(dom)
    problems, images, qs = [], [], []
    blocks = [n for n in dom.find_all('div') if re.match(r'^question-\d+-\d+$', n.attrs.get('id', '')) and 'que' in n.classes]
    if not blocks:
        return {'title': title, 'questions': [], 'images': [],
                'problems': [(0, 'không thấy câu hỏi nào (div.que) — đây có phải trang "Attempt review" của Moodle không?')]}
    for blk in blocks:
        qn_node = blk.find('span', 'qno')
        try:
            q_no = int(plain(qn_node)) if qn_node else None
        except ValueError:
            q_no = None
        if q_no is None:
            problems.append((0, 'một câu không có số thứ tự (span.qno)'))
            continue
        kind = [c for c in blk.classes if c not in ('que', 'deferredfeedback', 'immediatefeedback', 'correct', 'incorrect',
                                                    'partiallycorrect', 'notyetanswered')]
        qtype = kind[0] if kind else '?'
        state = plain(blk.find('div', 'state')) if blk.find('div', 'state') else ''
        if qtype not in ('multichoice',):
            problems.append((q_no, 'dạng câu "%s" chưa được hỗ trợ (chỉ multichoice: chọn một hoặc nhiều đáp án)' % qtype))
            continue
        qtext = blk.find('div', 'qtext')
        stem = to_markdown(qtext, images, base_dir) if qtext else ''
        ans = blk.find('div', 'answer')
        rows = [c for c in ans.children if isinstance(c, Node) and c.tag == 'div'] if ans else []
        opts, chosen, radio = [], [], True
        for i, r in enumerate(rows):
            body = r.find('div', 'flex-fill')
            inp = r.find('input')
            if body is None or inp is None:
                problems.append((q_no, 'lựa chọn %d không đúng cấu trúc' % (i + 1)))
                continue
            radio = radio and inp.attrs.get('type') == 'radio'
            opts.append(to_markdown(body, images, base_dir))
            if 'checked' in inp.attrs:
                chosen.append(i)
        if not 2 <= len(opts) <= len(LETTERS):
            problems.append((q_no, 'có %d lựa chọn (cần 2 đến %d)' % (len(opts), len(LETTERS))))
            continue
        ra = blk.find('div', 'rightanswer')
        right_raw = re.sub(r'^\s*The correct answers? (is|are):\s*', '', ra.text() if ra else '', flags=re.I).strip()
        if right_raw:
            correct_idx, err = match_correct([plain_md(o) for o in opts], right_raw)
        elif q_no in overrides and all(0 <= i < len(opts) for i in overrides[q_no]):
            correct_idx, err = sorted(overrides[q_no]), None
        else:
            correct_idx, err = None, 'trang không có dòng "The correct answer is" (cho đáp án đúng bằng --correct %d=<chữ cái>)' % q_no
        if err:
            problems.append((q_no, err))
            continue
        qs.append({'q_no': q_no, 'stem': stem, 'options': opts, 'chosen': chosen, 'correct': correct_idx,
                   'state': state, 'type': 'single' if radio else 'multi'})
    qs.sort(key=lambda q: q['q_no'])
    nums = [q['q_no'] for q in qs]
    if nums and nums != list(range(1, len(nums) + 1)) and not any(p[0] == 0 or p[1].startswith('dạng câu') for p in problems):
        problems.append((0, 'số câu không liền từ 1 (có %s)' % ', '.join(map(str, nums[:12]))))
    # Moodle cho "Correct" khi dung tron; doi chieu voi dap an da tinh tu dong "The correct answer is"
    # Lech nay khong chan nhap (cau hoi co the bi LMS cham khac dap an in ra), nhung phai bao: --force moi cho qua.
    mismatches = []
    for q in qs:
        mine = q['chosen'] == q['correct']
        said = q['state'].lower() == 'correct'
        if mine != said and not (q['state'] == '' or q['state'].lower().startswith('not')):
            mismatches.append((q['q_no'], 'LMS chấm "%s" nhưng đáp án đã chọn %s đáp án đúng in trên trang' % (q['state'], 'trùng' if mine else 'không trùng')))
    return {'title': title, 'questions': qs, 'images': images, 'problems': problems, 'mismatches': mismatches}


def plain_md(s):
    """Van ban thuan (de so khop dong 'The correct answer is') tu Markdown cua mot lua chon."""
    return re.sub(r'\s+', ' ', re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s.replace('**', '').replace('\n- ', ', ').replace('\n', ' '))).strip()


def letters(idx):
    return ';'.join(LETTERS[i] for i in sorted(idx))


# ------------------------------------------------------------------- question.md
def render_question_md(questions):
    out = []
    for q in questions:
        lines = ['## Question %d' % q['q_no'], '', q['stem'], '']
        for i, o in enumerate(q['options']):
            lines.append('- %s. %s' % (LETTERS[i], o.replace('\n', ' ')))
        out.append('\n'.join(lines) + '\n')
    return '\n'.join(out)


def parse_question_md(text):
    """Doc lai question.md (mau muc 4.15): {q_no: {'stem': ..., 'options': [...]}}."""
    res = {}
    parts = re.split(r'(?m)^## Question (\d+)\s*$', text)
    for i in range(1, len(parts), 2):
        body = parts[i + 1]
        opts = re.findall(r'(?m)^- ([A-F])\. (.*)$', body)
        first = re.search(r'(?m)^- [A-F]\. ', body)
        stem = body[:first.start()].strip() if first else body.strip()
        res[int(parts[i])] = {'stem': stem, 'options': [t for _, t in opts]}
    return res


def wrong_answer_skeleton(q_nos):
    out = []
    for n in q_nos:
        out.append('## Question %d\n\n### Câu hỏi thực chất là gì?\n(chưa viết)\n\n### Loại bẫy\n(chưa viết)\n\n'
                   '### Vì sao đáp án đúng đúng ở đúng thời điểm\n(chưa viết)\n' % n)
    return '\n'.join(out)
