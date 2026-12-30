"""Check a running API and production Next.js server, including an issuer-qualified link."""
import json
import os
from urllib.parse import quote
from urllib.request import urlopen

api = os.getenv("SMOKE_API", "http://127.0.0.1:8000")
web = os.getenv("SMOKE_WEB", "http://127.0.0.1:3000")


def read(url):
    with urlopen(url, timeout=45) as r:
        return r.read().decode()


status = json.loads(read(api + "/v1/health"))
pair = json.loads(read(api + "/v1/assets/risk-ranking"))[0]["asset_pair"]
escaped = quote(pair, safe="")
rows = json.loads(read(f"{api}/v1/assets/{escaped}/scores"))
assert rows and rows[0]["trade_count"] > 0
assert "Asset Risk Rankings" in read(web + "/app")
detail = read(f"{web}/app/assets/{escaped}?wallet={rows[0]['wallet']}")
assert "Score explanation" in detail and rows[0]["wallet"] in detail
assert "No match in this sample" not in detail
print(f"Verified rankings, wallet detail and score API in {status['mode']} mode")
