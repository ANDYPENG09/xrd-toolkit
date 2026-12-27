import json
import unittest

from scripts.check_demos import ROOT, check


class DemoTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / 'demo-manifest.json').read_text())
        self.html = (ROOT / 'index.html').read_text()

    def test_local_navigation(self):
        check(self.manifest, self.html.replace('href="demos/scherrer/"', "href='demos/scherrer/?lang=en#top'"))

    def test_omitted_or_duplicate_entry(self):
        entries = self.manifest['demos']
        entries.pop()
        with self.assertRaisesRegex(ValueError, 'one manifest entry'):
            check(self.manifest, self.html)
        entries.append(entries[0])
        with self.assertRaisesRegex(ValueError, 'one manifest entry'):
            check(self.manifest, self.html)

    def test_stale_hash(self):
        self.manifest['demos'][0]['sha256'] = 'a' * 64
        with self.assertRaisesRegex(ValueError, 'Stale demo'):
            check(self.manifest, self.html)

    def test_mislabelled_source(self):
        self.manifest['demos'][0]['source_file'] = 'other.html'
        with self.assertRaisesRegex(ValueError, 'Wrong source'):
            check(self.manifest, self.html)

    def test_zero_commit(self):
        self.manifest['demos'][1]['source_commit'] = '0' * 40
        with self.assertRaisesRegex(ValueError, 'Invalid source commit'):
            check(self.manifest, self.html)

    def test_missing_or_broken_navigation(self):
        with self.assertRaisesRegex(ValueError, 'Unlinked demos'):
            check(self.manifest, self.html.replace('demos/scherrer/', 'demos/ordering/'))
        with self.assertRaisesRegex(ValueError, 'Broken local link'):
            check(self.manifest, self.html + "<a href='missing/'>Broken</a>")
