import json
from urllib.parse import urlencode
from urllib.request import urlopen
from models import Track
def parse(payload):
    return [Track(i["trackName"],i["artistName"],i["trackViewUrl"]) for i in payload.get("results",[]) if all(i.get(k) for k in ("trackName","artistName","trackViewUrl")) and i["trackViewUrl"].startswith("https://")]
def search(term,limit=5):
    url="https://itunes.apple.com/search?"+urlencode({"term":term,"entity":"song","limit":limit})
    with urlopen(url, timeout=10) as response:
        return parse(json.load(response))
