"""Read-only Stellar Lense client for Python 3.12+."""
import json
from urllib.parse import quote
from urllib.request import urlopen


class StellarLense:
    def __init__(self, base="http://127.0.0.1:8000"):
        self.base = base.rstrip("/") + "/v1"

    def _get(self, path):
        with urlopen(self.base + path, timeout=15) as response:
            return json.load(response)

    def meta(self):
        return self._get("/meta")

    def rankings(self):
        return self._get("/assets/risk-ranking")

    def scores(self, pair):
        return self._get("/assets/" + quote(pair, safe="") + "/scores")

    def wallet(self, account):
        return self._get("/score/" + quote(account, safe=""))
