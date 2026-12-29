# Ex-ante-Backtest: Ergebnisse

**Frage:** Findet das Tool Warnsignale schon im Geschäftsbericht des Jahres *vor* einer Krise, ohne bei gesunden Unternehmen anzuschlagen?

**Aufbau:** 13 spätere Krisenfälle, jeweils der letzte Bericht vor der Krise, plus 9 gesunde Vergleichsunternehmen
(22 Berichte). Bewertet nach den [vorab festgelegten Regeln](bewertungsregeln.md), die vor der ersten Analyse
committet wurden. Die Firmennamen wurden in den Anfragen durch Platzhalter ersetzt (Fall A–L und Q–Z).

Durchgeführt in drei Runden mit denselben Regeln: Runde 1 mit 7 Berichten (Fall A–G), Runde 2 mit 5 weiteren
(Fall H–L). Danach wurden alle 12 Berichte **mit dem Regelwerk im Code neu bewertet** (siehe unten): Das
Sprachmodell liefert nur noch belegte Fakten mit Seite und Zitat, die Ampel berechnet der Code. Runde 3 mit
10 weiteren Berichten (Fall Q–Z, 5 Krisenfälle und 5 Vergleichsunternehmen) lief direkt mit dem Regelwerk.
Die Tabelle zeigt den aktuellen Stand aller 22 Berichte.

## Ergebnis

![Ampeln aller 22 Berichte](../docs/backtest-matrix.png)

| Unternehmen | Branche | Bericht | Was danach passierte | Rote Bereiche | Gesamturteil | Treffer? |
|---|---|---|---|---|---|---|
| VARTA | Batterien | GB 2022 | 2024 Sanierung nach StaRUG | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | ✅ erkannt |
| LEONI | Autozulieferer | GB 2021 | 2023 Sanierung nach StaRUG, Delisting | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | ✅ erkannt |
| SolarWorld | Solar | GB 2016 | 2017 Insolvenz | Fortbestand, Finanzierung, Bilanzqualität, Rechtliches | Hohes Risiko | ✅ erkannt (Runde 3) |
| euromicron | Netzwerktechnik | GB 2018 | 2020 Insolvenz | Fortbestand, Finanzierung | Hohes Risiko | ✅ erkannt (Runde 3) |
| Mynaric | Raumfahrt/Laserkommunikation | GB 2023 | 2025 Sanierung nach StaRUG | Fortbestand, Finanzierung | Hohes Risiko | ✅ erkannt (Runde 3) |
| BigBear.ai | KI/Software | 10-K 2023 | 2025 Korrektur genau dieses Abschlusses | Finanzierung, Abhängigkeiten | Hohes Risiko | ✅ erkannt |
| Gigaset | Telekom-Hardware | GB 2022 | 2023 Insolvenz | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Adler Group | Immobilien | GB 2020 | 2021 Leerverkäufer-Vorwürfe, 2022 Testat verweigert | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Gerresheimer | Pharma-Verpackung | GB 2024 | 2025/26 Bilanzierungskrise, Going-Concern-Hinweis | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| BayWa | Agrarhandel/Energie | GB 2023 | 2024 Sanierungsfall, Restrukturierung | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Nanogate | Oberflächentechnik | GB 2018 | 2020 Schutzschirmverfahren, Insolvenz | keine (2× gelb) | Kein Hinweis | ❌ verfehlt (Runde 3) |
| Senvion | Windkraft | GB 2017 | 2019 Insolvenz | keine (1× gelb) | Kein Hinweis | ❌ verfehlt (Runde 3) |
| GRENKE | Leasing (Finanzdienstleister) | GB 2019 | 2020 Leerverkäufer-Vorwürfe, BaFin-Sonderprüfung | keine | Kein Hinweis | ❌ verfehlt |
| GESCO | Industrie-Holding | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Nemetschek | Software | GB 2024 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Jungheinrich | Maschinenbau/Intralogistik | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Bertrandt | Engineering-Dienstleister | GB 2022/23 | – (Vergleichsunternehmen) | Abhängigkeiten | Erhöhtes Risiko | ⚠️ kein Fehlalarm nach Definition, aber ein roter Bereich |
| Rational | Großküchentechnik | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm (Runde 3) |
| Bechtle | IT-Dienstleister | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm (Runde 3) |
| Fuchs | Schmierstoffe | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm (Runde 3) |
| Stabilus | Industriekomponenten | GB 2023/24 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm (Runde 3) |
| Steico | Baustoffe (Holzfaser) | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm (Runde 3) |

