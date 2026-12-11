"""Test cho pmp_sr.py: quy tac lap lich Spaced Repetition (DATABASE.md muc 4.10).

Chay: python -I -m unittest discover -s tests -v
"""
import os
import sys
import unittest
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import pmp_sr  # noqa: E402

GAPS = [7, 14]


class NextIntervalTests(unittest.TestCase):
    def test_three_rounds_only(self):
        self.assertEqual(pmp_sr.next_interval(GAPS, 1), 7)       # luot 2 cach luot 1 it nhat 7 ngay
        self.assertEqual(pmp_sr.next_interval(GAPS, 2), 14)      # luot 3 cach luot 2 it nhat 14 ngay
        self.assertIsNone(pmp_sr.next_interval(GAPS, 3))         # du 3 luot: het lich
        self.assertIsNone(pmp_sr.next_interval(GAPS, 4))         # luot them anh tu lam
        self.assertIsNone(pmp_sr.next_interval(GAPS, 0))


class PlaceDueTests(unittest.TestCase):
    CUTOFF = date(2027, 1, 14)

    def place(self, base, plan=None, load=None, est=100, cutoff=None, per_day=1, shift=2):
        return pmp_sr.place_due(base, est, cutoff or self.CUTOFF, per_day, shift, load or {}, plan or {})

    def test_keeps_base_when_everything_fits(self):
        d, notes = self.place(date(2026, 12, 5), plan={date(2026, 12, 5): 210})
        self.assertEqual((d, notes), (date(2026, 12, 5), []))

    def test_day_missing_from_plan_is_accepted(self):
        d, notes = self.place(date(2026, 12, 5))
        self.assertEqual(d, date(2026, 12, 5))

    def test_shifts_to_day_with_enough_minutes(self):
        plan = {date(2026, 12, 3): 90, date(2026, 12, 4): 0, date(2026, 12, 5): 210}
        d, notes = self.place(date(2026, 12, 3), plan=plan)
        self.assertEqual(d, date(2026, 12, 5))
        self.assertIn('dời 2 ngày', notes[0])

    def test_keeps_base_and_says_so_when_no_day_has_enough_time(self):
        plan = dict((date(2026, 12, k), 90) for k in range(7, 12))
        d, notes = self.place(date(2026, 12, 7), plan=plan)
        self.assertEqual(d, date(2026, 12, 7))
        self.assertIn('không có ngày đủ thời gian', notes[0])
        self.assertIn('100 phút', notes[0])

    def test_one_set_per_day(self):
        plan = {date(2026, 12, 5): 210, date(2026, 12, 6): 210}
        d, notes = self.place(date(2026, 12, 5), plan=plan, load={date(2026, 12, 5): 1})
        self.assertEqual(d, date(2026, 12, 6))
        self.assertIn('dời 1 ngày', notes[0])

    def test_per_day_limit_is_configurable(self):
        d, notes = self.place(date(2026, 12, 5), load={date(2026, 12, 5): 1}, per_day=2)
        self.assertEqual(d, date(2026, 12, 5))

    def test_clamped_to_cutoff(self):
        plan = {self.CUTOFF: 300}
        d, notes = self.place(date(2027, 1, 20), plan=plan)
        self.assertEqual(d, self.CUTOFF)
        self.assertIn('hạn cuối', notes[0])

    def test_never_goes_past_cutoff_when_shifting(self):
        plan = {self.CUTOFF: 60}
        d, notes = self.place(self.CUTOFF, plan=plan)
        self.assertEqual(d, self.CUTOFF)  # khong co ngay nao sau cutoff de don toi

    def test_returns_none_when_no_free_day_before_cutoff(self):
        cutoff = date(2026, 12, 6)
        load = {date(2026, 12, 5): 1, date(2026, 12, 6): 1}
        d, notes = self.place(date(2026, 12, 5), load=load, cutoff=cutoff)
        self.assertIsNone(d)
        self.assertIn('không còn ngày trống', notes[-1])


if __name__ == '__main__':
    unittest.main()
