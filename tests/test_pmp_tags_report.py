"""Test cho khoi `tag_review` cua report va muc "On kien thuc (tag)" cua dashboard.

Chay: python -I -m unittest discover -s tests -v
"""
import os
import re
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp_dashboard as dash  # noqa: E402
import pmp_report  # noqa: E402
import test_pmp_report as tr  # noqa: E402
from test_pmp_dashboard import table_problems  # noqa: E402

SECTION = '## Ôn kiến thức (tag)'


def tag_row(tag_id, keyword, learned='1', learned_date='2026-12-01', qtags=''):
    return {'tag_id': tag_id, 'keyword': keyword, 'file': 'knowledge/pmp_%s.md' % tag_id, 'audio': '',
            'learned': learned, 'learned_date': learned_date, 'qtags': qtags}


def rev(tag_id, d, grade):
    return {'tag_id': tag_id, 'date': d, 'grade': str(grade)}


def report(tags, reviews=()):
    """Hom nay 2026-12-15; ba cau luot dau gan tag `A`: hai sai, mot dung."""
    att = [{'date': '2026-12-02', 'session_id': 's', 'round': '1', 'question_ref': 'q%d' % i, 'first_attempt': '1',
            'item_type': 'mcq', 'answer': 'A', 'correct': c} for i, c in enumerate(['0', '0', '1'])]
    qs = [{'question_ref': 'q%d' % i, 'set_id': 's', 'q_no': str(i), 'select_n': '1', 'correct_answer': 'A',
           'tags': 'A', 'domain': 'be', 'task_code': 'BE1'} for i in range(3)]
    return tr.report(attempts=att, questions=qs, tags=list(tags), tag_reviews=list(reviews))


def section(page):
    return page.split(SECTION)[1].split('\n## ')[0]


class TagReportTests(unittest.TestCase):
    def test_without_tags_the_block_says_insufficient_data(self):
        rep = tr.report()
        self.assertEqual(rep['tag_review']['status'], 'insufficient_data')
        self.assertIn('[7 Ôn kiến thức theo tag] chưa có dữ liệu', pmp_report.render_summary(rep))

    def test_block_counts_queue_boxes_and_priorities(self):
        tags = [tag_row('a', 'Tag A', qtags='A'), tag_row('b', 'Tag B', learned_date='2026-11-20'),
                tag_row('c', 'Tag C', learned='0', learned_date='', qtags='A'),
                tag_row('d', 'Tag D', learned='0', learned_date='')]
        reviews = [rev('b', '2026-11-28', 2)]     # b: đã học 2 lần, hạn 12/12
        b = report(tags, reviews)['tag_review']
        self.assertEqual((b['total'], b['learned'], b['unlearned']), (4, 2, 2))
        self.assertEqual(b['by_times'], {1: 1, 2: 1, 3: 0})
        self.assertEqual([x['tag_id'] for x in b['queue']], ['a', 'b'])       # a quá hạn 7 ngày, b quá hạn 3 ngày
        self.assertEqual((b['due'], b['overdue'], b['queue_hidden']), (2, 2, 0))
        self.assertEqual([x['tag_id'] for x in b['to_learn']], ['c', 'd'])    # c có câu sai, d không có câu nào
        self.assertEqual((b['queue'][0]['questions_n'], b['queue'][0]['questions_wrong']), (3, 2))
        self.assertEqual(b['reviews_7d'], 0)

    def test_queue_is_capped_by_daily_max_and_hidden_count_is_reported(self):
        tags = [tag_row('t%d' % i, 'Tag %d' % i) for i in range(4)]
        with mock.patch.object(tr, 'CFG', dict(tr.CFG, tag_daily_max=3)):
            b = report(tags)['tag_review']
        self.assertEqual((len(b['queue']), b['queue_hidden'], b['due']), (3, 1, 4))

    def test_forgetful_tags_and_reviews_in_the_last_seven_days(self):
        reviews = [rev('a', '2026-12-03', 0), rev('a', '2026-12-10', 0), rev('a', '2026-12-14', 1)]
        b = report([tag_row('a', 'Tag A')], reviews)['tag_review']
        self.assertEqual([x['tag_id'] for x in b['forgetful']], ['a'])
        self.assertEqual(b['reviews_7d'], 2)

    def test_summary_mentions_the_block(self):
        text = pmp_report.render_summary(report([tag_row('a', 'Tag A')]))
        self.assertIn('[7 Ôn kiến thức theo tag] 1/1 tag đã học; 1 đến hạn ôn (1 quá hạn)', text)
        self.assertIn('Ôn hôm nay: a', text)


class TagDashboardTests(unittest.TestCase):
    def test_section_has_tables_status_icons_and_valid_markdown(self):
        tags = [tag_row('a', 'Tag A', qtags='A'), tag_row('c', 'Tag C', learned='0', learned_date='', qtags='A')]
        tags.append(tag_row('f', 'Tag F'))                  # quên 2 lần, đủ 3 lần nên không còn trong hàng đợi
        page = dash.render(report(tags, [rev('f', '2026-12-03', 0), rev('f', '2026-12-10', 0)]))
        self.assertEqual(table_problems(page), [])
        block = section(page)
        for text in ('| Đã học |', '### Ôn hôm nay', '### Chưa học: nên học trước', '### Hay quên',
                     '| 1 | Tag A | 🟡 quá hạn 7 ngày | 2 | 2/3 |'):
            self.assertIn(text, block)
        self.assertNotIn('Phân bố theo hộp', block)                                     # bảng này đã bỏ khỏi dashboard
        self.assertIn('⚠️ **', block)          # có tag quá hạn thì ô "Đến hạn" được đánh dấu

    def test_empty_states(self):
        self.assertIn(SECTION + '\n\n_Chưa có dữ liệu', dash.render(tr.report()))
        page = dash.render(report([tag_row('a', 'Tag A', learned_date='2026-12-13')], [rev('a', '2026-12-14', 2)]))
        self.assertIn('Không có tag nào đến hạn ôn hôm nay', page)
        self.assertNotIn('### Chưa học', page)

    def test_keywords_from_csv_are_escaped(self):
        page = dash.render(report([tag_row('a', '<script>x</script> | **b** [l](u)')]))
        self.assertEqual(table_problems(page), [])
        self.assertIn('\\<script>', page)
        self.assertIsNone(re.search(r'(?<!\\)<script', page))
        self.assertNotIn('[l](u)', page)
        self.assertNotIn('**b**', page)


if __name__ == '__main__':
    unittest.main()
