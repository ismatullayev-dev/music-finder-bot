import unittest
from music_api import parse
from service import Music
class Tests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(len(parse({"results":[{"trackName":"A","artistName":"B","trackViewUrl":"https://music.apple.com/a"},{}]})),1)
    def test_cache(self):
        calls=[]
        def provider(q): calls.append(q); return []
        s=Music(provider);s.find(" Song ");s.find("song")
        self.assertEqual(calls,["song"])
        with self.assertRaises(ValueError): s.find(" ")
