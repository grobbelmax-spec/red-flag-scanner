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
Fakten                   ki_analyse.py: Sprachmodell beantwortet feste Faktenfragen je Bereich
   │                     und liefert JSON in festem Schema (Fakten, Funde, Begründung, je mit Seite + Zitat)
   ▼
Zitatprüfung             Code prüft jedes Zitat wörtlich gegen die genannte Seite
   ▼
Quality of Earnings      qoe.py: Modell liefert nur belegte Zahlen, der Code rechnet
   ▼
Regelwerk                regeln.py: Code berechnet aus belegten Fakten (und QoE) die Ampel je Bereich
   ▼
Ausgabe                  bericht.py / folien.py: Onepager, Foliensatz, Sammeltabelle
```

## 3. Prüfkatalog

Der Katalog ([`pruefkatalog.yaml`](../pruefkatalog.yaml)) legt für fünf Bereiche fest, wonach gesucht wird; die Faktenfragen und Regeln je Bereich stehen in Abschnitt 5:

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

## 5. Regelwerk: Fakten vom Modell, Ampel vom Code

Das Sprachmodell vergibt keine Ampeln. Es beantwortet je Bereich eine feste Liste von Faktenfragen, jeweils mit
Wert, Seite und wörtlichem Zitat, z. B. `covenant_ereignis: ja (S. 67, „…“)` oder `groesster_kunde_prozent: 38,0`.
Der Code ([`bausteine/regeln.py`](../bausteine/regeln.py)) prüft jedes Zitat und wendet dann feste Regeln an:

| Bereich | Rot, wenn … | Gelb, wenn … |
|---|---|---|
| Fortbestand | Prüfer oder Management nennen wesentliche Unsicherheit; Bestandsgefährdung eingetreten oder an Bedingungen geknüpft; *v2:* Eigenkapital negativ; Jahresverlust > 50 % des Eigenkapitals zu Jahresbeginn | Bestandsgefährdung als mögliches Risiko; Fortführung hängt an Planannahmen; Liquidität < 12 Monate; *v2:* Jahresverlust 25–50 % des Eigenkapitals |
| Finanzierung | Covenant-Bruch, Waiver oder Aussetzung; wesentliche Fälligkeit ≤ 24 Monate ohne gesicherte Refinanzierung; Verschuldungsgrad > 4,0x; negatives EBITDA bei Nettoverschuldung | Verschuldungsgrad 3,0–4,0x; knapper Covenant-Spielraum; Finanzierung hängt an Kapitalmaßnahmen oder Verkäufen; *v2:* Eigenkapitalquote < 15 % (nicht für Finanzdienstleister); operativer Cashflow negativ |
| Abhängigkeiten | ein Kunde ≥ 20 % des Umsatzes; größte Kunden zusammen ≥ 50 %; Wegfall eines Hauptkunden | ein Kunde 10–20 %; Konzentration ausdrücklich als wesentliches Risiko benannt |
| Rechtliches | laufende behördliche Untersuchung; Verfahren laut Bericht wesentlich | konkret benanntes Verfahren; Vorwürfe Dritter |
| Bilanzqualität | eingeschränktes Testat; Korrektur früherer Abschlüsse; wesentliche Kontrollschwäche; Wertminderungen > 10 % des Eigenkapitals | Bereinigungen > 20 % des EBITDA; Key Audit Matter mit Ermessen ≥ 15 % der Bilanzsumme; ungewöhnliche Umsatzrealisierung |

Ergänzend:
- **Ein Fakt ohne bestätigtes Zitat zählt nicht** und wird im Onepager als „nicht gewertet“ markiert. Seit v2 muss das
  Zitat außerdem mindestens 15 Zeichen lang sein; bei Zahlen muss es eine Zahl enthalten (Ziffer oder ausgeschrieben),
  und steht der Wert nicht selbst darin, muss die Anmerkung die Rechnung erklären.
- Liegt eine QoE-Rechnung vor, hat ihr Verschuldungsgrad (Net Debt weit / konservatives EBITDA) Vorrang vor der
  Angabe im Bericht. Auch der Anteil der Bereinigungen am EBITDA wird, wenn nicht direkt genannt, aus der QoE berechnet.
- Bei **Finanzdienstleistern** (Banken, Leasing) gelten die Verschuldungsregeln nicht.
- Onepager und Folien zeigen je Bereich, **welche Regel** die Ampel ausgelöst hat.

Der Vorteil gegenüber einer Ampel aus dem Ermessen des Modells: Jede Ampel ist nachvollziehbar und reproduzierbar,
dieselben Fakten führen immer zur selben Bewertung, und jede Frage wird bei jedem Bericht beantwortet. Bei der
Umstellung hat genau das Fakten zutage gebracht, die vorher übersehen wurden (siehe
[backtest/ergebnisse.md](../backtest/ergebnisse.md)). Regelwerk v2 (mit *v2* markiert) kam nach 22 Backtest-Berichten
dazu und wurde vor der letzten Runde festgeschrieben.

## 6. Quality of Earnings light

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

## 7. Gesamturteil

Eine feste Regel statt Ermessen: ab zwei roten Bereichen **Hohes Risiko**, bei genau einem **Erhöhtes Risiko**,
seit v2 auch bei drei oder mehr gelben Bereichen **Erhöhtes Risiko** (Häufung schwacher Signale),
sonst kein Hinweis auf hohes Risiko.

## 8. Betriebsarten

| Modus | Aufruf | Zweck |
|---|---|---|
| API | ohne Zusatz | Faktenabfrage direkt über die Claude API; vor dem Lauf werden die Kosten geschätzt und bestätigt |
| Export/Import | `--export`, danach `--import` | Ohne API-Zugang: Anfragen werden als Dateien exportiert, in einer Chat-Oberfläche beantwortet und wieder eingelesen. Ab dem Import läuft alles identisch zum API-Weg, inklusive Schema- und Zitatprüfung |
| Stichwort-Baseline | `--demo` | Ohne Sprachmodell: Ampeln nur aus Stichwort-Treffern. Dient als Vergleichsmaßstab |
| Nur Vorfilter | `--ohne-ki` | Zeigt die ausgewählten Seiten und die geschätzten Kosten |

## 9. Validierung

- **Berichte mitten in der Krise** (Leoni 2022, Gerresheimer 2025, BigBear.ai 2024) und ein gesunder
  Vergleich (Nemetschek 2025): prüft, ob vorhandene Warnsignale vollständig und belegt gefunden werden.
- **Ex-ante-Backtest** über 30 Berichte (20 spätere Krisenfälle, 10 Vergleichsunternehmen): prüft, ob Warnsignale schon im Jahr *vor* einer Krise sichtbar sind,
  mit vorab festgelegten Regeln (Regelwerk v2 vor der letzten Runde festgeschrieben). Details: [backtest/ergebnisse.md](../backtest/ergebnisse.md).
- **Net Debt** stimmte in den abgeglichenen Fällen (Leoni 2022, Gerresheimer 2025, Nemetschek 2025, Jungheinrich 2023) mit der Angabe des Unternehmens überein.

## 10. Grenzen

- Outside-in-Screening ersetzt keine Due Diligence. Der Bericht zeigt nur, was das Unternehmen selbst offenlegt.
- Bilanzmanipulation, die im Bericht nicht angelegt ist, kann der Scanner nicht erkennen (siehe Adler, GRENKE im Backtest).
- Für Banken, Versicherungen und Leasinggesellschaften passen die Finanzierungskennzahlen nur eingeschränkt.
- Der Vorfilter arbeitet mit Suchbegriffen; ungewöhnliche Formulierungen können Seiten verfehlen. Der Katalog wurde
  nach jedem Lauf um fehlende Begriffe ergänzt (z. B. BaFin, IAS 8, englische Begriffe für US-Berichte).
