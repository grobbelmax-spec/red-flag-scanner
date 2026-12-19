# Ex-ante-Backtest: Ergebnisse

**Frage:** Findet das Tool Warnsignale schon im Geschäftsbericht des Jahres *vor* einer Krise, ohne bei gesunden Unternehmen anzuschlagen?

**Aufbau:** 8 spätere Krisenfälle aus 8 Branchen, jeweils der letzte Bericht vor der Krise, plus 4 gesunde
Vergleichsunternehmen. Bewertet nach den [vorab festgelegten Regeln](bewertungsregeln.md), die vor der ersten
Analyse committet wurden. Die Firmennamen wurden in den Anfragen durch Platzhalter ersetzt (Fall A–L).

Durchgeführt in zwei Runden mit denselben Regeln: Runde 1 mit 7 Berichten (Fall A–G), Runde 2 mit 5 weiteren (Fall H–L).
Danach wurden alle 12 Berichte **mit dem Regelwerk im Code neu bewertet** (siehe unten): Das Sprachmodell liefert
nur noch belegte Fakten mit Seite und Zitat, die Ampel berechnet der Code. Die Tabelle zeigt diesen aktuellen Stand.

## Ergebnis

![Ampeln aller 12 Berichte](../docs/backtest-matrix.png)

| Unternehmen | Branche | Bericht | Was danach passierte | Rote Bereiche | Gesamturteil | Treffer? |
|---|---|---|---|---|---|---|
| VARTA | Batterien | GB 2022 | 2024 Sanierung nach StaRUG | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | ✅ erkannt |
| LEONI | Autozulieferer | GB 2021 | 2023 Sanierung nach StaRUG, Delisting | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | ✅ erkannt |
| BigBear.ai | KI/Software | 10-K 2023 | 2025 Korrektur genau dieses Abschlusses | Finanzierung, Abhängigkeiten | Hohes Risiko | ✅ erkannt |
| Gigaset | Telekom-Hardware | GB 2022 | 2023 Insolvenz | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Adler Group | Immobilien | GB 2020 | 2021 Leerverkäufer-Vorwürfe, 2022 Testat verweigert | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Gerresheimer | Pharma-Verpackung | GB 2024 | 2025/26 Bilanzierungskrise, Going-Concern-Hinweis | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| BayWa | Agrarhandel/Energie | GB 2023 | 2024 Sanierungsfall, Restrukturierung | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| GRENKE | Leasing (Finanzdienstleister) | GB 2019 | 2020 Leerverkäufer-Vorwürfe, BaFin-Sonderprüfung | keine | Kein Hinweis | ❌ verfehlt |
| GESCO | Industrie-Holding | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Nemetschek | Software | GB 2024 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Jungheinrich | Maschinenbau/Intralogistik | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Bertrandt | Engineering-Dienstleister | GB 2022/23 | – (Vergleichsunternehmen) | Abhängigkeiten | Erhöhtes Risiko | ⚠️ kein Fehlalarm nach Definition, aber ein roter Bereich |

**Kennzahlen**

| | Wert |
|---|---|
| Krisenfälle mit mindestens einem roten Bereich im Vorjahresbericht (= „erkannt“ oder „teilweise“ nach der vorab festgelegten Definition) | **7 von 8** |
| davon mit Gesamturteil „Hohes Risiko“ (2+ rote Bereiche) | **3 von 8** |
| Vergleichsunternehmen mit „Hohes Risiko“ (vorab festgelegte Fehlalarm-Definition) | **0 von 4** |
| Vergleichsunternehmen mit mindestens einem roten Bereich (strengere Lesart) | 1 von 4 (Bertrandt) |
| Stichwort-Baseline ohne Bewertung: Berichte mit rotem Bereich | 12 von 12 (trennt nicht) |

**Kurz:**
- Das Frühsignal kam bei allen 7 Treffern aus der **Finanzierung**: Covenant-Brüche und Waiver (VARTA, Gigaset, Adler),
  Kreditfälligkeiten in unter 24 Monaten ohne gesicherte Anschlussfinanzierung (LEONI, Gerresheimer),
  Schulden bei negativem EBITDA (BigBear.ai), Verschuldungsgrad über 4x (VARTA, LEONI, Adler, BayWa).
