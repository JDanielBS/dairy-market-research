# dairy-market-research — Análisis de mercado lácteo (caso CELEMA)

Scripts en Python y datos para analizar el mercado lácteo del Eje Cafetero a partir de fuentes públicas: interés de búsqueda (Google Trends), catálogos de retailers y registros sanitarios (Invima). Se hizo para el Semillero de Innovación de Alimentos (U. Nacional) como insumo de vigilancia de mercado.

> **Estado:** análisis exploratorio con corte al **2026-09-26**. Los datos son una foto de esa fecha, no se actualizan solos.
> **Autoría:** el análisis y el informe se elaboraron con asistencia de IA (Claude) y fueron revisados por el autor.

## Qué hay

| Script | Fuente | Salida |
| :-- | :-- | :-- |
| `src/trends.py` | Google Trends (Colombia, 2026) | `data/trends_2026/<comparación>_{tiempo,region,relacionadas}.csv` |
| `src/vtex_celema.py` | APIs públicas de catálogo de Éxito, Carulla, Mercaldas, Olímpica y Euro | `data/raw/<fecha>/<retailer>.json` |
| `src/build_portafolio.py` | Las capturas anteriores | `data/processed/celema_portafolio.csv` (SKU × retailer) |
| `src/invima.py` | datos.gov.co, dataset `ui32-p9f2` (registros RS/NSO) | `data/processed/invima_celema.csv` |

Los resultados están resumidos en `reports/celema_informe.md` (hechos con fuente separados de inferencias, con nivel de confianza).

## Cómo correrlo

```bash
python -m venv .venv && source .venv/bin/activate      # en Windows: .venv\Scripts\activate
pip install -r requirements.txt

python src/trends.py data/trends_2026
python src/vtex_celema.py data/raw/2026-09-26
python src/build_portafolio.py data/raw/2026-09-26
python src/invima.py
```

`data/raw/` no se versiona: las capturas de los retailers se regeneran con `vtex_celema.py`.

## Estructura

```
src/        scripts de recolección y construcción del portafolio
data/
  trends_2026/   series de Google Trends por comparación
  processed/     portafolio CELEMA e inscripciones Invima (CSV)
  raw/           capturas crudas de retailers (ignoradas por git)
reports/    informe de mercado
```

## Advertencias

- `trends.py` usa los endpoints web que consume la interfaz de Google Trends, **no una API oficial**: puede dejar de funcionar o limitarse. Los valores son índices relativos (0-100) dentro de cada comparación.
- `vtex_celema.py` consulta los catálogos públicos de los retailers; revisa sus términos de uso antes de repetirlo a gran escala.
- Las ventas por producto no son datos públicos: el informe las estima con señales indirectas y lo declara en cada caso.
- Los nutrientes salen solo de páginas oficiales de CELEMA o de Open Food Facts; lo demás queda vacío.
