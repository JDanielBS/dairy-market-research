"""Builds data/processed/celema_portafolio.csv from VTEX retailer snapshots (Éxito, Carulla, Mercaldas, Olímpica, Euro).

Snapshots come from vtex_celema.py (full brand catalog, fq=B:<brandId>) taken 2026-09-26.
usage: python src/build_portafolio.py data/raw/2026-09-26
Nutrition comes only from official Celema pages or Open Food Facts; everything else stays empty.
"""
import csv, json, re, sys, unicodedata
from pathlib import Path

SNAP = Path(sys.argv[1])  # folder with one <retailer>.json per key in RETAILERS
OUT = Path(__file__).resolve().parents[1] / "data" / "processed" / "celema_portafolio.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)
FECHA = "2026-09-26"
RETAILERS = {"exito": "Éxito", "carulla": "Carulla", "mercaldas": "Mercaldas", "olimpica": "Olímpica",
             "euro": "Euro Supermercados"}


def norm(s):
    return unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()


# (keyword test, categoria, tipo_proceso) - first match wins
CATEGORIAS = [
    ("kefir", "Kéfir", "Fermentado refrigerado (inferido)"),
    ("grie", "Yogurt griego", "Fermentado refrigerado (inferido)"),
    ("yogurt", "Yogurt", "Fermentado refrigerado (inferido)"),
    ("kumis", "Kumis", "Fermentado refrigerado (inferido)"),
    ("prote", "Bebida láctea alta proteína", "Aséptico SIG SmallFit 250 ml (declarado)"),
    ("ghee", "Mantequilla ghee", "Clarificado, sin refrigeración (declarado)"),
    ("mantequilla", "Mantequilla ghee", "Clarificado, sin refrigeración (declarado)"),
    (" a2", "Leche A2", "Larga vida (inferido)"),
    ("almendra", "Bebida vegetal almendras", "Larga vida (inferido)"),
    ("avena", "Avena líquida", "UHT (inferido)"),
    ("arequipe", "Arequipe", "Concentrado por evaporación (inferido)"),
    (" crema ", "Crema de leche", "UHT larga vida (declarado)"),
    (" te ", "Té listo para tomar", "sin dato"),
    ("nectar", "Néctar / refresco de fruta", "sin dato"),
    ("refresco", "Néctar / refresco de fruta", "sin dato"),
    ("saboriz", "Leche saborizada", "UHT (inferido)"),
    ("vita", "Leche funcional", "UHT (declarado)"),
    ("omega", "Leche funcional", "UHT (inferido)"),
    ("fibra", "Leche funcional", "UHT (inferido)"),
    ("magnesio", "Leche funcional", "UHT (inferido)"),
    ("leche", "Leche líquida", "UHT (inferido)"),
]

CLAIMS = ["deslactosad", "semideslactosad", "a2", "omega", "magnesio", "fibra", "prebiotic", "proteina",
          "sin azucar", "estevia", "stevia", "granola", "libre de lactosa", "descremad", "semidescremad",
          "sin conservantes", "libre de gluten", "artesanal", "sin azucar anadida"]

# Nutrition per 100 g/ml: (test on normalized name, kcal, proteína, grasa, carbohidratos, claims extra, fuente)
NUTRI = [
    (lambda n: " a2" in n, 48, 3.0, 1.9, 4.7, "solo proteína A2; 0 g azúcar añadido; 228 mg calcio/200 ml",
     "https://celema.co/leche-a2/"),
    (lambda n: "kefir" in n and "natural" in n and "granola" not in n, 46, 5.5, 0.0, 5.9,
     "9 cultivos vivos; 0% grasa; 11 g proteína/200 g; sin azúcar añadido", "https://celema.co/kefir/"),
    (lambda n: "ghee" in n or ("mantequilla" in n and "lactosa" in n), 900, 0.0, 100.0, 0.0,
     "sin lactosa ni caseína; no requiere refrigeración", "https://celema.co/mantequilla-ghee/"),
    (lambda n: "prote" in n and "vaini" in n, 79.6, 7.2, 1.56, 9.2, "18 g proteína de suero/250 ml; 3 g fibra prebiótica",
     "https://world.openfoodfacts.org/product/7705436041230"),
]


def presentacion(name):
    m = re.search(r"(\d+\s*unds?\s*x\s*[\d.]+\s*(?:ml|g|gr))|x?\s*([\d.]+)\s*(ml|gr|g|lt|l|und)\b", name, re.I)
    if not m:
        return "sin dato"
    return re.sub(r"\s+", " ", m.group(0).strip().lstrip("x").strip())


rows = []
for key, retailer in RETAILERS.items():
    for p in json.load(open(SNAP / f"{key}.json", encoding="utf-8")):
        if "celema" not in p.get("brand", "").lower() and "celema" not in p["productName"].lower():
            continue
        name = re.sub(r"\s+", " ", p["productName"]).strip()
        n = " " + norm(name) + " "
        cat, proceso = next(((c, pr) for k, c, pr in CATEGORIAS if k in n), ("Otro", "sin dato"))
        o = p["items"][0]["sellers"][0]["commertialOffer"]
        claims = [c for c in CLAIMS if c in n]
        nut = next((x for x in NUTRI if x[0](n)), None)
        fuente = p.get("link") or f"https://www.{key}.com/{p['linkText']}/p"
        rows.append({
            "categoria": cat,
            "producto": name,
            "presentacion": presentacion(name),
            "precio_lista_cop": o.get("ListPrice") or "",
            "precio_oferta_cop": o.get("Price") or "",
            "disponible": "si" if o.get("AvailableQuantity") else "no",
            "retailer": retailer,
            "kcal_100": nut[1] if nut else "",
            "proteina_g_100": nut[2] if nut else "",
            "grasa_g_100": nut[3] if nut else "",
            "carbohidratos_g_100": nut[4] if nut else "",
            "claims": "; ".join(claims + ([nut[5]] if nut else [])),
            "tipo_proceso": proceso,
            "vida_util": "larga, sin refrigeración (declarado)" if cat == "Mantequilla ghee" else "sin dato",
            "fuente_precio": fuente,
            "fuente_nutricion": nut[6] if nut else "",
            "fecha": FECHA,
        })

rows.sort(key=lambda r: (r["categoria"], r["producto"], r["retailer"]))
with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(len(rows), "filas ->", OUT)
