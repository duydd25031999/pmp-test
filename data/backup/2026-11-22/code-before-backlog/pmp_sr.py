"""pmp_sr.py - quy tac lap lich Spaced Repetition (DATABASE.md muc 4.10).

Ham thuan tuy, khong doc/ghi file. Duoc pmp.py dung cho lenh `review` va `card`.
"""
from datetime import timedelta


def next_interval(gaps, current, pct, advance_pct, reset_pct):
    """Khoang cach (ngay) cho luot lam lai tiep theo.

    gaps    : danh sach khoang cach tang dan, vi du [3, 7, 14]
    current : khoang cach cua luot vua hoan thanh; None neu vua xong luot 1
    pct     : diem luot vua lam, 0-100
    Tra ve (khoang_cach | None, hanh_dong); None + 'mastered' khi da qua khoang cach cuoi.
    """
    if current is None:
        return gaps[0], 'start'
    if pct >= advance_pct:
        bigger = [g for g in gaps if g > current]
        if not bigger:
            return None, 'mastered'
        return bigger[0], 'advance'
    if pct < reset_pct:
        return gaps[0], 'reset'
    return current, 'repeat'


def place_due(base, est_min, cutoff, max_per_day, max_shift, load_by_day, plan_minutes):
    """Chon ngay han tu `base`, ton trong ba gioi han (DATABASE.md muc 4.10 buoc 3).

    - khong qua `cutoff`;
    - toi da `max_per_day` de moi ngay (load_by_day: ngay -> so de da co han);
    - ngay do phai du thoi gian: plan_minutes[ngay] >= est_min (ngay khong co trong ke hoach thi bo qua);
      duoc don toi da `max_shift` ngay de tim ngay du thoi gian.
    Tra ve (ngay | None, ghi_chu). None khi khong con cho nao <= cutoff.
    """
    notes = []
    if base > cutoff:
        base = cutoff
        notes.append('hạn tính ra vượt hạn cuối làm lại (%s), đặt đúng hạn cuối' % cutoff.isoformat())

    def has_room(d):
        return load_by_day.get(d, 0) < max_per_day

    def has_time(d):
        m = plan_minutes.get(d)
        return m is None or m >= est_min

    for k in range(max_shift + 1):
        d = base + timedelta(days=k)
        if d > cutoff:
            break
        if has_room(d) and has_time(d):
            if k:
                notes.append('dời %d ngày để đủ thời gian và không trùng đề khác' % k)
            return d, notes
    d = base
    while d <= cutoff:
        if has_room(d):
            notes.append('không có ngày đủ thời gian trong %d ngày tới (cần khoảng %d phút); '
                         'giữ ngày %s, anh tự quyết' % (max_shift, est_min, d.isoformat()))
            return d, notes
        d += timedelta(days=1)
    return None, notes + ['không còn ngày trống trước hạn cuối làm lại']


def card_next_box(box, result, n_boxes=5):
    """Hop Leitner moi: nho thi len 1 hop (toi da n_boxes), quen thi ve hop 1."""
    return min(box + 1, n_boxes) if result == 1 else 1


def card_next_due(last_review, box, gaps):
    return last_review + timedelta(days=gaps[box - 1])
