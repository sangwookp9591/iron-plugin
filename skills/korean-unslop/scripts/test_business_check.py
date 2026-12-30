import unittest
from pathlib import Path
from business_check import compare

class Review(unittest.TestCase):
    def test_fictional_event(self):
        base = Path(__file__).resolve().parents[1] / 'examples'
        draft, edited = [(base / f'stargazing-{part}.md').read_text(encoding='utf8')
                         for part in ('draft', 'edited')]
        result = compare(draft, edited)
        self.assertFalse(result['section_order_changed'])
        for page in result['sections'].values():
            self.assertFalse(page['changes'])
            self.assertFalse(page['after']['multi_sentence_lines'])
        self.assertIn('안전 점검', edited)
        self.assertIn('우천 시', edited)
        self.assertTrue(result['tone_lines_before'])
        self.assertFalse(result['tone_lines_after'])

    def test_swapped(self):
        x='## 1페이지\n- 20건\n## 2페이지\n- 10건'
        y='## 1페이지\n- 10건\n## 2페이지\n- 20건'
        d=compare(x,y)
        self.assertFalse(d['numbers_removed'])
        self.assertEqual(d['sections']['1']['changes']['numbers_removed']['20건'],1)
    def test_status(self):
        self.assertIn('미확정',compare('확정 전','확정')['status_removed'])
        self.assertNotIn('확정',compare('미확정','보류')['status_removed'])
    def test_format(self):
        s='## 4쪽\n- 별자리를 선택합니다. 별을 관찰합니다.'
        self.assertIn('multiple_sentences_in_item',compare('',s)['sections']['4']['review'])
        self.assertFalse(compare(s,s,'prose')['sections']['4']['review'])
    def test_normalize(self):
        self.assertFalse(compare('3번 1,000건 확정 전','3회 1000건 미확정')['numbers_removed'])
    def test_units(self):
        self.assertIn('12명',compare('12명','12건')['numbers_removed'])
    def test_structure(self):
        self.assertTrue(compare('## 1페이지\n## 2페이지','## 2페이지')['section_order_changed'])
    def test_order(self):
        self.assertTrue(compare('## 1쪽\n## 2쪽','## 2쪽\n## 1쪽')['section_order_changed'])
    def test_flow(self):
        s='- ' + ' → '.join(['별자리 해설 관람 신청']*10)
        self.assertFalse(compare(s,s)['sections']['intro']['review'])
    def test_no_trigger(self):
        s='- 관측 신청\n- 날씨 확인\n- 망원경 배정'
        self.assertFalse(compare(s,s)['sections']['intro']['review'])

if __name__ == '__main__': unittest.main()
