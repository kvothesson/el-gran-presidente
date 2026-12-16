"""Arma la web de Los Decretos: la portada (decretos.html) y la página del Decreto 003 (la-firma.html).

Uso: python web/build_site.py <directorio de salida>
El workflow .github/workflows/pages.yml lo corre con `_site` y publica el resultado en
GitHub Pages: https://kvothesson.com/el-gran-presidente/
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
URL = "https://kvothesson.com/el-gran-presidente/"
KVO = {"@type": "Person", "name": "Kvothesson", "url": "https://kvothesson.com/"}


def pagina(site, ruta, titulo, desc, head, body, imagen, publicado, modificado):
    url = URL + ruta
    datos = {
        "@context": "https://schema.org", "@type": "Article", "headline": titulo, "description": desc,
        "url": url, "mainEntityOfPage": url, "image": URL + imagen, "inLanguage": "es-AR",
        "datePublished": publicado, "dateModified": modificado, "author": KVO, "publisher": KVO,
        "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by-sa/4.0/deed.es",
    }
    head = re.sub(r"<title>[^<]*</title>", f"<title>{titulo}</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    head = head.replace('href="marca.css"', f'href="{"../" if ruta else ""}marca.css"')
    meta = f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="es_AR">
<meta property="og:image" content="{URL}{imagen}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{URL}{imagen}">
<script type="application/ld+json">{json.dumps(datos, ensure_ascii=False)}</script>
"""
    out = f'<!doctype html>\n<html lang="es">\n<head>\n{meta}{head}\nbody{{margin:0}}\n</style>\n</head>\n<body>{body}\n</body>\n</html>\n'
    destino = site / ruta
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(out, encoding="utf-8", newline="\n")


site = Path(sys.argv[1])
head, body = (HERE / "decretos.html").read_text(encoding="utf-8").split("</style>", 1)
pagina(site, "", "Los Decretos del Gran Presidente",
       "Tres propuestas abiertas para Argentina: regalías en cómputo por los data centers de IA, IA de uso "
       "diario para cada ciudadano y cuatro compromisos firmados por los candidatos antes de votar en 2027.",
       head, body, "og.png", "2026-10-14", "2026-12-15")
pagina(site, "la-firma/", "La firma: cuatro compromisos para los candidatos a presidente 2027",
       "Propuesta abierta para las elecciones 2027 en Argentina: cuentas, deuda, trabajo y escuela, con número "
       "y fecha, que cada candidato firma o rechaza antes de votar. Con hoja para copiar.",
       head, (HERE / "la-firma.html").read_text(encoding="utf-8"), "og-la-firma.png", "2026-12-15", "2026-12-15")

shutil.copy(HERE / "og_1200x630.png", site / "og.png")
shutil.copy(HERE / "og_la_firma_1200x630.png", site / "og-la-firma.png")
shutil.copy(HERE / "marca.css", site / "marca.css")
for clave in HERE.glob("*.txt"):  # clave pública de IndexNow
    shutil.copy(clave, site / clave.name)
print("ok:", site)
