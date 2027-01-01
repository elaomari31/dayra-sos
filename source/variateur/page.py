#!/usr/bin/env python3
"""Write the whole app as one HTML file, for a browser. usage: python3 page.py OUT.html"""
import json, pathlib, re, sys
h = pathlib.Path(__file__).parent; r = lambda n: (h / "app" / n).read_text(encoding="utf8")
data = json.dumps(json.loads((h / "faults.json").read_text(encoding="utf8")), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
css = r("style.css"); dark = re.search(r"prefers-color-scheme:dark\)\{:root(\{.*?\})\}", css).group(1)
light = re.match(r":root(\{.*?\})", css).group(1)
css += f":root[data-theme=dark]{dark}\n:root[data-theme=light]{light}\n"
p = r("index.html").replace(",viewport-fit=cover", "")
p = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', "", p)
p = p.replace("</title>", '</title>\n<meta name="claude:search" content="Recherche de codes défaut pour variateurs de vitesse et ascenseurs. On choisit la marque et le modèle, on tape le code affiché, et la page donne la signification, les causes et la solution étape par étape. Application de dépannage en français, avec un champ qui ressemble à un afficheur.">')
p = p.replace('<link rel="stylesheet" href="style.css">', "<style>" + css + "</style>")
p = p.replace('<script src="search.js"></script>', "<script>window.FAULTS=" + data + "</script>\n<script>" + r("search.js") + "</script>").replace('<script src="app.js"></script>', "<script>" + r("app.js") + "</script>")
assert 'src="' not in p
pathlib.Path(sys.argv[1]).write_text(p, encoding="utf8")