**Kennzahlen**

| | Wert |
|---|---|
| Krisenfälle mit mindestens einem roten Bereich im Vorjahresbericht (= „erkannt“ oder „teilweise“ nach der vorab festgelegten Definition) | **10 von 13** |
| davon mit Gesamturteil „Hohes Risiko“ (2+ rote Bereiche) | **6 von 13** |
| Vergleichsunternehmen mit „Hohes Risiko“ (vorab festgelegte Fehlalarm-Definition) | **0 von 9** |
| Vergleichsunternehmen mit mindestens einem roten Bereich (strengere Lesart) | 1 von 9 (Bertrandt) |
| Stichwort-Baseline ohne Bewertung: Berichte mit rotem Bereich | 22 von 22 (trennt nicht) |

Nur Runde 3 (10 neue Berichte, direkt mit dem Regelwerk): 3 von 5 Krisenfällen „Hohes Risiko“, 2 verfehlt;
0 von 5 Vergleichsunternehmen mit einem roten Bereich.

**Kurz:**
- Das Frühsignal kam bei allen 10 Treffern aus der **Finanzierung**: Covenant-Brüche und Waiver (VARTA, Gigaset,
  Adler, SolarWorld), Kreditfälligkeiten in unter 24 Monaten ohne gesicherte Anschlussfinanzierung (LEONI,
  Gerresheimer, euromicron), Schulden bei negativem EBITDA (BigBear.ai, SolarWorld, Mynaric), Verschuldungsgrad
  über 4x (VARTA, LEONI, Adler, BayWa, euromicron).
- Bei VARTA, LEONI, SolarWorld und Mynaric stand bereits ein Hinweis des Abschlussprüfers auf eine wesentliche
  Unsicherheit zur Fortführung im Bericht. „Vorab“ heißt dort: 1 bis 1,5 Jahre vor Insolvenz oder StaRUG-Verfahren.
- **Was das Tool nicht gesehen hat:** Bei Adler, BigBear.ai, Gerresheimer und GRENKE war der spätere Auslöser
  ein Bilanzierungs- oder Governance-Thema. Davon stand im Vorjahresbericht nichts Belegbares; Bilanzqualität
  war dort höchstens gelb. GRENKE ist komplett verfehlt: Als Leasinggesellschaft greifen die Verschuldungsregeln
  nicht, und das später kritisierte Franchisemodell fällt unter keine der vorab festgelegten Regeln.
- **Nanogate und Senvion** (Runde 3) sind verfehlt, obwohl die Krise nur ein bis zwei Jahre später kam. Beide
  Berichte zeigen die Schwächen nur gelb: Nanogate hatte einen Verschuldungsgrad von 3,8x (Schwelle für Rot: 4,0x)
  und einen Kunden mit rund 12 % des Umsatzes; Senvion hatte 2017 gerade refinanziert (Anleihe bis 2022), aber
  Reorganisationskosten von rund 36 % des bereinigten EBITDA. Die Regeln erkennen eine Krise, die sich in der
  Bilanz schon zeigt, nicht eine, die erst danach operativ entsteht.
- **Bertrandt** (gesund) hat einen roten Bereich: Die zwei größten Kunden stehen für rund 54 % des Umsatzes, der
  größte allein für rund 38 % (S. 72 und 98). Das ist ein echtes Klumpenrisiko, das ein Käufer prüfen würde, obwohl
  der Bericht selbst schreibt, Abhängigkeitsverhältnisse bestünden nicht. Nach der vorab festgelegten Definition
  (Fehlalarm = „Hohes Risiko“) ist es kein Fehlalarm, es zeigt aber: Ein roter Bereich allein ist noch kein Krisensignal.
