# Red-Flag-Scanner für Geschäftsberichte

**KI-gestütztes Outside-in-Screening auf Due-Diligence-Warnsignale.** Das Tool liest einen Geschäftsbericht,
prüft ihn nach einem festen Prüfkatalog (Going Concern, Finanzierung/Covenants, Abhängigkeiten, Rechtsrisiken,
Bilanzqualität) und erstellt einen Foliensatz im Stil eines DD-Berichts. Jeder Fund ist mit Seitenzahl und
wörtlichem Zitat belegt, und der Code prüft automatisch, ob das Zitat wirklich auf der Seite steht.
Dazu kommt ein „Quality of Earnings light“ (bereinigtes EBITDA, Net Debt inkl. schuldenähnlicher Posten),
bei dem die KI nur Zahlen mit Beleg liefert und der Code rechnet.

Screening vor dem Datenraum, **kein Ersatz für eine Due Diligence**.

## Beispiel: Leoni AG, Geschäftsbericht 2022

Leoni geriet 2023 in eine Restrukturierung nach StaRUG, die Aktionäre gingen leer aus. Der Scanner zeigt im Bericht 2022:

- **3 von 5 Prüfbereichen rot:** Fortbestand, Finanzierung, Bilanzqualität
- Erkannt: Hinweis des Abschlussprüfers auf wesentliche Unsicherheit zur Fortführung, gescheiterte Refinanzierung
  durch den geplatzten Verkauf der Kabelsparte, 603 Mio. € Wertminderungen
- **Net Debt (eng) 1.384,9 Mio. €**, deckungsgleich mit Leonis eigener Angabe; weit (inkl. Factoring) 1.850,9 Mio. €
- Ehrlich: Abhängigkeiten nur gelb ohne Zahlen; ein Zitat mit falscher Seitenangabe wurde von der Zitatprüfung markiert

Ergebnisse: [Foliensatz (PDF)](analysen/Leoni_AG_2022/Folien_Leoni_AG_2022.pdf) ·
[PowerPoint](analysen/Leoni_AG_2022/Folien_Leoni_AG_2022.pptx) ·
[Onepager](analysen/Leoni_AG_2022/Onepager_Leoni_AG_2022.md)

![Executive Summary](docs/folie-summary.png)
![Red-Flag-Übersicht](docs/folie-uebersicht.png)
![Quality of Earnings light](docs/folie-qoe.png)

## Beispiel: Gerresheimer AG, Geschäftsbericht 2025

Damaliger MDAX-Konzern mit Bilanzierungskrise. Ergebnis des Scanners:

- **4 von 5 Prüfbereichen rot:** Fortbestand, Finanzierung, Rechtliches (BaFin), Bilanzqualität
- Erkannt: Hinweis des Abschlussprüfers auf wesentliche Unsicherheit zur Fortführung, Abhängigkeit vom Verkauf der
  US-Tochter Centor, Verschuldungsgrad 4,95x mit ausgesetzten Covenants, zu früh erfasste Bill-and-Hold-Umsätze
  (IAS-8-Korrektur), BaFin-Prüfung und Außerkraftsetzung interner Kontrollen
- **Net Debt (eng) 2.012,9 Mio. €**, deckungsgleich mit der Angabe des Unternehmens. Konservativ (Sonderaufwendungen
  nicht herausgerechnet, inkl. Pensionen) ergibt sich ein Verschuldungsgrad von 6,7x statt 4,95x
- Alle 28 Belegzitate (23 Funde, 5 QoE-Zahlen) automatisch auf der genannten Seite bestätigt
- Gelernt: Der Vorfilter fand die BaFin- und IAS-8-Seiten zunächst nicht; der Prüfkatalog wurde um diese Begriffe ergänzt

Ergebnisse: [Foliensatz (PDF)](analysen/Gerresheimer_AG_2025/Folien_Gerresheimer_AG_2025.pdf) ·
[PowerPoint](analysen/Gerresheimer_AG_2025/Folien_Gerresheimer_AG_2025.pptx) ·
[Onepager](analysen/Gerresheimer_AG_2025/Onepager_Gerresheimer_AG_2025.md)