- Bei VARTA und LEONI stand bereits ein Hinweis des Abschlussprüfers auf eine wesentliche Unsicherheit zur
  Fortführung im Bericht, dazu Wertminderungen von mehr als 10 % des Eigenkapitals. „Vorab“ heißt dort:
  1 bis 1,5 Jahre vor dem StaRUG-Verfahren.
- **Was das Tool nicht gesehen hat:** Bei Adler, BigBear.ai, Gerresheimer und GRENKE war der spätere Auslöser
  ein Bilanzierungs- oder Governance-Thema. Davon stand im Vorjahresbericht nichts Belegbares; Bilanzqualität
  war dort höchstens gelb. GRENKE ist der einzige komplett verfehlte Fall: Als Leasinggesellschaft greifen die
  Verschuldungsregeln nicht, und das später kritisierte Franchisemodell fällt unter keine der vorab festgelegten Regeln.
- **Bertrandt** (gesund) hat einen roten Bereich: Die zwei größten Kunden stehen für rund 54 % des Umsatzes, der
  größte allein für rund 38 % (S. 72 und 98). Das ist ein echtes Klumpenrisiko, das ein Käufer prüfen würde, obwohl
  der Bericht selbst schreibt, Abhängigkeitsverhältnisse bestünden nicht. Nach der vorab festgelegten Definition
  (Fehlalarm = „Hohes Risiko“) ist es kein Fehlalarm, es zeigt aber: Ein roter Bereich allein ist noch kein Krisensignal.

## Neubewertung mit Regelwerk im Code
In der ersten Fassung hat das Sprachmodell die Ampel selbst vergeben; die Regeln standen nur als Text in der Anfrage.
Jetzt zieht das Modell je Prüfbereich nur noch **Fakten** heraus (z. B. „Covenant-Bruch: ja“, „größter Kunde: 38 %“),
jeweils mit Seite und wörtlichem Zitat. Der Code prüft jedes Zitat auf der genannten Seite und wendet dann die
Regeln aus [bewertungsregeln.md](bewertungsregeln.md) an ([bausteine/regeln.py](../bausteine/regeln.py)). Ein Fakt
ohne bestätigtes Zitat zählt nicht. Die früheren Auslegungen (unten) sind damit fest im Code verankert und für alle
Fälle gleich.

Für die Neubewertung wurden alle Berichte systematisch nach den Zahlen durchsucht, die die Regeln brauchen
(Kundenanteile, Wertminderungen im Verhältnis zum Eigenkapital, Key Audit Matters im Verhältnis zur Bilanzsumme).
Dabei kamen Fakten zum Vorschein, die die erste Bewertung übersehen hatte. Das ist der eigentliche Gewinn:
Eine feste Faktenliste erzwingt, dass jede Frage bei jedem Bericht beantwortet wird.

| Bericht | Vorher | Jetzt | Grund |
|---|---|---|---|
| VARTA GB 2022 | Bilanzqualität gelb | **rot** | Wertminderungen 146 Mio. € ≈ 61 % des Eigenkapitals (S. 189) |
| LEONI GB 2021 | Bilanzqualität gelb | **rot** | Wertminderungen ≈ 15 % des Eigenkapitals (S. 62, 119) |
| BigBear.ai 10-K 2023 | Abhängigkeiten gelb | **rot** | Ein Kunde mit 21 % des Umsatzes (S. 124) → Gesamturteil jetzt „Hohes Risiko“ |
| Bertrandt GB 2022/23 | Abhängigkeiten grün | **rot** | Größter Kunde ≈ 38 %, zwei Kunden ≈ 54 % (S. 72, 98) |
| Jungheinrich GB 2023 | Bilanzqualität grün | gelb | Key Audit Matter Leasingforderungen ≈ 24 % der Bilanzsumme (S. 183) |
| alle übrigen 7 | – | unverändert | |