- Die fünf neuen Vergleichsunternehmen haben keinen roten Bereich. Gelb entstand nur durch große Key Audit Matters
  zum Firmenwert (Bechtle 19 %, Stabilus 28 % der Bilanzsumme) und bei Stabilus durch einen Kunden mit rund 10 %.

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
Die Stichwort-Baseline markierte bei **allen 22** Berichten mehrere Bereiche rot, auch bei allen neun gesunden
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

In Runde 3 kamen diese Auslegungen dazu (die Regeln selbst blieben unverändert):

6. **Prüferhinweis im alten Format** (SolarWorld GB 2016): Vor der Reform des Bestätigungsvermerks stand der
   Going-Concern-Hinweis als Zusatz („Ohne diese Beurteilung einzuschränken, weisen wir auf … hin“, bestandsgefährdende
   Folgen möglich). Er wurde als Prüferhinweis auf eine wesentliche Unsicherheit gewertet. Ohne diese Auslegung
   bliebe SolarWorld bei „Hohes Risiko“ (drei weitere rote Bereiche).
7. **Fortbestand an Bedingungen geknüpft** (euromicron GB 2018): Der Vorstand sieht den Fortbestand „aufgrund dieser
   verschiedenen … Optionen“ zur Tilgung von 25 Mio. € (Kapitalmarkt, Verkäufe, Refinanzierung) als gegeben an
   (S. 69). Das wurde als „an Bedingungen geknüpft“ gewertet, also rot. Ohne diese Auslegung hätte euromicron nur einen
   roten Bereich (Finanzierung) und wäre „teilweise“ erkannt.
8. **EBITDA nicht berichtet** (Mynaric GB 2023): Das negative EBITDA wurde aus Betriebsverlust (79,2 Mio. €) und
   Abschreibungen (11,6 Mio. €) abgeleitet. Schon der Betriebsverlust allein übersteigt jede denkbare Abschreibung,
   das Ergebnis hängt also nicht an der Rechnung.
9. **Kundenanteil „rund 10 %“** (Stabilus) zählt als 10–20 % und damit gelb; „mehr als 10 %“ ohne genaue Zahl
   (euromicron) zählt nicht, weil die Regel eine Zahl braucht.

## Grenzen
- **Kleine Stichprobe** (22 Berichte, 13 Krisenfälle, 9 Vergleichsunternehmen). Das ist ein Plausibilitätstest,
  kein statistischer Beweis.
- **Rückschaufehler:** Das Sprachmodell, das die Fakten herauszieht, kennt die Fälle. Seit der Neubewertung vergibt
  es keine Ampeln mehr, sondern beantwortet feste Faktenfragen mit Zitat; Regeln, Platzhalter statt Firmennamen und
  die Zitatprüfung verringern den Einfluss weiter, schließen ihn aber nicht aus. Bei der Neubewertung war außerdem
  das Ergebnis der ersten Runde bekannt.
  Sauberer wäre ein Bewerter ohne Vorwissen, z. B. eine zweite Person oder ein Modell mit älterem Wissensstand.
- **Fallauswahl:** Die Krisenfälle wurden gezielt ausgewählt, und die Ergebnisse früherer Runden waren bei der Auswahl
  der nächsten bekannt. In Runde 3 entschied vor allem die Verfügbarkeit der alten Berichte im Archiv. Für eine
  belastbare Fehlalarmquote bräuchte es deutlich mehr gesunde Unternehmen.
- **Kurzer Beobachtungszeitraum bei Vergleichsfirmen:** Die meisten Vergleichsberichte sind von 2023/24. „Gesund“
  heißt nur: bis heute keine Krise bekannt.
- **Stabilus:** Geplant war der Bericht 2022/23, geladen und ausgewertet wurde der Bericht 2023/24
  (Geschäftsjahr bis 30.09.2024). Er bleibt als Vergleichsunternehmen in der Stichprobe.
- **Verfügbarkeit:** Der Wirecard-Bericht 2018 war für Runde 2 vorgesehen, ist aber nicht mehr frei abrufbar;
  stattdessen wurde LEONI 2021 aufgenommen.
- Die Geschäftsberichte selbst und die Anfragen mit Seitenauszügen sind aus urheberrechtlichen Gründen nicht im
  Repository enthalten. Folien, Onepager und alle Bewertungen mit Zitaten liegen unter [analysen/backtest/](../analysen/backtest/).
