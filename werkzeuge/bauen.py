#!/usr/bin/env python3
"""Baut pruefungen.js aus quelle/ (Englisch) und de/*.txt (Deutsch) und prüft dabei alles.

Format in de/*.txt, je Frage:
@pe-1-1
deutsche Frage
eine Zeile je Antwort, gleiche Reihenfolge wie im Original ("=" = bleibt wie Englisch)
! optionaler Hinweis, z. B. wenn die Lösung der Quelle zweifelhaft ist
"""
import json, pathlib, sys

wurzel = pathlib.Path(__file__).resolve().parent.parent
quelle = json.loads((wurzel / "quelle/aws-practice-exams.json").read_text(encoding="utf-8"))
alle = {q["id"]: q for e in quelle["exams"] for q in e["questions"]}
de, fehler = {}, []

for datei in sorted((wurzel / "de").glob("*.txt")):
    for block in datei.read_text(encoding="utf-8").split("\n@"):
        zeilen = [z.strip() for z in block.lstrip("@").splitlines() if z.strip()]
        if not zeilen:
            continue
        fid, rest = zeilen[0], zeilen[1:]
        hinweis = " ".join(z[1:].strip() for z in rest if z.startswith("!"))
        rest = [z for z in rest if not z.startswith("!")]
        if fid not in alle:
            fehler.append(f"{datei.name}: unbekannte Frage {fid}")
        elif fid in de:
            fehler.append(f"{datei.name}: {fid} doppelt übersetzt")
        elif len(rest) != 1 + len(alle[fid]["choices"]):
            fehler.append(f"{datei.name}: {fid} hat {len(rest)-1} Antworten statt {len(alle[fid]['choices'])}")
        else:
            de[fid] = (rest[0], rest[1:], hinweis)

pruefungen = []
for e in quelle["exams"]:
    fragen = []
    for q in e["questions"]:
        frage, opts, hinweis = de.get(q["id"], (None, None, ""))
        x = {
            "id": q["id"],
            "q": [frage or q["prompt"], q["prompt"]],
            "o": [[opts[i] if opts and opts[i] != "=" else c, c] for i, c in enumerate(q["choices"])],
            "a": q["answers"],
        }
        if hinweis:
            x["h"] = hinweis
        if not all(all(p) for p in [x["q"], *x["o"]]) or not x["a"] or max(x["a"]) >= len(x["o"]):
            fehler.append(f"{q['id']}: leerer Text oder ungültige Lösung")
        fragen.append(x)
    pruefungen.append({"n": e["id"], "fragen": fragen})

anzahl = sum(len(p["fragen"]) for p in pruefungen)
if anzahl != quelle["questionCount"]:
    fehler.append(f"{anzahl} Fragen statt {quelle['questionCount']}")
if fehler:
    sys.exit("FEHLER:\n" + "\n".join(fehler))
(wurzel / "pruefungen.js").write_text(
    "// Automatisch erzeugt von werkzeuge/bauen.py – nicht von Hand ändern.\n"
    "// Quelle: github.com/kananinirav/AWS-Certified-Cloud-Practitioner-Notes (MIT)\n"
    "const PRUEFUNGEN = " + json.dumps(pruefungen, ensure_ascii=False, separators=(",", ":")) + ";\n",
    encoding="utf-8")
print(f"OK: {len(pruefungen)} Prüfungen, {anzahl} Fragen, davon {len(de)} auf Deutsch, "
      f"{sum(1 for v in de.values() if v[2])} mit Hinweis")
