import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from pagecue import check


class Tests(unittest.TestCase):

    def test_issues(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('<html><title>Home</title>\n<img id="a"><p id="a">', encoding="utf8")
            self.assertEqual(len(list(check(path))), 3)

    def test_decorative(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('<html lang="en"><title>Hi</title><img alt="">', encoding="utf8")
            self.assertEqual(len(list(check(path))), 0)

    def test_empty_title(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('<title> </title>', encoding="utf8")
            self.assertEqual(len(list(check(path))), 2)

    def test_whitespace_title(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('<html lang="en"><title>   </title><img alt="">', encoding="utf8")
            findings = list(check(path))
            self.assertEqual(len(findings), 1)
