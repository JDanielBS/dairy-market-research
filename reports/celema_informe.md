# Celema: análisis de mercado (portafolio, ventas, demanda de búsqueda y competidores)

Fecha de corte: 2026-09-26. Autor: José Daniel (con apoyo de Claude).
Datos tabulares: `data/processed/celema_portafolio.csv` (193 filas = SKU × retailer). Script reproducible: `src/build_portafolio.py`.

Convención: **[H]** = hecho con fuente. **[I]** = inferencia mía. Confianza de ventas: **Alta / Media / Baja** según la calidad de la evidencia.

---

## 1. Resumen ejecutivo

- [H] Celema es un jugador regional mediano. Facturó $194.768 millones en 2022, puesto 15 del sector ([La República, oct-2023](https://www.larepublica.co/empresas/la-industria-lactea-en-colombia-mueve-mas-de-12-billones-al-ano-3737155)). Proyectó cerrar 2025 en ~$200.000 millones, con crecimiento de 20% y 25% de exportaciones ([Forbes, jul-2025](https://forbes.co/2025/07/09/negocios/celema-vuelve-a-las-gondolas-y-apuesta-por-el-crecimiento); [Portafolio, sep-2025](https://www.portafolio.co/negocios/empresas/celema-empresa-regional-que-se-abre-espacio-frente-a-las-grandes-marcas-nacionales-640126)).
- [H] Durante 4 años Celema se enfocó en maquila B2B: leche Milo, bebidas Starbucks, bebida de almendras Juan Valdez y yogures de Grupo Éxito ([Portafolio, sep-2025](https://www.portafolio.co/negocios/empresas/celema-empresa-regional-que-se-abre-espacio-frente-a-las-grandes-marcas-nacionales-640126)). En 2025 volvió a góndola con marca propia y un portafolio "saludable/funcional".
- [H] En retail online hay hoy **15 categorías** y **65 SKUs distintos** (por código de barras EAN) de marca Celema en 5 cadenas (Éxito, Carulla, Mercaldas, Olímpica, Euro). Además, Celema vende por **canales que no están en línea**: punto de venta propio, canal tradicional, HORECA y maquila (sección 2.2). El queso crema existe y se vende, pero solo por esos canales.
- [I] Las categorías más estratégicas para Celema son **kéfir**, **leche A2**, **bebida alta proteína (PROT)** y **leches funcionales UHT**. Son las que más SKUs, cadenas y prensa acumulan.
- [I] Hallazgo clave: **ningún competidor vende leche A2 en retail** (Éxito: 1 sola referencia A2, de Celema).
- Las conclusiones generales están en la sección 5.

## 2. Portafolio de Celema (marca propia en retail)

Fuente: API pública VTEX de cada retailer, con el **catálogo completo por marca** (filtro `fq=B:<brandId>`, incluye productos sin stock), consultada el 2026-09-26. Script: `src/vtex_celema.py`. El total de cada cadena coincide con el conteo que da el servidor (Éxito 48, Carulla 38, Mercaldas 50, Olímpica 14, Euro 43). Detalle en el CSV (193 filas = SKU × cadena).

"Nombres" cuenta cómo aparece cada producto en cada cadena. El mismo SKU cambia de nombre según la cadena; el total real es de 65 EAN distintos.

| Categoría | Nombres | Cadenas | Rango precio lista (COP) | Claims principales |
|---|---|---|---|---|
| Kéfir | 32 | 5 | 5.500 (200 g) – 32.050 (1000 g) | 11 g proteína/porción, 0% grasa, 9 cultivos vivos, estevia, granola, sin azúcar añadido |
| Té listo para tomar | 20 | 4 | 4.750 – 24.500 | blanco / rojo, frutas exóticas |
| Bebida láctea alta proteína (PROT) | 16 | 5 | 9.200 – 10.500 (250 ml) | 18 g proteína de suero, 3 g fibra prebiótica |
| Leche funcional UHT | 12 | 4 | 7.500 – 8.900 (900 ml) | omega-3, magnesio, fibra |
| Leche líquida | 12 | 3 | 4.990 – 31.000 | entera, deslactosada, semidescremada |
| Avena líquida | 12 | 5 | 1.890 – 9.900 | original / canela |
| Arequipe | 10 | 4 | 6.800 – 20.600 | artesanal, sin azúcar añadida, con oblea |
| Bebida de almendras | 9 | 4 | 12.350 – 13.900 | sin azúcar, sin conservantes, libre de gluten |
| Néctar / refresco | 9 | 4 | 6.500 – 10.300 | manzana, pera, surtido |
| Mantequilla ghee | 8 | 4 | 20.650 – 51.800 | sin lactosa ni caseína, sin refrigeración |
| Yogurt griego | 6 | 4 | 22.000 – 40.000 | fibra prebiótica |
| Crema de leche | 4 | 2 | 2.790 – 19.150 | UHT larga vida |
| Leche A2 | 3 | 4 | 10.350 – 12.700 (900 ml) | semidescremada, semideslactosada, solo β-caseína A2 |
| Kumis, leche saborizada | 1 c/u | 1–2 | — | kumis listado pero sin stock |

### 2.2 Productos fuera de las cadenas en línea (quesos y otros)

Las cadenas en línea no cubren todo el portafolio. Celema declara más de 12.000 clientes en el Eje Cafetero, con Dollarcity, tiendas regionales, cafés y restaurantes ([La Patria archivo, jun-2022](https://archivo.lapatria.com/publirreportajes/celema-la-marca-local-que-ahora-recorre-el-pais-492172)). Su informe 2025 lista como canales: minimercados, cadenas regionales, hard discount, PAE/gobierno, food service, distribuidores especializados, industria e importadores ([Informe de gestión 2025, p. 6](https://celema.co/wp-content/uploads/2026/05/Informe_de_gestion_2025_compressed.pdf)).

| Producto | Evidencia de venta actual | Canal | Confianza |
|---|---|---|---|
| **Queso crema** | Post de Instagram del 2026-04-04: "Nuestro queso crema… Disponible suelto por kilo 🧀 Mayoristas: consultanos precios" ([IG](https://www.instagram.com/p/DWtqvc5jZYU/)). Formato 1 kg en La Barra Pro, abr-2025 ([La Barra](https://www.revistalabarra.com/productos/queso-crema-celema-1kg)). Presentación de 200 g en Open Food Facts. Registro Invima renovado en abr-2026. | Punto de venta propio / granel, mayoristas, HORECA | Alta |
| Mozzarella, quesillo | Sin evidencia en línea en 2025–2026. Registro Invima vencido el 2026-09-21. | [I] Posible canal tradicional o granel, sin confirmar | Baja |
| Petit suisse, crema láctea para untar | Registro vigente. Petit suisse en Open Food Facts. Sin evidencia de venta 2026. | sin dato | Baja |
| Yogurt entero (melocotón y otros), gelatina, yuyuba, kumis | Rappi (yogurt melocotón, hoy "no disponible") e índice histórico de Mercaldas (yogurt 150 g, gelatina 120 g). Kumis listado sin stock en Éxito y Carulla. | canal tradicional / lonchera | Media (existe) / Baja (vigencia) |
| Arequipe 4,5 kg, yogurt griego 5 kg y 1 kg, crema pasteurizada 10 L, leche saborizada en caja y bolsa, néctares, bebida de almendras | Catálogo HORECA de La Barra Pro ([La Barra](https://www.revistalabarra.com/es/productos/arequipe-celema-de-45kg)) y página Food Service de Celema | Food service | Alta |
| Avena, leche entera y saborizada en bolsa y caja de 200 ml | [Página Gobierno de Celema](https://celema.co/gobierno/) | PAE / gobierno | Alta |

- [H] Celema tiene un punto de venta propio en la planta de Alta Suiza, Manizales ([IG](https://www.instagram.com/celemaoficial/p/CvPlhicSRpq/)).
- [I] Los quesos que se ven en tiendas de Caldas probablemente salen por punto de venta propio, venta a granel o canal tradicional (tiendas y minimercados), que no tienen catálogo en línea. Para cuantificarlos hace falta una visita de campo o una consulta directa a Celema.
- [H] El informe 2025 reporta 39 innovaciones de marca Celema y 13 proyectos de maquila por codesarrollo. También reporta ampliación de capacidad en marmitas de arequipe y medalla de oro al mejor arequipe de mesa (CNLM) ([Informe 2025, pp. 9 y 26–27](https://celema.co/wp-content/uploads/2026/05/Informe_de_gestion_2025_compressed.pdf)).

Lanzamientos anunciados, sin SKU en retail todavía: queso crema vegetal y maltas RTD ([La Patria, nov-2024](https://www.lapatria.com/economia/celema-regresa-las-gondolas-de-los-supermercados-con-un-mercado-mas-saludable)). Celema reporta 39 innovaciones en el último año ([La República, mar-2026](https://www.larepublica.co/especiales/empresario-del-ano-2025/leche-a2-llega-al-mercado-colombiano-de-la-mano-de-celema-pionera-en-la-innovacion-4346352)), 15 referencias en 6 meses y 80 más en 2 años ([Portafolio, sep-2025](https://www.portafolio.co/negocios/empresas/celema-empresa-regional-que-se-abre-espacio-frente-a-las-grandes-marcas-nacionales-640126)).

### Datos nutricionales disponibles (por 100 g o 100 ml)

| Producto | kcal | Proteína g | Grasa g | Carbohidratos g | Fuente |
|---|---|---|---|---|---|
| Leche A2 semidescremada | 48 | 3,0 | 1,9 | 4,7 | [celema.co/leche-a2](https://celema.co/leche-a2/) |
| Kéfir natural descremado | 46 | 5,5 | 0,0 | 5,9 | [celema.co/kefir](https://celema.co/kefir/) |
| Mantequilla ghee | 900 | 0,0 | 100 | 0,0 | [celema.co/mantequilla-ghee](https://celema.co/mantequilla-ghee/) |
| PROT vainilla | 79,6 | 7,2 | 1,56 | 9,2 | [Open Food Facts](https://world.openfoodfacts.org/product/7705436041230) |
| Yogurt mora (1 L) | 105 | 2,5 | 3,0 | 17,5 | [Open Food Facts](https://world.openfoodfacts.org/product/7705436081946) |

Los retailers no publican la tabla nutricional en texto (solo en imagen). Para el resto de SKUs el dato es "sin dato".

### 2.1 Registros sanitarios Invima

Fuente: dataset de datos abiertos [ui32-p9f2 "Información sobre RS y NSO vigentes y vencidas"](https://www.datos.gov.co/resource/ui32-p9f2.json), actualizado el 2026-09-16 y consultado el 2026-09-26. Script: `src/invima.py`. Datos: `data/processed/invima_celema.csv` (153 filas, 135 registros donde Celema es titular o fabricante). La consulta web de Invima tiene reCAPTCHA; por eso uso los datos abiertos.

| | Vigentes | Vencidos |
|---|---|---|
| Celema titular (marca propia) | 29 | 29 |
| Otro titular, Celema fabricante (maquila) | 30 | 47 |

**Marca propia vigente:** leche UHT (entera, semidescremada, deslactosada, con omega-3/DHA, fibra prebiótica y magnesio), leche pasteurizada, kéfir, yogurt, yogurt griego, kumis, avena, bebidas lácteas, malteada UHT, crema de leche, mantequilla/ghee, arequipe, queso crema, mozzarella, quesillo, petit suisse, crema láctea para untar, bebida de almendras/avellana, té blanco, néctar, refrescos y gelatina.
- [H] **Kéfir:** RSA-0034419-2024, expedido el 2024-11-07 (descremado; natural, mango-maracuyá…).
- [H] **Yogurt griego:** dentro de RSA-0023104-2023 (yogurt descremado, nombre de fantasía "Yogurt griego" y "Yogurt griego bebible").
- [H] **Leche A2:** no hay ningún registro que mencione "A2". [I] Probablemente está cubierta por el registro general de leche UHT RSA-0034994-2024 (2024-12-13). El atributo A2 es un claim de origen, no un producto distinto ante Invima.
- [H] **PROT:** ningún registro de Celema menciona "proteína". [I] Puede estar bajo "bebida láctea UHT" RSA-0038119-2025. Pendiente verificar con el número de registro del empaque.
- [H] **Quesos:** queso crema RSA-002255-2016 (renovado el 2026-04-29, vence en 2031), petit suisse RSA-006958-2018 (vence en 2028) y crema láctea para untar RSA-0034488-2024. Mozzarella y quesillo RSA-002566-2016 **vencieron el 2026-09-21**. Queso prensa y bocconcini orgánico vencieron en 2024. Hay 0 quesos en las 5 cadenas en línea, pero el queso crema **sí se vende** a granel, a mayoristas y en HORECA (ver 2.2).
- [H] Ritmo de registros propios vigentes por año de expedición: 2023: 7, 2024: 8, 2025: 4, 2026: 4. Es consistente con la ola de lanzamientos de 2024–2025.

**Maquila vigente (Celema fabrica para otras marcas):**

| Titular | Registros | Productos |
|---|---|---|
| Team Foods (Jappi) | 6 | bebidas de almendra, coco, cacao; avena con almendras |
| Galletas Noel (Nutresa) | 4 | bebidas vegetales de almendra, coco, almendra-avena, cacao |
| Toning | 2 | bebida de almendras y de coco con colágeno |
| Nutrimenti | 2 | leche con avena, leche achocolatada |
| Nestlé | 1 | leche malteada Milo UHT |
| Productos Naturales de la Sabana (**Alquería**) | 1 | leche UHT semidescremada "Balance" |
| DASA de Colombia | 1 | yogurt cuchareable Alquería y **yogurt griego (Griego Alquería, Griego Freskaleche)** |
| Colcafé, Cía. Nacional de Chocolates, Postobón (Bilac), Ingredion, ICBF (2), Trululu, Café Quindío, Rich, Super, Sin Fuds, Cero por Ciento | 1 c/u | bebidas con café, leche chocolatada, bebida de almendras, alimentos líquidos a base de leche (ICBF), leche UHT, arequipe |

- [H] Celema aparece como **uno de varios fabricantes** en esos registros. Por ejemplo, en la leche de Alquería y en el yogurt griego de DASA también fabrican Alquería y Freskaleche. No es proveedor exclusivo.
- [I] Implicación: parte de los productos de otras marcas (leche Alquería, yogurt griego Alquería/Freskaleche) puede salir de la planta de Celema. También explica el ~50% del mercado de bebida de almendras que declara Celema: 12 registros vigentes de bebidas vegetales para terceros.
- [H] Establecimiento vigilado: planta de Manizales ("CR 22 No 7179 BR ALTA SUIZA", según el dataset), estado activo, concepto sanitario **favorable**. Líneas: leche UHT, bebidas a base de agua, néctares y refrescos, arequipe, queso crema y yogurt ([uhs6-qp53](https://www.datos.gov.co/resource/uhs6-qp53.json), corte 2025-05-27).
- [H] Celema no aparece en los listados de fábricas certificadas BPM (jdjx-jx6d) ni HACCP (rbvn-xj2w) de Invima.

## 3. Productos y categorías con mejor venta

No hay ventas por SKU públicas. Ranking por evidencia:

| # | Categoría | Evidencia | Confianza |
|---|---|---|---|
| 1 | Leche líquida UHT (entera, deslactosada, funcional) | Negocio histórico. Producción de 15 millones de unidades al mes ([La Patria, nov-2024](https://www.lapatria.com/economia/celema-regresa-las-gondolas-de-los-supermercados-con-un-mercado-mas-saludable)). 17 SKUs en 3 cadenas. Inversión aprobada de USD 8,5 millones en una línea Tetra Pak ([Portafolio](https://www.portafolio.co/negocios/empresas/celema-empresa-regional-que-se-abre-espacio-frente-a-las-grandes-marcas-nacionales-640126)). | Media |
| 2 | Bebida de almendras | Celema dice producir ~50% de la bebida de almendras en Colombia, incluida la maquila ([La Patria](https://www.lapatria.com/economia/celema-regresa-las-gondolas-de-los-supermercados-con-un-mercado-mas-saludable)). Es una cifra de la empresa, no auditada. | Alta (dato declarado) |
| 3 | Kéfir | Es la categoría con más nombres de producto (32) y está en las 5 cadenas con varios formatos. Celema lo lanzó antes que Alpina ([Portafolio](https://www.portafolio.co/negocios/empresas/celema-empresa-regional-que-se-abre-espacio-frente-a-las-grandes-marcas-nacionales-640126)). | Media |
| 4 | Bebida alta proteína PROT | 16 nombres en 5 cadenas y nota de lanzamiento ([TheFoodTech, dic-2025](https://thefoodtech.com/soluciones-y-tecnologia-alimentaria/celema-presenta-una-bebida-de-alto-valor-nutricional/)). | Media |
| 5 | Leche A2 | Es producto insignia en prensa, pero con volumen chico. Tiene 11 fincas con validación A2A2 ([eDairyNews, ago-2026](https://es.edairynews.com/celema-leche-a2-colombia/)). El dato de ~20.000 L/día solo aparece en fragmentos de búsqueda; no lo verifiqué en el texto completo. Su precio es ~2,4 veces el de la leche deslactosada Celema (1.383 vs 567 COP/100 ml en Mercaldas). | Media (estratégico) / Baja (volumen) |
| 6 | Refrescos (exportación) | Celema dice tener 50% del mercado de refrescos en Venezuela ([La Patria](https://www.lapatria.com/economia/celema-regresa-las-gondolas-de-los-supermercados-con-un-mercado-mas-saludable)). Fuera del foco lácteo. | Alta (dato declarado) |

### 3.1 Demanda de búsqueda en Google Trends (2026-01-01 a 2026-09-26)

Datos: `data/trends_2026/*.csv`, generados con `src/trends.py` (índice diario de 0 a 100, Colombia). Cada comparación de 5 términos es relativa solo a sí misma. Consultado el 2026-09-26. Promedios mensuales:

| Término | Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Sep | Jul–sep vs ene–mar |
|---|---|---|---|---|---|---|---|---|---|---|
| kefir | 52,8 | 69,1 | 75,6 | 74,8 | 69,6 | 52,4 | 47,9 | 42,4 | 37,8 | −35% |
| yogurt griego | 18,4 | 24,1 | 24,4 | 24,8 | 23,1 | 18,5 | 22,7 | 24,2 | 25,3 | +8% |
| leche deslactosada | 2,4 | 3,4 | 4,5 | 3,8 | 3,2 | 2,1 | 3,9 | 3,7 | 5,3 | +23% |
| ghee | 0,7 | 0,0 | 0,8 | 0,6 | 0,3 | 0,3 | 0,3 | 0,4 | 1,6 | +36% |
| leche a2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |

| Marca | Promedio nacional 2026 | Participación en Caldas | Participación en Risaralda |
|---|---|---|---|
| Alpina | 48,4 | 33% | 43% |
| Colanta | 43,1 | 46% | 50% |
| Alquería | 2,0 | 2% | 4% |
| Celema | 0,1 | **19%** | 3% |
| Parmalat | 0,1 | 0% | 0% |

Hallazgos:
- [H] **Kéfir** es el término lácteo "saludable" más buscado de 2026, con 2,5 veces el volumen de "yogurt griego". Tocó techo en marzo y abril y cayó 35% hacia septiembre.
- [I] La búsqueda de kéfir es sobre todo **informativa y casera**: "que es kefir", "kefir de agua", "búlgaros", "como hacer kefir". Las consultas de marca o compra son pocas: "kefir d1" (9), "kefir alpina" (4), "kefir precio" (5).
- [I] La búsqueda de **yogurt griego es comercial y estable**. Las consultas top son "yogurt griego d1" (100), "yogurt alpina", "yogurt griego ara", "dejamu", "san martin", "sketos" y "precio".
- [H] Los **discounters D1 y Ara** aparecen como destino de compra en kéfir, yogurt griego, ghee y leche deslactosada. No están en el mapeo de retailers (sección 4); es un vacío por cubrir.
- [H] **Leche A2 tiene 0 búsquedas** en todo 2026, a nivel nacional y en Caldas. [I] La categoría la empuja la oferta (Celema), no la demanda. Requiere educación del consumidor.
- [H] **Celema** tiene una marca casi invisible a nivel nacional (índice 0,1), pero en Caldas concentra el 19% de las búsquedas entre las 5 marcas. Es una marca regional.
- [H] Las búsquedas por marca de kéfir ("kefir celema", "kefir alpina"…) y las series filtradas solo a Caldas tienen volumen demasiado bajo: menos de 15 días con dato. No sirven para sacar conclusiones.

### 3.2 Leche entera UHT: Celema vs Colanta (búsquedas y proxies de compra)

Datos: `data/trends_2026/leche_*.csv` (web y Google Shopping, 2026-01-01 a 2026-09-26) y catálogos VTEX del 2026-09-26. No hay ventas públicas por SKU. "Compra" se aproxima con presencia en cadenas, stock y precio.

**Búsquedas (Google Trends, Colombia):**

| Término | Días con dato (de 269) | Promedio 2026 |
|---|---|---|
| leche colanta | 59 | 12,1 |
| leche alpina | 19 | 2,3 |
| leche alqueria | 19 | 2,3 |
| leche celema | 0 | 0 |

- [H] Participación por departamento, acumulada en el período (`leche_marca_region.csv`, `leche_celema_vs_colanta_region.csv`, `celema_vs_colanta_region.csv`). Hay 28 departamentos con dato; Celema solo aparece en 6:

| Departamento | "leche celema" vs "leche colanta" | Marca "Celema" vs "Colanta" | Entre 4 leches: Colanta / Alpina / Alquería / Celema |
|---|---|---|---|
| Caldas | 21 / 79 | 29 / 71 | 58 / 0 / 26 / 16 |
| Risaralda | 21 / 79 | 8 / 92 | 48 / 17 / 23 / 12 |
| Bogotá | 6 / 94 | 4 / 96 | 33 / 27 / 38 / 2 |
| Valle del Cauca | 0 / 100 | 5 / 95 | 45 / 28 / 27 / 0 |
| Atlántico | 0 / 100 | 3 / 97 | 33 / 39 / 28 / 0 |
| Antioquia | 2 / 98 | 0 / 100 | 64 / 15 / 20 / 1 |
| Quindío | 0 / 100 | 0 / 100 | 54 / 24 / 22 / 0 |
| Otros 21 (Cundinamarca, Santander, Tolima, Huila, Meta, Boyacá, Nariño, Cauca, Córdoba, Costa…) | 0 / 100 | 0 / 100 | Colanta entre 32% y 97%; Celema 0 |

- [H] A nivel nacional, la marca "Colanta" tiene dato 268 de 269 días (promedio 54,5) y "Celema" 15 días (promedio 0,3).
- [I] Entre las 4 leches, Colanta lidera en la mayoría de departamentos. Alpina la supera en Atlántico, Cesar, Norte de Santander y Sucre; Alquería en Bogotá.
- [H] "leche entera colanta" tiene 12 días con dato; "leche entera celema", 0. Nadie busca "leche uht" o "larga vida" por marca: 0 días.
- [H] Consultas relacionadas con "leche colanta": "crema de leche colanta" (100), "leche colanta entera" (89), "bolsa de leche colanta" (37). "leche celema" no tiene volumen suficiente para generar consultas relacionadas.
- [H] En Google Shopping casi no hay datos para ninguna marca (≤ 3 días), y Celema tiene 0.
- [H] Las series filtradas solo a Caldas o Risaralda tienen ≤ 4 días con dato. No sirven para conclusiones.

**Presencia, stock y precio de lista de la leche entera (2026-09-26):**

| Cadena | Celema | Colanta |
|---|---|---|
| Éxito | 2 SKUs, ambos **sin stock** | 11 SKUs con stock; UHT 1 L: 5.440 |
| Carulla | no vende | 11 SKUs con stock; UHT 1 L: 5.600 |
| Olímpica | no vende leche entera simple (solo funcionales) | con stock; entera 1 L: 4.400 |
| Mercaldas (Manizales) | 3 SKUs con stock; 900 ml: 5.300 (5.889/L); 6×1 L: 31.000 (5.167/L) | con stock; 1 L: 5.700; 6×1 L: 31.800–33.900 |
| Euro | 2 SKUs con stock; UHT caja 900 ml: 5.190 (5.767/L); 6×200 ml: 9.150 | con stock; UHT caja 1 L: 5.950; 6×200 ml: 7.450 |

- [I] Colanta domina la búsqueda de leche incluso en Caldas (58% contra 16% de Celema) y está en las 5 cadenas. La leche entera de Celema solo tiene stock en cadenas del Eje Cafetero (Mercaldas, Euro), con un precio por litro similar al de Colanta o algo mayor.
- [H] Escala total (no solo leche entera): Colanta facturó $3,4 billones en 2022; Celema, $194.768 millones (unas 17 veces menos).
- [I] Colanta es la leche entera que el consumidor busca y encuentra en todas las cadenas.

## 4. Mapa de competidores por categoría

Base: búsqueda en la API de Éxito, 2026-09-26. Conté productos listados por marca. La búsqueda por palabra es amplia, así que las cifras son proxy de presencia, no de ventas.

| Categoría | Competidores en Éxito (n.º de productos) | Precio de referencia (COP/100 g, precio lista) |
|---|---|---|
| Kéfir | San Martín (20), Deja-Mu (6), Alpina (4), Pasco (4), Sketos (2), Taeq (1) | Celema 1 kg: 3.205 · Alpina 1 kg: 3.030 · San Martín 1 L: 3.605 · Deja-Mu 1 kg: 2.140 – 3.185 · Sketos: 2.620 · Taeq: 2.590 |
| Yogurt (incluye griego) | San Martín (33), Deja-Mu (22), Alpina (18), Sketos (12), Zorba (12), Colanta (8), Pasco, El Zarzal | sin dato comparable |
| Leche líquida | Alquería (25), Colanta (23), Frescampo (23), Alpina (13), Parmalat (7), Celema (5) | Celema deslactosada 900 ml: 567/100 ml |
| Leche A2 | **Ninguno** (solo Celema) | Celema: 1.383/100 ml |
| Bebida alta proteína | Quicken (12, marca de nutrición deportiva), Benet (2), Nude (1) | Celema 250 ml: 3.870 – 4.140/100 ml · Benet: 4.280 · Nude: 6.020 |
| Ghee | Karavansay (7), Taeq (3), Labores Lácteas (2), Autor, Campo Real, Deja-Mu | Celema 200 g: 13.850 · Taeq 420 g: 7.595 · Campo Real 200 g: 12.825 · Autor 200 g: 16.725 |
| Arequipe | SM, Frescampo, Pomona, Colanta, Alpina, Alquería | sin dato comparable |
| Kumis / avena | Alpina domina (12 kumis, 18 avena), Colanta, Colácteos | — |

Contexto del sector:
- [H] Ingresos 2022: Colanta $3,4 billones, Alpina $2,16 billones, Nestlé $2,08 billones, Alquería $1,15 billones. La industria mueve más de $12 billones al año ([La República, oct-2023](https://www.larepublica.co/empresas/la-industria-lactea-en-colombia-mueve-mas-de-12-billones-al-ano-3737155)).
- [H] Alpina lanzó Kéfir Plus con fibra GOS en agosto de 2025 ([La República](https://www.larepublica.co/empresas/alpina-lanza-su-nueva-linea-de-negocio-kefir-plus-el-primero-con-la-fibra-gos-4225559)). Según FoodNewsLatam, en 8 meses cuadruplicó las ventas esperadas y llegó a ~1/5 de su categoría de yogur griego. Ese dato viene de un fragmento de búsqueda; la página no cargó. Confianza media.
- [H] Consumo per cápita de leche: 147 L/año ([La República, mar-2026](https://www.larepublica.co/especiales/empresario-del-ano-2025/leche-a2-llega-al-mercado-colombiano-de-la-mano-de-celema-pionera-en-la-innovacion-4346352)).
- [H, baja confianza] Mercado de yogur en Colombia: USD 810 millones en 2024, con crecimiento anual compuesto (CAGR) de 3,5% hasta 2034 ([Informes de Expertos](https://www.informesdeexpertos.com/informes/mercado-de-yogur-en-colombia), consultora comercial).

## 5. Conclusiones generales

**Qué es Celema hoy**
1. [H] Es un jugador regional mediano: facturó $194.768 millones en 2022, unas 17 veces menos que Colanta. Pasó de cuatro años de maquila B2B a volver a góndola con marca propia en 2025.
2. [H] Su portafolio en retail online es amplio y se concentra en categorías "saludables/funcionales": 65 SKUs distintos en 15 categorías y 5 cadenas, con kéfir como la categoría más extensa (32 nombres, en las 5 cadenas), seguida de té, bebida alta proteína (PROT) y leches funcionales.
3. [H] Parte relevante del negocio no se ve en línea: queso crema (granel, mayoristas, HORECA), food service y PAE/gobierno. Además fabrica para terceros: 30 registros Invima vigentes como fabricante de otras marcas, frente a 29 vigentes de marca propia.

**Qué dicen la demanda y los competidores**
4. [H] La marca Celema es casi invisible a nivel nacional en Google Trends (índice 0,1 frente a 48,4 de Alpina y 43,1 de Colanta), pero concentra el 19% de las búsquedas entre cinco marcas en Caldas. Es una marca regional.
5. [H] Entre los lácteos "saludables", el kéfir es el término más buscado de 2026 (2,5 veces "yogurt griego"), pero cayó 35% entre enero–marzo y julio–septiembre. [I] Su búsqueda es sobre todo informativa o casera, con pocas consultas de compra.
6. [H] El yogurt griego tiene demanda de búsqueda menor pero estable (+8%) y orientada a compra, con D1 y Ara como destinos frecuentes. Esos discounters no están mapeados en este análisis.
7. [H] La leche A2 tiene 0 búsquedas en 2026 y ningún competidor la vende en retail. [I] Es una categoría empujada por la oferta de Celema, no por la demanda.
8. [I] En leche entera UHT, Celema compite en desventaja frente a Colanta: Colanta tiene stock en las 5 cadenas y domina la búsqueda incluso en Caldas (58% frente a 16%); la leche entera de Celema solo tiene stock en Mercaldas y Euro, con un precio por litro similar o algo mayor.
9. [I] Por evidencia indirecta (SKUs, cadenas, prensa e inversión declarada), la leche UHT y la bebida de almendras (~50% del mercado, cifra declarada no auditada) parecen sostener el volumen; kéfir, PROT y A2 parecen sostener el posicionamiento. Confianza media.

**Limitaciones**
- Es una foto del 2026-09-26: precios, stock y catálogos cambian.
- Las ventas por SKU no son públicas (Nielsen, Kantar y Euromonitor son de pago); el ranking de la sección 3 es por evidencia indirecta.
- Google Trends da índices relativos dentro de cada comparación. Las series por marca de leche y las filtradas a Caldas o Risaralda tienen muy pocos días con dato y no permiten conclusiones.
- Los retailers no publican la tabla nutricional en texto, así que la mayoría de SKUs queda "sin dato".
- Pendientes: catálogos de D1, Ara y Jumbo (error de certificado SSL), consulta a Supersociedades, registro Invima exacto de la leche A2 y de PROT (hay que leerlo en el empaque), y verificar en el texto completo la cifra de ~20.000 L/día de leche A2.
