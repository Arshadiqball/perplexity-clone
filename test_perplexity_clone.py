import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import perplexity_clone as m
class T(unittest.TestCase):
    def test_cites(self):
        search = m.Search()
        search.add("Docs", "Install with pip.")
        search.add("Blog", "Cats sleep often.")
        self.assertEqual(search.answer("How do I install it?")["source"], "Docs")
    def test_miss(self):
        search = m.Search(); search.add("Blog", "Cats sleep often.")
        with self.assertRaises(LookupError):
            search.answer("kubernetes pricing")
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.Search().answer("install docs")
