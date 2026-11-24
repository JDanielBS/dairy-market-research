"""Google Trends (Colombia, 2026) via the public web endpoints the Trends UI uses.

usage: python src/trends.py data/trends_2026 [comparison names...]   (no names = all)
Writes one CSV per comparison: <name>_tiempo.csv (daily index, 0-100) and <name>_region.csv (by department).
"""
import json, sys, time
from pathlib import Path
import pandas as pd
import requests

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
TIME = "2026-01-01 2026-09-26"
# name: (geo, terms[, property]). Max 5 terms; values are relative inside each comparison only.
# property "froogle" = Google Shopping searches (purchase intent); "" = web search.
MARCAS = ["Celema", "Alpina", "Colanta", "Alquería", "Parmalat"]
CATEGORIAS = ["kefir", "yogurt griego", "leche deslactosada", "leche a2", "ghee"]
LECHE = ["leche celema", "leche colanta", "leche alpina", "leche alqueria"]
COMPARACIONES = {
    "marcas": ("CO", MARCAS),
    "marcas_caldas": ("CO-CAL", MARCAS),
    "categorias": ("CO", CATEGORIAS),
    "categorias_caldas": ("CO-CAL", CATEGORIAS),
    "kefir_marcas": ("CO", ["kefir alpina", "kefir celema", "kefir san martin", "kefir deja mu", "kefir pasco"]),
    "funcionales": ("CO", ["kefir", "bebida de proteina", "leche de almendras", "leche a2", "probioticos"]),
    "leche_marca": ("CO", LECHE),
    "leche_marca_caldas": ("CO-CAL", LECHE),
    "leche_marca_risaralda": ("CO-RIS", LECHE),
    "leche_marca_shopping": ("CO", LECHE, "froogle"),
    "celema_vs_colanta": ("CO", ["Celema", "Colanta"]),
    "leche_celema_vs_colanta": ("CO", ["leche celema", "leche colanta"]),
    "leche_entera": ("CO", ["leche entera celema", "leche entera colanta", "leche uht colanta", "leche larga vida colanta"]),
}
RELACIONADAS = {"categorias", "leche_marca", "leche_marca_caldas"}
ELEGIDAS = set(sys.argv[2:]) or set(COMPARACIONES)

s = requests.Session()
s.headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/128 Safari/537.36"
s.get("https://trends.google.com/trends/explore?geo=CO", timeout=30)  # sets NID cookie


def api(path, params):
    for intento in range(5):
        r = s.get(f"https://trends.google.com/trends/api/{path}", params=params, timeout=30)
        if r.status_code == 429:
            time.sleep(20 * (intento + 1))
            continue
        r.raise_for_status()
        return json.loads(r.text[r.text.index("{"):])  # strips )]}' anti-XSSI prefix
    raise RuntimeError(f"429 persistente en {path}")


for nombre, (geo_code, terms, *prop) in COMPARACIONES.items():
    if nombre not in ELEGIDAS:
        continue
    req = {"comparisonItem": [{"keyword": t, "geo": geo_code, "time": TIME} for t in terms], "category": 0,
           "property": prop[0] if prop else ""}
    widgets = api("explore", {"hl": "es-419", "tz": "300", "req": json.dumps(req)})["widgets"]
    w = {x["id"]: x for x in widgets}

    ts = w["TIMESERIES"]
    data = api("widgetdata/multiline", {"hl": "es-419", "tz": "300", "req": json.dumps(ts["request"]), "token": ts["token"]})
    rows = [{"fecha": pd.to_datetime(int(p["time"]), unit="s").date(), **dict(zip(terms, p["value"]))} for p in data["default"]["timelineData"]]
    pd.DataFrame(rows).to_csv(OUT / f"{nombre}_tiempo.csv", index=False, encoding="utf-8-sig")

    geo = w["GEO_MAP"]
    data = api("widgetdata/comparedgeo", {"hl": "es-419", "tz": "300", "req": json.dumps(geo["request"]), "token": geo["token"]})
    rows = [{"region": g["geoName"], **dict(zip(terms, g["value"]))} for g in data["default"]["geoMapData"]]
    pd.DataFrame(rows).to_csv(OUT / f"{nombre}_region.csv", index=False, encoding="utf-8-sig")
    if nombre in RELACIONADAS:  # related queries tell intent (commercial vs homemade, product vs brand)
        rel = []
        for x in widgets:
            if x["id"].startswith("RELATED_QUERIES"):
                term = x["request"]["restriction"]["complexKeywordsRestriction"]["keyword"][0]["value"]
                data = api("widgetdata/relatedsearches", {"hl": "es-419", "tz": "300", "req": json.dumps(x["request"]), "token": x["token"]})
                for tipo, lst in zip(("top", "en_aumento"), data["default"]["rankedList"]):
                    rel += [{"termino": term, "tipo": tipo, "consulta": k["query"], "valor": k["formattedValue"]} for k in lst["rankedKeyword"]]
                time.sleep(2)
        pd.DataFrame(rel).to_csv(OUT / f"{nombre}_relacionadas.csv", index=False, encoding="utf-8-sig")
    print(nombre, "ok")
    time.sleep(5)
