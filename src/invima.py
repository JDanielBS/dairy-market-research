"""Invima sanitary registrations (RS/NSO) where Celema is holder or has any role (manufacturer, etc.).

Source: datos.gov.co dataset ui32-p9f2 "INFORMACIÓN SOBRE RS Y NSO VIGENTES Y VENCIDAS" (Socrata API).
usage: python src/invima.py  -> writes data/processed/invima_celema.csv (one row per registration x role)
"""
from pathlib import Path
import pandas as pd
import requests

MATCH = "(upper(titular) like '%CELEMA%' OR upper(titular) like '%LECHERA DE MANIZALES%' " \
        "OR upper(nombrerol) like '%CELEMA%' OR upper(nombrerol) like '%LECHERA DE MANIZALES%')"
r = requests.get("https://www.datos.gov.co/resource/ui32-p9f2.json",
                 params={"$where": MATCH, "$limit": 50000}, timeout=300)
r.raise_for_status()
d = pd.DataFrame(r.json())
for c in ("fechaexpedicion", "fechavencimiento"):
    d[c] = pd.to_datetime(d[c]).dt.date
es_celema = lambda s: s.str.upper().str.contains("CELEMA|LECHERA DE MANIZALES", na=False)
d["celema_es_titular"] = es_celema(d["titular"])
d["celema_rol"] = d["rol"].where(es_celema(d["nombrerol"]), "")
d = d.sort_values(["estadoregistro", "fechaexpedicion"], ascending=[False, False])
out = Path(__file__).resolve().parents[1] / "data" / "processed" / "invima_celema.csv"
out.parent.mkdir(parents=True, exist_ok=True)
d.to_csv(out, index=False, encoding="utf-8-sig")
print(len(d), "filas,", d["rsynso"].nunique(), "registros ->", out)