## Beispiel: BigBear.ai Holdings, Jahresbericht 2024 (10-K, englisch)

Börsennotiertes US-KI-Unternehmen. Test, ob das Tool auch englische US-Berichte verarbeitet:

- **2 von 5 Prüfbereichen rot:** Abhängigkeiten, Bilanzqualität; Fortbestand und Finanzierung gelb, Rechtliches grün
- Erkannt: Restatement der Abschlüsse 2022/2023 (Wandlungsrecht der Anleihe 2026 falsch bilanziert), nicht wirksame
  interne Kontrollen, 85 Mio. USD Goodwill-Abschreibung, vier Kunden mit zusammen 52 % des Umsatzes
- **QoE:** Das Tool rechnet mit allen Bereinigungen genau das Adjusted EBITDA des Unternehmens nach (−2,4 Mio. USD).
  Ohne aktienbasierte Vergütung und wiederkehrende „Einmalposten“ bleibt es bei **−36,6 Mio. USD**
- Kein Going-Concern-Hinweis: Das Tool zeigt hier bewusst nicht rot
- Gelernt: Englische Suchbegriffe ergänzt (material weakness, restatement, substantial doubt, concentration u. a.)

Ergebnisse: [Foliensatz (PDF)](analysen/BigBear.ai_Holdings_2024/Folien_BigBear.ai_Holdings_2024.pdf) ·
[PowerPoint](analysen/BigBear.ai_Holdings_2024/Folien_BigBear.ai_Holdings_2024.pptx) ·
[Onepager](analysen/BigBear.ai_Holdings_2024/Onepager_BigBear.ai_Holdings_2024.md)

## Gegenprobe: Nemetschek SE, Geschäftsbericht 2025

Gesunder MDAX-Konzern als Kontrollfall. Ein brauchbares Screening darf hier nicht anschlagen:

- **0 von 5 Prüfbereichen rot, alle grün:** kein Prüferhinweis, keine Bilanzkorrekturen, kein Kunde mit wesentlichem Umsatzanteil
- Net Debt 107,5 Mio. € (deckungsgleich mit der Unternehmensangabe), Verschuldungsgrad 0,3x
- Einziger Beobachtungspunkt: geringer Puffer im Goodwill-Test des Segments Manage (59,7 Mio. €)

Ergebnisse: [Foliensatz (PDF)](analysen/Nemetschek_SE_2025/Folien_Nemetschek_SE_2025.pdf) ·
[PowerPoint](analysen/Nemetschek_SE_2025/Folien_Nemetschek_SE_2025.pptx) ·
[Onepager](analysen/Nemetschek_SE_2025/Onepager_Nemetschek_SE_2025.md)

## Validierung

### 1. Ex-ante-Backtest: Warnsignale ein Jahr vor der Krise
Bericht aus dem Jahr **vor** der Krise, bewertet nach [vorab festgelegten und committeten Regeln](backtest/bewertungsregeln.md),
Firmennamen in den Anfragen anonymisiert. Details, Auslegungen und Grenzen: [backtest/ergebnisse.md](backtest/ergebnisse.md).

| Unternehmen | Bericht | Was danach passierte | Rote Bereiche | Gesamturteil |
|---|---|---|---|---|
| VARTA (Batterien) | GB 2022 | 2024 StaRUG-Sanierung | Fortbestand, Finanzierung | Hohes Risiko |
| Gigaset (Telekom-Hardware) | GB 2022 | 2023 Insolvenz | Finanzierung | Erhöhtes Risiko |
| Adler Group (Immobilien) | GB 2020 | 2022 Testat verweigert | Finanzierung | Erhöhtes Risiko |
| BigBear.ai (KI/Software) | 10-K 2023 | 2025 Korrektur dieses Abschlusses | Finanzierung | Erhöhtes Risiko |
| Gerresheimer (Pharma-Verpackung) | GB 2024 | 2025/26 Bilanzierungskrise | Finanzierung | Erhöhtes Risiko |
| GESCO (Vergleichsfirma) | GB 2023 | – | keine | Kein Hinweis |
| Nemetschek (Vergleichsfirma) | GB 2024 | – | keine | Kein Hinweis |

