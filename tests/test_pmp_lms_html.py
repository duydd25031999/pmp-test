"""Test cho pmp_lms_html.py va lenh `import-lms` (nhap trang Attempt review cua Moodle LMS).

HTML mau dung cau truc that cua Moodle (da xem tu file Mini-Cute 01) nhung rut gon; chay tren thu muc tam.
Chay: python -I -m unittest discover -s tests -v
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pmp_lms_html as lh  # noqa: E402
from test_pmp_inputs import CliTestCase  # noqa: E402


def question(no, stem, options, chosen, correct, multi=False, state=None):
    """options: danh sach van ban; chosen/correct: danh sach chi so (0-based)."""
    kind = 'checkbox' if multi else 'radio'
    rows = []
    for i, text in enumerate(options):
        cls = 'r%d' % (i % 2)
        if i in chosen:
            cls += ' correct' if i in correct else ' incorrect'
        rows.append('<div class="%s"><input type="%s" name="q1:%d_answer" disabled="disabled" value="%d"%s>'
                    '<div class="d-flex w-auto" data-region="answer-label"><span class="answernumber">%s. </span>'
                    '<div class="flex-fill ms-1"><p class="cell">%s</p></div></div> </div>'
                    % (cls, kind, no, i, ' checked="checked"' if i in chosen else '', 'abcdef'[i], text))
    ok = sorted(chosen) == sorted(correct)
    state = state if state is not None else ('Correct' if ok else 'Incorrect')
    right = ', '.join(options[i] for i in sorted(correct))
    return ('<div id="question-1-%d" class="que multichoice deferredfeedback %s"><div class="info">'
            '<h3 class="no">Question <span class="qno">%d</span></h3><div class="state">%s</div></div>'
            '<div class="content"><div class="formulation clearfix"><div class="qtext"><div class="clearfix">'
            '<p class="cell">%s</p></div></div><fieldset class="ablock"><legend class="prompt h6">'
            '<span class="visually-hidden">Question %d</span> Select %s:</legend><div class="answer">%s</div>'
            '</fieldset></div><div class="outcome clearfix"><div class="feedback"><div class="rightanswer">'
            'The correct answer%s: <p class="cell">%s</p></div></div></div></div></div>'
            % (no, 'correct' if ok else 'incorrect', no, state, stem, no, 'one or more' if multi else 'one',
               ''.join(rows), 's are' if len(correct) > 1 else ' is', right))


def page(title, blocks):
    return ('<!DOCTYPE html><html><head><title>%s: Attempt review | CMC Global LMS</title></head><body>'
            '<form>%s</form></body></html>' % (title, ''.join(blocks)))


def sample(chosen3=(1,), shuffle=False):
    opts3 = ['Rot A', 'Rot B', 'Rot C', 'Rot D']
    if shuffle:
        opts3 = list(reversed(opts3))
    correct3 = [opts3.index('Rot A')]
    chosen = [opts3.index(['Rot A', 'Rot B', 'Rot C', 'Rot D'][i]) for i in chosen3]
    return page('Mini Test 7', [
        question(1, 'Stem one <strong>bold</strong>?', ['Yes, sure', 'No', 'Maybe', 'Never'], [0], [0]),
        question(2, 'Pick two:', ['Alpha', 'Beta', 'Gamma, with comma', 'Delta'], [0, 2], [0, 2], multi=True),
        question(3, 'Third?', opts3, chosen, correct3),
    ])


class ParseTests(unittest.TestCase):
    def test_parses_questions_options_chosen_and_correct(self):
        r = lh.parse_attempt(sample())
        self.assertEqual(r['problems'], [])
        self.assertEqual(r['title'], 'Mini Test 7')
        self.assertEqual(lh.slugify(r['title']), 'mini-test-7')
        q1, q2, q3 = r['questions']
        self.assertEqual(q1['stem'], 'Stem one **bold**?')
        self.assertEqual(lh.letters(q1['chosen']), 'A')
        self.assertEqual(lh.letters(q2['correct']), 'A;C')       # dap an co dau phay trong van ban van tach dung
        self.assertEqual(q2['type'], 'multi')
        self.assertEqual((lh.letters(q3['chosen']), lh.letters(q3['correct'])), ('B', 'A'))

    def test_rendered_question_md_has_no_metadata_and_roundtrips(self):
        r = lh.parse_attempt(sample())
        md = lh.render_question_md(r['questions'])
        self.assertNotIn('Tags', md)
        self.assertNotIn('Correct', md)
        back = lh.parse_question_md(md)
        self.assertEqual(sorted(back), [1, 2, 3])
        self.assertEqual(back[2]['options'][2], 'Gamma, with comma')
        self.assertEqual(back[1]['stem'], 'Stem one **bold**?')

    def test_problems_are_reported(self):
        self.assertTrue(lh.parse_attempt('<html><body>nothing</body></html>')['problems'])
        bad = sample().replace('The correct answer is: <p class="cell">Rot A', 'The correct answer is: <p class="cell">Khong co')
        self.assertTrue(any(q == 3 for q, _ in lh.parse_attempt(bad)['problems']))

    def test_unsupported_question_type_is_refused(self):
        html = sample().replace('que multichoice', 'que match', 1)
        self.assertTrue(any('chưa được hỗ trợ' in m for _, m in lh.parse_attempt(html)['problems']))


class ImportLmsTests(CliTestCase):
    def write_html(self, html, name='a.html'):
        p = os.path.join(self.tmp, name)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(html)
        return p

    def test_new_set_is_created_completely(self):
        p = self.write_html(sample())
        code, out, err = self.run_cli('import-lms', p, '--date', '2026-12-14', '--set-minutes', '12', '--domain', 'people')
        self.assertEqual(code, 0, err)
        s = self.rows('sets')[-1]
        self.assertEqual((s['set_id'], s['title'], s['source'], s['n_questions'], s['minutes'], s['status']),
                         ('mini-test-7', 'Mini Test 7', 'lms', '3', '12', 'active'))
        qs = self.rows('questions')
        self.assertEqual([(q['question_ref'], q['select_n'], q['correct_answer']) for q in qs],
                         [('mini-test-7-Q1', '1', 'A'), ('mini-test-7-Q2', '2', 'A;C'), ('mini-test-7-Q3', '1', 'A')])
        self.assertEqual([q['domain'] for q in qs], ['people', 'people', 'people'])
        at = self.rows('attempts')
        self.assertEqual([(a['answer'], a['correct'], a['item_type'], a['round'], a['first_attempt']) for a in at],
                         [('A', '1', 'mcq', '1', '1'), ('A;C', '1', 'multi', '1', '1'), ('B', '0', 'mcq', '1', '1')])
        self.assertNotIn('domain', at[0])
        self.assertNotIn('task_code', at[0])
        self.assertEqual(at[0]['session_id'], 'mini-test-7-r1')
        sess = self.rows('review_sessions')[-1]
        self.assertEqual((sess['session_id'], sess['date'], sess['n_correct']), ('mini-test-7-r1', '2026-12-14', '2'))
        self.assertNotIn('minutes', sess)
        sched = self.rows('review_schedule')[-1]
        self.assertEqual((sched['set_id'], sched['round'], sched['status']), ('mini-test-7', '2', 'pending'))
        bank = os.path.join(self.tmp, 'question-bank', 'mini-test-7')
        wrong = open(os.path.join(bank, 'wrong-answer-v1.md'), encoding='utf-8').read()
        self.assertIn('## Question 3', wrong)
        self.assertNotIn('## Question 1', wrong)
        self.assertEqual(sorted(lh.parse_question_md(open(os.path.join(bank, 'question.md'), encoding='utf-8').read())), [1, 2, 3])

    def test_dry_run_writes_nothing(self):
        p = self.write_html(sample())
        code, out, err = self.run_cli('import-lms', p, '--date', '2026-12-14', '--dry-run')
        self.assertEqual(code, 0, err)
        self.assertFalse(os.path.exists(self.path('sets')))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'question-bank')))

    def test_classify_sets_task_tag_and_domain(self):
        p = self.write_html(sample())
        c = os.path.join(self.tmp, 'c.csv')
        with open(c, 'w', encoding='utf-8') as f:
            f.write('q_no,task_code,tags\n1,PE2,Conflict\n3,BE5,Risk\n')
        code, out, err = self.run_cli('import-lms', p, '--date', '2026-12-14', '--classify', c)
        self.assertEqual(code, 0, err)
        qs = self.rows('questions')
        self.assertEqual((qs[0]['task_code'], qs[0]['tags']), ('PE2', 'Conflict'))
        self.assertEqual((qs[0]['domain'], qs[2]['domain']), ('people', 'be'))          # domain lay tu task
        self.assertNotIn('approach', qs[0])
        self.assertEqual((qs[0]['domain'], qs[0]['task_code'], qs[1]['domain'], qs[2]['domain']), ('people', 'PE2', '', 'be'))
        self.assertIn('chưa có domain', out + err)
        code, out, err = self.run_cli('import-lms', p, '--set', 'other-1', '--date', '2026-12-14', '--classify', c.replace('c.csv', 'none.csv'))
        self.assertEqual(code, 1)

    def test_unknown_task_in_classify_is_refused(self):
        p = self.write_html(sample())
        c = os.path.join(self.tmp, 'c.csv')
        with open(c, 'w', encoding='utf-8') as f:
            f.write('q_no,task_code\n1,XX9\n')
        code, out, err = self.run_cli('import-lms', p, '--date', '2026-12-14', '--classify', c)
        self.assertEqual(code, 1)
        self.assertFalse(os.path.exists(self.path('sets')))

    def test_same_file_again_same_day_is_refused_and_next_day_is_round_two(self):
        p = self.write_html(sample())
        self.assertEqual(self.run_cli('import-lms', p, '--date', '2026-12-14', '--domain', 'people')[0], 0)
        code, out, err = self.run_cli('import-lms', p, '--date', '2026-12-14')
        self.assertEqual(code, 1)
        self.assertEqual(len(self.rows('attempts')), 3)
        p2 = self.write_html(sample(chosen3=(0,), shuffle=True), 'b.html')        # lan 2: dung ca 3 cau, lua chon bi xao
        os.environ['PMP_TODAY'] = '2026-12-17'
        code, out, err = self.run_cli('import-lms', p2, '--set', 'mini-test-7', '--date', '2026-12-17')
        self.assertEqual(code, 0, err)
        at = self.rows('attempts')
        r2 = [a for a in at if a['round'] == '2']
        self.assertEqual([(a['answer'], a['correct'], a['first_attempt']) for a in r2],
                         [('A', '1', '0'), ('A;C', '1', '0'), ('A', '1', '0')])
        self.assertEqual(len(self.rows('questions')), 3)
        sessions = self.rows('review_sessions')
        self.assertEqual([(s['round'], s['n_correct']) for s in sessions], [('1', '2'), ('2', '3')])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'question-bank', 'mini-test-7', 'wrong-answer-v2.md')))

    def test_retake_with_a_different_quiz_is_refused(self):
        p = self.write_html(sample())
        self.assertEqual(self.run_cli('import-lms', p, '--date', '2026-12-14')[0], 0)
        other = self.write_html(sample().replace('Third?', 'Another?'), 'c.html')
        os.environ['PMP_TODAY'] = '2026-12-17'
        code, out, err = self.run_cli('import-lms', other, '--set', 'mini-test-7', '--date', '2026-12-17')
        self.assertEqual(code, 1)
        self.assertEqual(len(self.rows('attempts')), 3)

class MoodleQuirkTests(unittest.TestCase):
    def test_multi_answer_line_in_alphabetical_order_not_option_order(self):
        blk = question(1, 'Pick two:', ['Zeta, one', 'Alpha', 'Beta'], [0, 1], [0, 1], multi=True)
        blk = blk.replace('Zeta, one, Alpha', 'Alpha, Zeta, one')
        r = lh.parse_attempt(page('T', [blk]))
        self.assertEqual(r['problems'], [])
        self.assertEqual(r['questions'][0]['correct'], [0, 1])

    def test_missing_correct_answer_line_needs_override(self):
        blk = question(1, 'Q?', ['a1', 'b1', 'c1', 'd1'], [2], [0])
        import re
        blk = re.sub(r'<div class="rightanswer">.*?</div>', '', blk)
        r = lh.parse_attempt(page('T', [blk]))
        self.assertTrue(any('--correct' in m for _, m in r['problems']))
        r = lh.parse_attempt(page('T', [blk]), overrides={1: [0]})
        self.assertEqual(r['problems'], [])
        self.assertEqual(r['questions'][0]['correct'], [0])

    def test_lms_grade_different_from_printed_answer_is_reported_not_blocking_parse(self):
        blk = question(1, 'Q?', ['a1', 'b1', 'c1', 'd1'], [1], [0], state='Correct')
        r = lh.parse_attempt(page('T', [blk]))
        self.assertEqual(r['problems'], [])
        self.assertEqual([q for q, _ in r['mismatches']], [1])


if __name__ == '__main__':
    unittest.main()
