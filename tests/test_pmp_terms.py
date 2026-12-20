"""Test cho pmp_terms.py va lenh `pmp.py terms` (on thuat ngu PMP; DATABASE.md muc 4.20-4.21, thiet ke term-practice-design.md).

"Hom nay" trong test CLI la 2026-12-15 (TODAY cua test_pmp_inputs). Lich co dinh [7, 14], toi da 10 term/phien.
Chay: python -I -m unittest discover -s tests -v
"""
import io
import json
import os
import sys
import unittest
from datetime import date
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp  # noqa: E402
import pmp_terms  # noqa: E402
from test_pmp_inputs import CliTestCase  # noqa: E402

GAPS = [7, 14]
D = date


def review(stage, last='', nxt='', results=''):
    return {'term_id': 'x', 'stage': str(stage), 'last_reviewed_at': last, 'next_review_at': nxt, 'results': results}


class IdAndAddTests(unittest.TestCase):
    def test_slugify_drops_vietnamese_marks_and_punctuation(self):
        self.assertEqual(pmp_terms.slugify('Servant Leadership'), 'servant-leadership')
        self.assertEqual(pmp_terms.slugify('Earned Value (EV)'), 'earned-value-ev')
        self.assertEqual(pmp_terms.slugify('Định nghĩa Done'), 'dinh-nghia-done')
        self.assertEqual(pmp_terms.slugify('!!!'), 'term')
        self.assertLessEqual(len(pmp_terms.slugify('a' * 80)), pmp_terms.ID_MAX)

    def test_make_id_appends_a_number_on_collision(self):
        self.assertEqual(pmp_terms.make_id('Risk', {'risk'}), 'risk-2')
        self.assertEqual(pmp_terms.make_id('Risk', {'risk', 'risk-2'}), 'risk-3')

    def test_plan_add_skips_duplicates_case_insensitively(self):
        existing = [{'term_id': 'servant-leadership', 'term': 'Servant Leadership', 'vietnamese': '', 'context': ''}]
        items = [{'term': '  servant   leadership '}, {'term': 'Burndown chart', 'vi': 'Biểu đồ burndown'},
                 {'term': 'BURNDOWN CHART'}]
        terms, reviews, skipped, errors = pmp_terms.plan_add(existing, items, D(2026, 12, 19))
        self.assertEqual(errors, [])
        self.assertEqual([t['term_id'] for t in terms], ['burndown-chart'])
        self.assertEqual(terms[0]['vietnamese'], 'Biểu đồ burndown')
        self.assertEqual([s[1] for s in skipped], ['servant-leadership', 'burndown-chart'])
        self.assertEqual(reviews, [{'term_id': 'burndown-chart', 'stage': '1', 'last_reviewed_at': '',
                                    'next_review_at': '2026-12-19', 'results': ''}])

    def test_plan_add_reports_bad_items(self):
        _, _, _, errors = pmp_terms.plan_add([], [{'term': ''}, 'abc', {'term': 'A', 'note': 'x'}], D(2026, 12, 19))
        self.assertEqual(len(errors), 3)
        self.assertIn('mục 1', errors[0])
        self.assertIn('note', errors[2])

    def test_context_keeps_line_breaks(self):
        terms, _, _, _ = pmp_terms.plan_add([], [{'term': 'A', 'context': 'dòng 1\r\ndòng 2\n'}], D(2026, 12, 19))
        self.assertEqual(terms[0]['context'], 'dòng 1\ndòng 2')


class StatusTests(unittest.TestCase):
    def test_no_row_is_a_new_due_term(self):
        st = pmp_terms.term_status(None, D(2026, 12, 19), GAPS)
        self.assertEqual((st['stage'], st['new'], st['due'], st['finished']), (1, True, True, False))

    def test_due_and_overdue(self):
        st = pmp_terms.term_status(review(2, '2026-12-01', '2026-12-08', '1'), D(2026, 12, 11), GAPS)
        self.assertEqual((st['due'], st['overdue_days'], st['results']), (True, 3, [1]))
        st = pmp_terms.term_status(review(2, '2026-12-01', '2026-12-08', '1'), D(2026, 12, 7), GAPS)
        self.assertEqual((st['due'], st['overdue_days']), (False, 0))

    def test_reviewed_without_next_date_is_finished(self):
        st = pmp_terms.term_status(review(3, '2026-12-20', '', '1;1;0'), D(2027, 1, 1), GAPS)
        self.assertEqual((st['finished'], st['due']), (True, False))

    def test_bad_rows_raise(self):
        for row in (review(4), review(0), review(1, 'hôm qua'), review(2, '2026-12-01', '2026-12-08', '2')):
            with self.assertRaises(ValueError):
                pmp_terms.term_status(row, D(2026, 12, 19), GAPS)


