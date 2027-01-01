#!/usr/bin/env python3
"""Build faults.json. With --check DIR, verify each code appears in the manual's extracted text (DIR/<src>.txt)."""
import html, json, re, sys, pathlib
from families import F
import codes_lift, codes_industry, codes_controller
from missing import MISSING
from names_fr import N
here = pathlib.Path(__file__).parent
check = pathlib.Path(sys.argv[2]) if sys.argv[1:2] == ["--check"] else None
out, bad = [], []
for s in codes_lift.S + codes_industry.S + codes_controller.S:
    txt = None
    if check and s["src"]:
        f = check / (s["src"] + ".txt")
        raw = (f if f.exists() else check / s["src"]).read_text(encoding="utf8", errors="ignore")
        # Strip tags only from web pages: PDF text uses < and > as ordinary characters.
        is_html = re.search(r"<html", raw[:5000], re.I)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", raw)) if is_html else raw
    codes, seen = [], set()
    for line in s["text"].strip().splitlines():
        if not line.strip(): continue
        code, nom, fam, *note = line.split("|")
        assert fam in F, line
        if code in seen: bad.append((s["series"], code, "duplicate"))
        seen.add(code)
        codes.append({"code": code, "nom": N.get(nom, nom), "famille": fam,
                      **({"affiche": re.sub(r" \((\d+|alarme)\)$", "", nom)} if nom in N else {}), **({"jusqua": s["span"][code]} if code in s.get("span", {}) else {}),
                      **({"note": note[0]} if note else {})})
        if txt is not None:
            # ADL300 prints the number and the [TAG] on different lines: check the tag.
            num, tag = (code.split() + [""])[:2]
            probe = rf"(?:\[{tag}\]|{num}\s+Opt 2 IO)" if s["series"] == "ADL300" else re.escape(code).replace(r"E\.", r"E\.\s*")
            if code in s.get("probe", {}): probe = re.escape(s["probe"][code])  # text split in the PDF
            if not re.search(r"(?<![A-Za-z0-9])" + probe + r"(?![A-Za-z0-9])", txt, re.I if s.get("ci") else 0):
                bad.append((s["series"], code, "not in manual"))
    out.append({"marque": s["brand"], "serie": s["series"], "ascenseur": s["lift"], "type": s.get("kind", "variateur"),
                "complet": not s.get("partial", False), "verifie": "manuel" if s["src"] or s.get("seen") == "image" else "extrait",
                "source": {"titre": s["doc"], "url": s["url"]}, "codes": codes})
data = {"familles": {k: {"nom": n, "causes": c, "solutions": r} for k, (n, c, r) in F.items()}, "series": out,
        "manquants": [{"marque": b, "serie": s, "ascenseur": lift, "raison": why} for b, s, lift, why in MISSING]}
(here / "faults.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print(len(out), "series,", len({o['marque'] for o in out}), "brands,", sum(len(o["codes"]) for o in out), "codes")
for o in out: print(f"  {o['marque']} {o['serie']}: {len(o['codes'])}{'' if o['complet'] else ' (partial)'}")
arabic = re.findall("[\u0600-\u06ff]", json.dumps(data, ensure_ascii=False))
if arabic: bad.append(("all", len(arabic), "Arabic characters left; the app is in French"))
if bad: print("PROBLEMS", *bad, sep="\n  "); sys.exit(1)
