# Red-Flag-Scanner für Geschäftsberichte

[![Tests](https://github.com/grobbelmax-spec/red-flag-scanner/actions/workflows/tests.yml/badge.svg)](https://github.com/grobbelmax-spec/red-flag-scanner/actions/workflows/tests.yml)

**KI-gestütztes Outside-in-Screening auf Due-Diligence-Warnsignale.** Der Scanner liest einen Geschäftsbericht,
prüft ihn nach einem festen Prüfkatalog (Fortbestand, Finanzierung/Covenants, Abhängigkeiten, Rechtliches,
Bilanzqualität) und erstellt einen Foliensatz im Stil eines Red-Flag-Reports. Jeder Fund ist mit Seitenzahl und
wörtlichem Zitat belegt, und der Code prüft automatisch, ob das Zitat wirklich auf dieser Seite steht.
Dazu kommt ein *Quality of Earnings light*: bereinigtes EBITDA und Net Debt, bei dem das Sprachmodell nur belegte
Zahlen liefert und der Code rechnet.

Gedacht für die frühe Phase eines Deals, **vor** dem Datenraum. Es ersetzt keine Due Diligence.

> **English summary:** An LLM-assisted screening tool that reads annual reports and flags due-diligence red flags
> (going concern, covenants, concentration, litigation, accounting quality). Every finding is backed by a page
> reference and a verbatim quote that the code verifies. In an ex-ante backtest with pre-registered rules, the
> prior-year report showed at least one red flag in 7 of 8 later crisis cases and in none of 4 healthy controls.

## Ergebnis auf einen Blick

![Ex-ante-Backtest: Ampeln je Bericht](docs/backtest-matrix.png)

| | |
|---|---|
| Spätere Krisenfälle mit rotem Bereich **im Bericht des Vorjahres** | **7 von 8** |
| Gesunde Vergleichsunternehmen mit rotem Bereich | **0 von 4** |
| Reine Stichwortsuche ohne Bewertung (Vergleichsmaßstab) | 12 von 12 rot, trennt nicht |
| Belegzitate, die der Code auf der genannten Seite bestätigt hat | alle (Abweichungen werden markiert) |

Das Frühsignal kam fast immer aus der **Finanzierung**: Covenant-Brüche, Waiver, kurzfristige Fälligkeiten ohne
Anschlussfinanzierung, Verschuldungsgrad über 4x. Spätere **Bilanzierungsskandale** (Adler, GRENKE) waren im
Vorjahresbericht dagegen nicht erkennbar. Methode, Auslegungen und Grenzen:
[backtest/ergebnisse.md](backtest/ergebnisse.md).

## Was der Scanner liefert

Je Unternehmen einen Foliensatz (PowerPoint und PDF) und einen Onepager:
Executive Summary, Red-Flag-Übersicht, eine Folie je auffälligem Bereich, Quality of Earnings mit Überleitung,
priorisierte Fragen an das Management und ein Anhang mit allen Belegstellen.

| Executive Summary | Red-Flag-Übersicht | Quality of Earnings |
|---|---|---|
| ![Executive Summary](docs/folie-summary.png) | ![Red-Flag-Übersicht](docs/folie-uebersicht.png) | ![Quality of Earnings light](docs/folie-qoe.png) |

*Beispiel: Leoni AG, Geschäftsbericht 2022.*

## Fallstudien: Berichte mitten in der Krise

| Bericht | Lage | Rote Bereiche | Was der Scanner belegt | Ergebnisse |
|---|---|:---:|---|---|
| **Leoni AG 2022** (Autozulieferer) | 2023 StaRUG-Sanierung | 3 von 5 | Prüferhinweis zur Fortführung, geplatzter Verkauf als Refinanzierungsbaustein, 603 Mio. € Wertminderungen; Net Debt 1.384,9 Mio. € wie vom Unternehmen ausgewiesen | [Folien](analysen/Leoni_AG_2022/Folien_Leoni_AG_2022.pdf) · [Onepager](analysen/Leoni_AG_2022/Onepager_Leoni_AG_2022.md) |
| **Gerresheimer AG 2025** (Pharma-Verpackung, damals MDAX) | Bilanzierungskrise, BaFin-Prüfung | 4 von 5 | Prüferhinweis zur Fortführung, ausgesetzte Covenants, zu früh erfasste Bill-and-Hold-Umsätze (IAS 8); Verschuldungsgrad konservativ 6,7x statt 4,95x | [Folien](analysen/Gerresheimer_AG_2025/Folien_Gerresheimer_AG_2025.pdf) · [Onepager](analysen/Gerresheimer_AG_2025/Onepager_Gerresheimer_AG_2025.md) |
| **BigBear.ai 2024** (KI/Software, 10-K, englisch) | Restatement, hohe Verluste | 2 von 5 | Korrektur früherer Abschlüsse, Schwächen im Kontrollsystem, 4 Kunden mit 52 % des Umsatzes; Adjusted EBITDA exakt nachgerechnet (−2,4 Mio. USD), konservativ −36,6 Mio. USD | [Folien](analysen/BigBear.ai_Holdings_2024/Folien_BigBear.ai_Holdings_2024.pdf) · [Onepager](analysen/BigBear.ai_Holdings_2024/Onepager_BigBear.ai_Holdings_2024.md) |
| **Nemetschek SE 2025** (Software, MDAX) | gesund (Gegenprobe) | 0 von 5 | Keine Warnsignale; Net Debt 107,5 Mio. € wie ausgewiesen, Verschuldungsgrad 0,3x | [Folien](analysen/Nemetschek_SE_2025/Folien_Nemetschek_SE_2025.pdf) · [Onepager](analysen/Nemetschek_SE_2025/Onepager_Nemetschek_SE_2025.md) |

Die 12 Backtest-Analysen mit Folien, Onepagern und allen Bewertungen liegen unter [analysen/backtest/](analysen/backtest/).

## Methodik in Kürze

1. **Vorfilter:** Je Prüfbereich werden aus 150–350 Seiten die relevantesten ausgewählt (Suchbegriffe aus dem Prüfkatalog).
2. **Bewertung:** Ein Sprachmodell bewertet diese Seiten nach festen Regeln und antwortet in einem strengen JSON-Schema.
3. **Zitatprüfung:** Der Code prüft jedes Zitat wörtlich gegen die Seite. Erfundene Belege fallen auf.
4. **Quality of Earnings light:** Das Modell liefert nur belegte Zahlen, Bereinigungen und Net Debt rechnet der Code.
5. **Gesamturteil:** feste Regel, ab zwei roten Bereichen „Hohes Risiko“.

Ausführlich: [docs/methodik.md](docs/methodik.md). Die Regeln des Backtests wurden vor der ersten Analyse
festgelegt und committet: [backtest/bewertungsregeln.md](backtest/bewertungsregeln.md).

## Aufbau

| Datei | Aufgabe |
|---|---|
| `scanner.py` | Einstiegspunkt, steuert den Ablauf |
| `pruefkatalog.yaml` | Prüfbereiche, Suchbegriffe und Bewertungsregeln (austauschbar) |
| `bausteine/pdf_lesen.py` | Text je Seite aus PDF oder Textdatei |
| `bausteine/vorfilter.py` | Seitenauswahl je Prüfbereich |
| `bausteine/ki_analyse.py` | Bewertung über die Claude API, Antwortschema, Zitatprüfung |
| `bausteine/abo_modus.py` | Export/Import-Modus ohne API, inklusive Schemaprüfung |
| `bausteine/qoe.py` | Quality of Earnings light |
| `bausteine/demo.py` | Stichwort-Baseline ohne Sprachmodell |
| `bausteine/kosten.py` | Kostenschätzung vor jedem API-Lauf |
| `bausteine/bericht.py`, `bausteine/folien.py` | Onepager, Sammeltabelle und Foliensatz |
| `bausteine/auswertung.py`, `auswerten.py` | Abgleich mit manueller Prüfung und Backtest |
| `tests/` | Tests für Zitatprüfung, QoE-Rechnung, Gesamturteil, Vorfilter und Schemaprüfung |

## Installation

Python 3.10 oder neuer.

```bash
git clone https://github.com/grobbelmax-spec/red-flag-scanner.git
cd red-flag-scanner
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Für den API-Modus wird ein Zugang zur Claude API benötigt (`ant auth login` oder `ANTHROPIC_API_KEY`).
Stichwort-Baseline und Export/Import-Modus laufen ohne API.

## Nutzung

Geschäftsbericht als PDF in den Ordner `berichte/` legen.

```bash
# Ohne Sprachmodell: Stichwort-Baseline, kompletter Durchlauf bis zum Foliensatz
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --demo

# API-Modus (schätzt vorher die Kosten und fragt nach)
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe

# Export/Import-Modus ohne API
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe --export
#   Anfragen in arbeit/Beispiel_AG_2025/anfragen/ beantworten, Antworten als JSON nach antworten/
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe --import

# Auswertung gegen manuelle Prüfung und Backtest-Liste (Vorlagen in vorlagen/)
python3 auswerten.py
```

Ein fiktives Beispiel zum Ausprobieren liegt in `beispiele/`.

## Tests

```bash
pip install pytest
pytest
```

## Grenzen

- Outside-in-Screening: Der Scanner sieht nur, was das Unternehmen selbst veröffentlicht.
- Kleine Validierungsstichprobe (12 Berichte im Backtest); ein Plausibilitätstest, kein statistischer Beweis.
- Der Bewerter kannte die Backtest-Fälle. Vorab festgelegte Regeln, Platzhalter statt Firmennamen und die
  Zitatpflicht verringern den Rückschaufehler, schließen ihn aber nicht aus.
- Für Finanzdienstleister passen die Finanzierungskennzahlen nur eingeschränkt.

## Weiterentwicklung

- Unabhängige Bewertung des Backtests (zweite Person oder Modell ohne Vorwissen) und mehr Vergleichsunternehmen
- Zusätzlicher Prüfbereich für Governance-Signale (Related Parties, Prüferwechsel, Leerverkäufer-Berichte)
- Vergleich über mehrere Jahre desselben Unternehmens (Trend statt Momentaufnahme)
- Einfache Weboberfläche zum Hochladen eines Berichts

## Hinweise

Projektidee, fachliche Ausrichtung und Validierungsdesign: Max Grobbel. Code, Prüfkatalog und Bewertungsregeln sind mit KI-Unterstützung (Claude) entstanden; die Bewertung der Berichte erfolgte durch ein Sprachmodell im Export/Import-Modus und wird durch die automatische Zitatprüfung abgesichert.
Die Geschäftsberichte selbst und Anfragen mit Seitenauszügen sind aus urheberrechtlichen Gründen nicht enthalten.
Alle Analysen beruhen ausschließlich auf öffentlich verfügbaren Geschäftsberichten und stellen keine Anlageempfehlung dar.

Lizenz: [MIT](LICENSE)
