#!/usr/bin/env python3
"""Zeigt Prüfungen kompakt zum Übersetzen: python3 werkzeuge/zeigen.py 1 3"""
import json, pathlib, sys
q = json.loads((pathlib.Path(__file__).resolve().parent.parent / "quelle/aws-practice-exams.json").read_text(encoding="utf-8"))
for e in q["exams"]:
    if int(sys.argv[1]) <= e["id"] <= int(sys.argv[2]):
        for f in e["questions"]:
            print(f"@{f['id']} [{''.join('ABCDEF'[a] for a in f['answers'])}]\n{f['prompt']}")
            print("\n".join(f["choices"]))
