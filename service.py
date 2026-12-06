from music_api import search
from functools import lru_cache
class Music:
    def __init__(self,provider=search):
        self.cached=lru_cache(maxsize=128)(provider)
    def find(self,text):
        term=" ".join(text.split()).casefold()
        if not 1 <= len(term) <= 150: raise ValueError("Enter 1–150 characters")
        return self.cached(term)
