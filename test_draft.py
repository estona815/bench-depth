"""Exercise the real browser UI on synthetic best-of-five fixtures."""
import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright


class DraftTests(unittest.TestCase):
    def test_replay(self):
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel='chrome')
            p = browser.new_page()
            p.goto(Path(__file__).with_name('index.html').resolve().as_uri())
            self.assertIn('G1 · Cedar', p.inner_text('#reason'))
            first = p.locator('#grid input').first
            for answer, expected in [('quARTz', 'G1'), ('Harbor', 'G2'), ('Slate', 'Current ban'),
                                     (' Ash-0 ', 'Repeated'), ('', 'Empty slot')]:
                first.fill(answer)
                self.assertIn(expected, p.inner_text('#out'))
                self.assertTrue(p.is_disabled('#commit'))
            p.fill('#pool', 'X, Y')
            p.click('#load')
            self.assertIn('five lines', p.inner_text('#warning'))
            p.locator('#reserves button').first.click()
            self.assertFalse(p.is_disabled('#commit'))
            p.click('#clear')
            for _ in range(5): p.click('#commit')
            self.assertIn('closed', p.inner_text('#choices'))
            self.assertTrue(p.is_disabled('#commit'))
            p.click('#undo')
            self.assertIn('Game 5', p.inner_text('#choices'))
            browser.close()


if __name__ == '__main__': unittest.main()
