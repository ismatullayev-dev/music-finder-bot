from dataclasses import dataclass
@dataclass(frozen=True)
class Track:
    title: str
    artist: str
    url: str
    def format(self):
        return f"{self.artist} — {self.title}\n{self.url}"
