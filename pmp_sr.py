"""pmp_sr.py - quy tac lap lich Spaced Repetition (DATABASE.md muc 4.10).

Ham thuan tuy, khong doc/ghi file. Duoc pmp.py dung cho lenh `review`.
"""
from datetime import timedelta


def next_interval(gaps, round_done):
    """So ngay toi thieu tu luot `round_done` den luot ke tiep.

    gaps       : [7, 14] = luot 2 cach luot 1 it nhat 7 ngay, luot 3 cach luot 2 it nhat 14 ngay
    round_done : so luot vua hoan thanh (1, 2, ...)
    Tra ve None khi da du len(gaps) + 1 luot: khong xep lich nua (luot them do anh tu quyet).
    Diem so khong doi khoang cach.
    """
    return gaps[round_done - 1] if 1 <= round_done <= len(gaps) else None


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