Die vier Fallstudien außerhalb des Backtests wurden ebenfalls neu bewertet:
Leoni 2022 jetzt 4 statt 3 rote Bereiche (Rechtliches: Untersuchung des Bundeskartellamts),
BigBear.ai 2024 jetzt 3 statt 2 (Finanzierung: Schulden bei negativem EBITDA; Fortbestand grün, weil kein
Prüferhinweis), Gerresheimer 2025 weiter 4 (Abhängigkeiten grün statt gelb, weil keine Kundenanteile genannt sind),
Nemetschek 2025 weiter ohne Rot (Bilanzqualität gelb wegen eines großen Goodwill-Key-Audit-Matters).

## Vergleich: reine Stichwortsuche ohne Bewertung (Demo-Modus)
Die Stichwort-Baseline markierte bei **allen 12** Berichten mehrere Bereiche rot, auch bei allen vier gesunden
Unternehmen. Sie trennt also gar nicht. Der Mehrwert entsteht erst durch die Bewertung der Fundstellen nach festen
Regeln und die Belegpflicht. Alle Ampeln: [ampeln_ki_und_baseline.csv](ampeln_ki_und_baseline.csv)
(Spalte `Modus`: `ki` = Bewertung, `demo` = Stichwort-Baseline).

## Auslegungen während der Analyse (offen gelegt)
Die Regeln deckten nicht jeden Fall ab. Diese Auslegungen kamen in Runde 1 hinzu; seit der Neubewertung sind sie im Code fest umgesetzt:
1. **Negatives EBITDA bei Nettoverschuldung** (BigBear.ai): Verschuldungsgrad nicht berechenbar, gewertet wie > 4,0x.
2. **„Hoher Bilanzanteil“** bei Key Audit Matters: ab 15 % der Bilanzsumme
   (GESCO 8 %, Bertrandt 14,7 % → kein Gelb; Nemetschek 53 %, Gerresheimer 18 %, Jungheinrich 24 % → Gelb).
3. **Rechtliches gelb** nur bei konkret benannten Verfahren, nicht bei Standardsätzen.
4. **Grenzfälle:** In der ersten Fassung wurden z. B. die VARTA-Wertminderungen nur gelb bewertet, weil die Höhe
   nicht belegt war. Mit dem Regelwerk wird die Höhe als Fakt abgefragt und belegt; deshalb jetzt rot.
5. **Finanzdienstleister** (GRENKE, Runde 2): Net Debt/EBITDA ist für Leasinggesellschaften und Banken nicht
   aussagekräftig und wurde nicht angewandt. Die Finanzierung wurde nur nach Covenants, Fälligkeiten und
   Eigenkapitalquote bewertet (im Code: nur Covenants und Fälligkeiten). Diese Auslegung hat den Fall eher gegen einen Treffer verschoben.

## Grenzen
- **Kleine Stichprobe** (12 Berichte, 8 Krisenfälle). Das ist ein Plausibilitätstest, kein statistischer Beweis.
- **Rückschaufehler:** Das Sprachmodell, das die Fakten herauszieht, kennt die Fälle. Seit der Neubewertung vergibt
  es keine Ampeln mehr, sondern beantwortet feste Faktenfragen mit Zitat; Regeln, Platzhalter statt Firmennamen und
  die Zitatprüfung verringern den Einfluss weiter, schließen ihn aber nicht aus. Bei der Neubewertung war außerdem
  das Ergebnis der ersten Runde bekannt.
  Sauberer wäre ein Bewerter ohne Vorwissen, z. B. eine zweite Person oder ein Modell mit älterem Wissensstand.
- **Fallauswahl:** Die Krisenfälle wurden gezielt ausgewählt, und die Ergebnisse von Runde 1 waren bei der Auswahl
  von Runde 2 bekannt. Für eine belastbare Fehlalarmquote bräuchte es deutlich mehr gesunde Unternehmen.
- **Verfügbarkeit:** Der Wirecard-Bericht 2018 war für Runde 2 vorgesehen, ist aber nicht mehr frei abrufbar;
  stattdessen wurde LEONI 2021 aufgenommen.
- Die Geschäftsberichte selbst und die Anfragen mit Seitenauszügen sind aus urheberrechtlichen Gründen nicht im
  Repository enthalten. Folien, Onepager und alle Bewertungen mit Zitaten liegen unter [analysen/backtest/](../analysen/backtest/).