**Ergebnis:** In allen 5 Krisenfällen stand im Vorjahresbericht mindestens ein rotes Warnsignal, bei keiner Vergleichsfirma.
Das Frühsignal kam fast immer aus der Finanzierung (Covenant-Brüche, Waiver, kurzfristige Fälligkeiten).
Die späteren Bilanzierungsprobleme bei Adler, BigBear.ai und Gerresheimer waren im Vorjahresbericht dagegen *nicht* erkennbar.
Eine reine Stichwortsuche ohne KI markierte alle 7 Berichte rot und trennt damit gar nicht.
Grenzen: kleine Stichprobe, und der Bewerter kennt die Fälle (Rückschaufehler nur verringert, nicht ausgeschlossen).
Folien und Belege: [analysen/backtest/](analysen/backtest/).

### 2. Berichte mitten in der Krise
| Bericht | Lage | Rote Bereiche | Gesamturteil |
|---|---|---:|---|
| Leoni AG 2022 | Restrukturierung (StaRUG) 2023 | 3 von 5 | Hohes Risiko |
| Gerresheimer AG 2025 | Bilanzierungskrise, BaFin-Prüfung | 4 von 5 | Hohes Risiko |
| BigBear.ai 2024 | Restatement, hohe Verluste | 2 von 5 | Hohes Risiko |
| Nemetschek SE 2025 | gesund | 0 von 5 | Keine wesentlichen Red Flags |

## Entstehung

Fachliches Konzept, Prüfkatalog und Validierung: Max Grobbel. Der Code ist mit KI-Unterstützung (Claude) entstanden.
Die Geschäftsberichte selbst sind nicht im Repository enthalten.

## So funktioniert es

| Schritt | Datei | Was passiert |
|---|---|---|
| 1 | `bausteine/pdf_lesen.py` | Text jeder Seite aus dem PDF ziehen |
| 2 | `bausteine/vorfilter.py` | Pro Kategorie die Seiten mit den meisten Suchbegriffen finden |
| – | `bausteine/kosten.py` | Kosten vor dem Lauf schätzen, danach tatsächliche Kosten zählen |
| 3 | `bausteine/ki_analyse.py` | Claude bewertet die Seiten nach dem Prüfkatalog; der Code prüft danach, ob jedes Zitat wirklich auf der Seite steht |
| 3 (Abo) | `bausteine/abo_modus.py` | Ohne API: Anfragen als Dateien exportieren, Claude antwortet im Chat, Antworten werden geprüft und eingelesen |
| 3a | `bausteine/qoe.py` | Quality of Earnings light: KI sucht EBITDA, Bereinigungen und Schuldenposten mit Beleg, **der Code rechnet** |
| 3b | `bausteine/demo.py` | Ohne KI: Stichwort-Baseline (zum Ausprobieren und als Vergleichsmaßstab) |
| 4 | `bausteine/bericht.py` | Onepager (`ergebnisse/<Firma>_<Jahr>.md`) und Sammeltabelle (`ergebnisse/uebersicht.csv`) |
| 5 | `bausteine/auswertung.py` | Trefferquote gegen deine Prüfung von Hand und Backtest |

Was geprüft wird, steht in **`pruefkatalog.yaml`**. Für ein anderes Thema eine Kopie anlegen
und mit `--katalog` aufrufen; der Code bleibt gleich.

## Einrichten (einmalig, Mac-Terminal)

```bash
cd Pfad/zu/red-flag-scanner
python3 -m venv .venv            # eigene Python-Umgebung anlegen
source .venv/bin/activate        # aktivieren (bei jedem neuen Terminal wiederholen)
pip install -r requirements.txt  # benötigte Pakete installieren
```

