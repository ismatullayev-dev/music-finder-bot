import unittest
from main import format_results
class MusicTests(unittest.TestCase):
    def test_result(self):
        self.assertIn("Example — Artist",format_results({"results":[{"trackName":"Example","artistName":"Artist"}]}))
    def test_empty(self):
        self.assertEqual(format_results({}),"No tracks found.")