class ApplyReviewTests(unittest.TestCase):
    def test_three_milestones_from_the_real_dates_then_finished(self):
        row, info = pmp_terms.apply_review(None, 'x', True, D(2026, 12, 1), GAPS)
        self.assertEqual((row['stage'], row['next_review_at'], row['results']), ('2', '2026-12-08', '1'))
        row, info = pmp_terms.apply_review(row, 'x', True, D(2026, 12, 10), GAPS)        # mốc 2 làm trễ 2 ngày
        self.assertEqual((row['stage'], row['next_review_at']), ('3', '2026-12-24'))        # +14 từ ngày làm thật
        row, info = pmp_terms.apply_review(row, 'x', False, D(2026, 12, 24), GAPS)
        self.assertEqual((row['stage'], row['next_review_at'], row['results']), ('3', '', '1;1;0'))
        self.assertTrue(info['finished'])
        self.assertFalse(info['extra'])

    def test_result_does_not_change_the_schedule(self):
        a, _ = pmp_terms.apply_review(review(1, '', '2026-12-01'), 'x', True, D(2026, 12, 1), GAPS)
        b, _ = pmp_terms.apply_review(review(1, '', '2026-12-01'), 'x', False, D(2026, 12, 1), GAPS)
        self.assertEqual((a['stage'], a['next_review_at']), (b['stage'], b['next_review_at']))
        self.assertEqual((a['results'], b['results']), ('1', '0'))

    def test_next_date_is_clamped_to_cutoff_and_finishes_at_cutoff(self):
        cut = D(2027, 1, 14)
        row, _ = pmp_terms.apply_review(review(2, '2026-12-28', '2027-01-04', '1'), 'x', True, D(2027, 1, 4), GAPS, cut)
        self.assertEqual(row['next_review_at'], '2027-01-14')
        row, info = pmp_terms.apply_review(review(1, '', '2027-01-14'), 'x', True, cut, GAPS, cut)
        self.assertEqual((row['stage'], row['next_review_at'], info['finished']), ('2', '', True))

    def test_early_review_and_extra_review(self):
        _, info = pmp_terms.apply_review(review(2, '2026-12-01', '2026-12-08', '1'), 'x', True, D(2026, 12, 5), GAPS)
        self.assertEqual(info['early_days'], 3)
        row, info = pmp_terms.apply_review(review(3, '2026-12-20', '', '1;1;0'), 'x', True, D(2027, 1, 2), GAPS)
        self.assertEqual((row['stage'], row['next_review_at'], row['results'], info['extra']), ('3', '', '1;1;0;1', True))

    def test_review_before_last_date_is_refused(self):
        with self.assertRaises(ValueError):
            pmp_terms.apply_review(review(2, '2026-12-10', '2026-12-17', '1'), 'x', True, D(2026, 12, 9), GAPS)