Erst für Läufe über die API nötig (der Abo-Modus braucht das nicht): Konto in der Claude Console (getrennt von claude.ai, Abrechnung nach Verbrauch).
Dann `ant auth login` (Anmeldung im Browser) oder einen API-Key setzen: `export ANTHROPIC_API_KEY="..."`

## Benutzen

Geschäftsberichte als PDF (oder bereits extrahierten Text als .txt, Seiten werden an der Kopfzeile mit Seitenzahl erkannt) in den Ordner `berichte/` legen.

```bash
# Kostenlos: Vorfilter + geschätzte Kosten
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --ohne-ki

# Kostenlos: kompletter Durchlauf mit Stichwort-Baseline statt KI
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --demo

# Abo-Modus (Standard für private Nutzung, keine API-Kosten)
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe --export
#   -> Claude bearbeitet arbeit/Beispiel_AG_2025/anfragen/*.md und legt antworten/*.json ab
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe --import

# Über die API (fragt vorher nach, kostet Geld; erst für die Demo am Ende)
python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe

# Auswertung: Trefferquote und Backtest (kostenlos)
python3 auswerten.py
```

Für die Auswertung die Vorlagen aus `vorlagen/` in den Hauptordner kopieren und ausfüllen:
- `pruefung_von_hand.csv`: deine eigene Ampel je Firma, Jahr und Kategorie
- `backtest.csv`: welche Firmen später in Schieflage gerieten (`ja`/`nein`)

Die Auswertung zeigt KI und Stichwort-Baseline nebeneinander, also ob die KI wirklich mehr bringt.

`beispiele/` enthält ein fiktives Test-PDF, die Anfragen und Antworten aus dem Abo-Modus
(`beispiele/arbeit/`) und die daraus erzeugten Onepager (mit Bewertung und als Demo ohne KI).

## Abo-Modus: so läuft es im Chat

1. Max gibt Claude im Projekt einen Geschäftsbericht (PDF).
2. Claude führt `--export` aus, liest jede Anfrage-Datei und schreibt die Antwort als JSON
   nach den Regeln und dem Format in der Anfrage. Zitate wörtlich von der genannten Seite.
3. Claude führt `--import` aus. Das Programm prüft Format und Zitate, rechnet QoE
   und schreibt Onepager und Tabelle. Falsches Format bricht mit einer klaren Fehlermeldung ab.

## Stand / nächste Schritte

- [x] PDF lesen, Vorfilter, KI-Analyse mit Zitatprüfung, Onepager + Tabelle
- [x] Kostenschätzung und Kostenabfrage vor jedem KI-Lauf
- [x] Demo-Modus / Stichwort-Baseline
- [x] Quality of Earnings light (bereinigtes EBITDA, Net Debt eng/weit, Verschuldungsgrad)
- [x] Auswertung: Abgleich mit Prüfung von Hand, Backtest
- [x] Abo-Modus (Export/Import), mit Test-PDF komplett durchgespielt
- [x] Erster echter Lauf: Leoni AG 2022 (`analysen/Leoni_AG_2022/`)
- [ ] Weitere Berichte, Suchbegriffe und Prüfpunkte schärfen (Kategorie Abhängigkeiten: „abhängig“ trifft auch „Abhängigkeitsbericht“)
- [ ] Prüfung von Hand an 5 Berichten, Backtest mit ca. 10 Firmen
- [ ] Zum Schluss: Demo über die API
- [ ] Optional: einfache Oberfläche (Streamlit)

## Foliensatz

Jeder Lauf (Demo, Abo-Modus oder API) erzeugt neben dem Onepager eine PowerPoint-Datei im Stil eines Due-Diligence-Berichts: Titel, Executive Summary, Vorgehen, Red-Flag-Übersicht, eine Folie je roter oder gelber Kategorie, Quality of Earnings (Überleitungen als Wasserfall), Empfehlung mit priorisierten Managementfragen und Anhang mit allen Belegstellen. Code: `bausteine/folien.py`. Das Gesamturteil folgt einer festen Regel (ab 2 roten Kategorien „Hohes Risiko“). Beispiel: `analysen/Leoni_AG_2022/Folien_Leoni_AG_2022.pptx`.
