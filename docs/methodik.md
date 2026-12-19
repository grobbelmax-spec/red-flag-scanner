# Methodik

Dieses Dokument beschreibt, wie der Scanner zu seinen Ampeln kommt und welche Annahmen dahinterstehen.

## 1. Ausgangslage

In einem M&A-Prozess liegt vor dem Zugang zum Datenraum meist nur öffentliches Material vor: Geschäftsberichte,
Ad-hoc-Mitteilungen, Teaser. Ein erfahrenes Deal-Team liest diese Unterlagen gezielt auf Warnsignale, bevor Zeit und
Beraterbudget in eine volle Due Diligence fließen. Der Scanner strukturiert genau diesen ersten Lesedurchgang:
gleiche Fragen für jedes Unternehmen, jede Aussage mit Fundstelle, Ergebnis als Foliensatz.

## 2. Ablauf

```
Geschäftsbericht (PDF)
   │  pdf_lesen.py       Text je Seite, auch bei verschlüsselten PDFs und Ligaturen
   ▼
Vorfilter                vorfilter.py: je Kategorie die Seiten mit den meisten Suchbegriffen
   │                     (ein Bericht hat 150–350 Seiten, bewertet werden je Kategorie bis zu 8)
   ▼
Bewertung                ki_analyse.py: Sprachmodell bewertet die Seiten nach dem Prüfkatalog
   │                     und liefert JSON in festem Schema (Ampel, Begründung, Funde mit Seite + Zitat)
   ▼
Zitatprüfung             Code prüft jedes Zitat wörtlich gegen die genannte Seite
   ▼
Quality of Earnings      qoe.py: Modell liefert nur belegte Zahlen, der Code rechnet
   ▼
Ausgabe                  bericht.py / folien.py: Onepager, Foliensatz, Sammeltabelle
```

## 3. Prüfkatalog

Der Katalog ([`pruefkatalog.yaml`](../pruefkatalog.yaml)) legt für fünf Bereiche fest, wonach gesucht und wie bewertet wird:

| Bereich | Typische Warnsignale |
|---|---|
| Fortbestand (Going Concern) | Hinweis des Abschlussprüfers auf wesentliche Unsicherheit, bestandsgefährdende Risiken |
| Finanzierung und Covenants | Covenant-Bruch, Waiver, kurzfristige Fälligkeiten ohne Anschlussfinanzierung, hoher Verschuldungsgrad |
| Abhängigkeiten | Kundenkonzentration, Abhängigkeit von einzelnen Produkten, Lieferanten oder Personen |
| Rechtliches | Behördliche Untersuchungen, wesentliche Verfahren, Eventualverbindlichkeiten |
| Bilanzqualität | Eingeschränktes Testat, Korrekturen früherer Abschlüsse, Schwächen im Kontrollsystem, hohe Bereinigungen |

Der Katalog ist austauschbar: Für eine andere Fragestellung (z. B. ESG oder IT-Risiken) wird eine Kopie angepasst
und mit `--katalog` übergeben. Der Code bleibt gleich.

## 4. Belegpflicht und Zitatprüfung

Sprachmodelle können plausibel klingende, aber falsche Belege erzeugen. Deshalb:
- Jeder Fund braucht eine Seitenzahl und ein **wörtliches Zitat**.
- Der Code vergleicht das Zitat nach einer Normalisierung (Groß-/Kleinschreibung, Zeilenumbrüche, Silbentrennung,
  Ligaturen) mit dem Text der genannten Seite.
- Nicht bestätigte Zitate werden im Onepager und auf den Folien sichtbar markiert, nicht stillschweigend übernommen.
- Antworten, die nicht exakt dem Schema entsprechen (z. B. unbekannte Ampelwerte oder Zusatzfelder), werden abgelehnt.

## 5. Quality of Earnings light

Das Modell sucht das berichtete EBITDA, die Bereinigungen des Managements und alle Schuldenposten, jeweils mit
Seite und Zitat, und ordnet jede Bereinigung als *nachvollziehbar* oder *fraglich* ein. Gerechnet wird im Code:

| Größe | Berechnung |
|---|---|
| Bereinigtes EBITDA | berichtetes EBITDA + alle Bereinigungen (Sicht des Managements) |
| Konservatives EBITDA | berichtetes EBITDA + nur nachvollziehbare Bereinigungen |
| Net Debt (eng) | Finanzschulden − Liquidität |
| Net Debt (weit) | Net Debt (eng) + schuldenähnliche Posten (z. B. Pensionen, Factoring) |
| Verschuldungsgrad | Net Debt (weit) / konservatives EBITDA; bei EBITDA ≤ 0 nicht berechenbar |

So wird sichtbar, wie stark das Bild des Managements von einer vorsichtigen Sicht abweicht
(Beispiel Gerresheimer 2025: 4,95x laut Unternehmen, 6,7x konservativ).

## 6. Gesamturteil

Eine feste Regel statt Ermessen: ab zwei roten Bereichen **Hohes Risiko**, bei genau einem **Erhöhtes Risiko**,
sonst kein Hinweis auf hohes Risiko. Gelbe Bereiche allein lösen kein Urteil aus.

## 7. Betriebsarten

| Modus | Aufruf | Zweck |
|---|---|---|
| API | ohne Zusatz | Bewertung direkt über die Claude API; vor dem Lauf werden die Kosten geschätzt und bestätigt |
| Export/Import | `--export`, danach `--import` | Ohne API-Zugang: Anfragen werden als Dateien exportiert, in einer Chat-Oberfläche beantwortet und wieder eingelesen. Ab dem Import läuft alles identisch zum API-Weg, inklusive Schema- und Zitatprüfung |
| Stichwort-Baseline | `--demo` | Ohne Sprachmodell: Ampeln nur aus Stichwort-Treffern. Dient als Vergleichsmaßstab |
| Nur Vorfilter | `--ohne-ki` | Zeigt die ausgewählten Seiten und die geschätzten Kosten |

## 8. Validierung

- **Berichte mitten in der Krise** (Leoni 2022, Gerresheimer 2025, BigBear.ai 2024) und ein gesunder
  Vergleich (Nemetschek 2025): prüft, ob vorhandene Warnsignale vollständig und belegt gefunden werden.
- **Ex-ante-Backtest** über 12 Berichte: prüft, ob Warnsignale schon im Jahr *vor* einer Krise sichtbar sind,
  mit vorab festgelegten Regeln. Details: [backtest/ergebnisse.md](../backtest/ergebnisse.md).
- **Net Debt** stimmte in den abgeglichenen Fällen (Leoni 2022, Gerresheimer 2025, Nemetschek 2025, Jungheinrich 2023) mit der Angabe des Unternehmens überein.

## 9. Grenzen

- Outside-in-Screening ersetzt keine Due Diligence. Der Bericht zeigt nur, was das Unternehmen selbst offenlegt.
- Bilanzmanipulation, die im Bericht nicht angelegt ist, kann der Scanner nicht erkennen (siehe Adler, GRENKE im Backtest).
- Für Banken, Versicherungen und Leasinggesellschaften passen die Finanzierungskennzahlen nur eingeschränkt.
- Der Vorfilter arbeitet mit Suchbegriffen; ungewöhnliche Formulierungen können Seiten verfehlen. Der Katalog wurde
  nach jedem Lauf um fehlende Begriffe ergänzt (z. B. BaFin, IAS 8, englische Begriffe für US-Berichte).