class DueAndCheckTests(unittest.TestCase):
    TERMS = [{'term_id': i, 'term': i.upper(), 'vietnamese': 'v', 'context': ''} for i in ('a', 'b', 'c', 'd', 'e')]

    def test_due_terms_order_and_filters(self):
        reviews = [review(2, '2026-12-01', '2026-12-08', '1'), review(3, '2026-12-01', '2026-12-30', '1;1'),
                   review(3, '2026-12-01', '', '1;1;1'), review(1, '', '2026-12-18')]
        for r, tid in zip(reviews, 'abcd'):
            r['term_id'] = tid                                  # e: chưa có dòng theo dõi -> term mới, đến hạn
        items, bad = pmp_terms.due_terms(self.TERMS, reviews, D(2026, 12, 19), GAPS)
        self.assertEqual(bad, [])
        self.assertEqual([(t['term_id'], st['overdue_days']) for t, st in items], [('a', 11), ('d', 1), ('e', 0)])

    def test_due_terms_reports_bad_rows(self):
        items, bad = pmp_terms.due_terms(self.TERMS[:1], [dict(review(9), term_id='a')], D(2026, 12, 19), GAPS)
        self.assertEqual((items, [b[0] for b in bad]), ([], ['a']))

    def test_check_finds_orphans_duplicates_and_mismatches(self):
        reviews = [dict(review(1, '', '2026-12-19'), term_id='a'), dict(review(1, '', '2026-12-19'), term_id='a'),
                   dict(review(2, '', '2026-12-19'), term_id='b'), dict(review(1, '', '2026-12-19'), term_id='zz')]
        errors, warnings = pmp_terms.check(self.TERMS[:3], reviews, D(2026, 12, 19), GAPS)
        text = '\n'.join(errors)
        self.assertIn('trùng dòng', text)
        self.assertIn('zz', text)
        self.assertTrue(any('stage 2' in w for w in warnings))
        self.assertTrue(any('c' in w and 'chưa có dòng' in w for w in warnings))


