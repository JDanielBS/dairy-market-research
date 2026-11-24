"""Full Celema brand catalog (fq=B:<brandId>, includes out-of-stock) from VTEX retailers.

usage: python src/vtex_celema.py data/raw/2026-09-26   -> <out_dir>/<retailer>.json
Text search (ft=celema) misses SKUs whose name lacks "Celema"; brand filter does not.
"""
import json, sys
from pathlib import Path
import requests

OUT = Path(sys.argv[1])
H = {"User-Agent": "Mozilla/5.0"}
STORES = {"exito": "www.exito.com", "carulla": "www.carulla.com", "mercaldas": "www.mercaldas.com",
          "olimpica": "www.olimpica.com", "euro": "www.eurosupermercados.com.co"}
API = "https://{}/api/catalog_system/pub/products/search"

for key, host in STORES.items():
    hit = requests.get(API.format(host), params={"ft": "celema"}, headers=H, timeout=60).json()
    bid = next(p["brandId"] for p in hit if "celema" in p["brand"].lower())
    out, i = [], 0
    while True:
        r = requests.get(API.format(host), params={"fq": f"B:{bid}", "_from": i, "_to": i + 49}, headers=H, timeout=60)
        page = r.json()
        out += page
        if len(page) < 50:
            break
        i += 50
    json.dump(out, open(OUT / f"{key}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(key, "brandId", bid, "total servidor", r.headers.get("resources"), "->", len(out))
