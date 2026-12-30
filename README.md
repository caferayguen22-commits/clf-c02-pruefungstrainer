# CLF-C02 Prüfungstrainer

Kostenloser Übungstrainer für die AWS-Prüfung **Cloud Practitioner (CLF-C02)**, zweisprachig (Deutsch/English).

- **Prüfungssimulation:** 65 Fragen, 90 Min, Verteilung wie in der echten Prüfung.
- **Üben:** Sofort-Feedback mit Erklärung, nur Fehler, nur neue Fragen oder ein Bereich.
- Dein Fortschritt bleibt nur in deinem Browser.

- **Prüfungen 1–23:** 1124 weitere Fragen, mit Zeit oder zum Üben. Antworten in Originalreihenfolge.
- **KI fragen:** Erklärung durch ein lokales Modell, ohne API-Schlüssel.

## KI-Knopf einrichten (LM Studio)

1. In [LM Studio](https://lmstudio.ai) ein Modell laden (kein Embedding-Modell).
2. Unter „Developer“ den Server starten (Port 1234) und „Enable CORS“ einschalten.
3. Im Trainer eine Frage beantworten und „KI fragen“ klicken. Bei mehreren Modellen wählst du daneben aus.

KI-Antworten können falsch sein.

## Fragen 1–23 ändern

Deutsche Texte stehen in `de/`, die englische Quelle in `quelle/`. Danach neu bauen und prüfen:

```bash
python3 werkzeuge/bauen.py
node werkzeuge/pruefen.js
```

`pruefungen.js` wird erzeugt, nicht von Hand ändern. Fragliche oder abgeschnittene Stellen der Quelle sind mit ⚠️ markiert, die Lösungen sind unverändert.

## Quelle

Prüfungen 1–23: [kananinirav/AWS-Certified-Cloud-Practitioner-Notes](https://github.com/kananinirav/AWS-Certified-Cloud-Practitioner-Notes), MIT-Lizenz ([Text](quelle/LICENSE-kananinirav.txt)). Deutsche Übersetzung KI-gestützt.

**Hinweis:** Inoffizielles Lernmaterial, keine echten AWS-Prüfungsfragen, ohne Gewähr. Nicht von AWS unterstützt.