class TermsCliTests(CliTestCase):
    def setUp(self):
        super(TermsCliTests, self).setUp()
        path = os.path.join(self.tmp, 'config.json')
        with open(path, encoding='utf-8') as f:
            cfg = json.load(f)
        cfg.update({'term_review_gaps_days': [7, 14], 'term_session_max': 10})
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(cfg, f, ensure_ascii=False, indent=1)

    def add(self, *items):
        with mock.patch('sys.stdin', io.StringIO(json.dumps(list(items), ensure_ascii=False))):
            return self.run_cli('terms', 'add', '--file', '-')

    def due_json(self, *extra):
        code, out, err = self.run_cli('terms', 'due', '--json', *extra)
        self.assertEqual(code, 0, err)
        return json.loads(out)

    def test_add_one_term_then_it_is_due_today(self):
        code, out, err = self.run_cli('terms', 'add', '--term', 'Servant leadership', '--vi', 'Lãnh đạo phục vụ',
                                      '--context', 'Gỡ rào cản cho team')
        self.assertEqual(code, 0, err)
        self.assertIn('servant-leadership', out)
        self.assertEqual(self.rows('term_reviews'), [{'term_id': 'servant-leadership', 'stage': '1',
                                                      'last_reviewed_at': '', 'next_review_at': '2026-12-15',
                                                      'results': ''}])
        data = self.due_json()
        self.assertEqual((data['due_total'], data['terms'][0]['context'], data['terms'][0]['stage']),
                         (1, 'Gỡ rào cản cho team', 1))

    def test_bulk_add_from_stdin_skips_duplicates(self):
        self.assertEqual(self.add({'term': 'Burndown chart', 'vietnamese': 'Biểu đồ burndown'})[0], 0)
        code, out, _ = self.add({'term': 'burndown CHART'}, {'term': 'Velocity', 'context': 'dòng 1\ndòng 2'})
        self.assertEqual(code, 0)
        self.assertIn('Bỏ qua 1 term', out)
        self.assertEqual([r['term_id'] for r in self.rows('terms')], ['burndown-chart', 'velocity'])
        self.assertEqual(self.rows('terms')[1]['context'], 'dòng 1\ndòng 2')
        self.assertEqual(len(self.rows('term_reviews')), 2)

    def test_bulk_add_is_all_or_nothing(self):
        code, _, err = self.add({'term': 'Velocity'}, {'term': ''})
        self.assertEqual(code, 1)
        self.assertIn('mục 2', err)
        self.assertFalse(os.path.exists(self.path('terms')))

    def test_bulk_add_from_csv_file(self):
        src = os.path.join(self.tmp, 'new.csv')
        with open(src, 'w', encoding='utf-8-sig', newline='') as f:
            f.write('term,vietnamese,context\nKanban,Bảng Kanban,"WIP limit, pull"\n')
        code, _, err = self.run_cli('terms', 'add', '--file', src)
        self.assertEqual(code, 0, err)
        self.assertEqual(self.rows('terms')[0]['context'], 'WIP limit, pull')

    def test_due_respects_session_limit(self):
        self.add(*[{'term': 'T%02d' % i} for i in range(12)])
        data = self.due_json()
        self.assertEqual((data['limit'], len(data['terms']), data['hidden']), (10, 10, 2))
        self.assertEqual(len(self.due_json('--limit', '3')['terms']), 3)

    def test_commit_moves_to_next_milestone_and_guards_repeats(self):
        self.add({'term': 'Velocity'})
        code, out, err = self.run_cli('terms', 'commit', 'velocity', '--passed', '0')
        self.assertEqual(code, 0, err)
        self.assertIn('ôn tiếp 22/12/2026', out)
        self.assertEqual(self.rows('term_reviews')[0], {'term_id': 'velocity', 'stage': '2',
                                                        'last_reviewed_at': '2026-12-15',
                                                        'next_review_at': '2026-12-22', 'results': '0'})
        self.assertEqual(self.due_json()['due_total'], 0)
        code, _, err = self.run_cli('terms', 'commit', 'velocity', '--passed', '1')
        self.assertEqual(code, 1)
        self.assertIn('đã ghi kết quả', err)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, 'data', 'backup', '2026-12-15', 'term_reviews.csv')))

    def test_commit_needs_a_confirmed_result(self):
        self.add({'term': 'Velocity'})
        code, _, err = self.run_cli('terms', 'commit', 'velocity')
        self.assertEqual(code, 1)
        self.assertIn('--passed', err)

    def test_commit_finished_term_needs_force(self):
        self.add({'term': 'Velocity'})
        for d, p in (('2026-11-01', '1'), ('2026-11-08', '1'), ('2026-11-22', '1')):
            self.assertEqual(self.run_cli('terms', 'commit', 'velocity', '--passed', p, '--date', d)[0], 0)
        self.assertEqual(self.rows('term_reviews')[0]['next_review_at'], '')
        code, _, err = self.run_cli('terms', 'commit', 'velocity', '--passed', '0')
        self.assertEqual(code, 1)
        self.assertIn('hết lịch', err)
        code, out, _ = self.run_cli('terms', 'commit', 'velocity', '--passed', '0', '--force')
        self.assertEqual(code, 0)
        self.assertEqual(self.rows('term_reviews')[0]['results'], '1;1;1;0')

    def test_commit_dry_run_writes_nothing(self):
        self.add({'term': 'Velocity'})
        before = self.raw('term_reviews')
        code, out, _ = self.run_cli('terms', 'commit', 'velocity', '--passed', '1', '--dry-run')
        self.assertEqual(code, 0)
        self.assertIn('[dry-run]', out)
        self.assertEqual(self.raw('term_reviews'), before)

    def test_commit_creates_missing_tracking_row(self):
        self.add({'term': 'Velocity'}, {'term': 'Kanban'})
        with open(self.path('term_reviews'), 'w', encoding='utf-8-sig', newline='') as f:
            f.write('term_id,stage,last_reviewed_at,next_review_at,results\n')
        self.assertEqual(self.due_json()['due_total'], 2)
        self.assertEqual(self.run_cli('terms', 'commit', 'kanban', '--passed', '1')[0], 0)
        self.assertEqual([r['term_id'] for r in self.rows('term_reviews')], ['kanban'])

    def test_edit_changes_note_and_keeps_id(self):
        self.add({'term': 'Velocity', 'context': 'cũ'}, {'term': 'Kanban'})
        code, _, err = self.run_cli('terms', 'edit', 'velocity', '--context', 'mới', '--vi', 'Tốc độ')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.rows('terms')[0], {'term_id': 'velocity', 'term': 'Velocity', 'vietnamese': 'Tốc độ',
                                                 'context': 'mới'})
        code, _, err = self.run_cli('terms', 'edit', 'velocity', '--term', 'KANBAN')
        self.assertEqual(code, 1)
        self.assertIn('kanban', err)

    def test_check_reports_orphan_rows(self):
        self.add({'term': 'Velocity'})
        with open(self.path('term_reviews'), 'a', encoding='utf-8', newline='') as f:
            f.write('ghost,1,,2026-12-15,\n')
        code, out, _ = self.run_cli('terms', 'check')
        self.assertEqual(code, 1)
        self.assertIn('ghost', out)


if __name__ == '__main__':
    unittest.main()
