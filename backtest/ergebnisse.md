# Ex-ante-Backtest: Ergebnisse

**Frage:** Findet das Tool Warnsignale schon im Geschäftsbericht des Jahres *vor* einer Krise, ohne bei gesunden Unternehmen anzuschlagen?

**Aufbau:** 20 spätere Krisenfälle, jeweils der letzte Bericht vor der Krise, plus 10 gesunde Vergleichsunternehmen
(30 Berichte). Bewertet nach [festen Regeln](bewertungsregeln.md), die jeweils vor der Analyse committet wurden.

Durchgeführt in vier Runden: Runde 1 und 2 mit 12 Berichten (Fall A–L), danach Umstellung auf das Regelwerk im
Code (das Sprachmodell liefert nur noch belegte Fakten mit Seite und Zitat, die Ampel berechnet der Code), Runde 3
mit 10 weiteren Berichten (Fall Q–Z). Nach Runde 3 wurden die Fehltreffer analysiert und das **Regelwerk v2**
geschrieben (neue Kennzahlen zu Eigenkapital und Cashflow, Häufungsregel, strengere Belegprüfung). v2 wurde vor
Runde 4 committet; Runde 4 umfasst 9 frische Berichte (7 Krisenfälle, 2 Vergleichsunternehmen). Die Tabelle zeigt
alle 30 Berichte mit Regelwerk v2.

## Ergebnis

![Ampeln aller 30 Berichte](../docs/backtest-matrix.png)

| Unternehmen | Branche | Bericht | Was danach passierte | Rote Bereiche (v2) | Gesamturteil v2 | v1 | Treffer? |
|---|---|---|---|---|---|---|---|
| VARTA | Batterien | GB 2022 | 2024 Sanierung nach StaRUG | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | Hohes | ✅ erkannt |
| LEONI | Autozulieferer | GB 2021 | 2023 Sanierung nach StaRUG, Delisting | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | Hohes | ✅ erkannt |
| SolarWorld | Solar | GB 2016 | 2017 Insolvenz | Fortbestand, Finanzierung, Bilanzqualität, Rechtliches | Hohes Risiko | Hohes | ✅ erkannt |
| euromicron | Netzwerktechnik | GB 2018 | 2020 Insolvenz | Fortbestand, Finanzierung | Hohes Risiko | Hohes | ✅ erkannt |
| Mynaric | Laserkommunikation | GB 2023 | 2025 Sanierung nach StaRUG | Fortbestand, Finanzierung | Hohes Risiko | Hohes | ✅ erkannt |
| BigBear.ai | KI/Software | 10-K 2023 | 2025 Korrektur genau dieses Abschlusses | Fortbestand, Finanzierung, Abhängigkeiten | Hohes Risiko | Hohes | ✅ erkannt |
| Praktiker | Baumärkte | GB 2012 | 2013 Insolvenz | Fortbestand, Finanzierung | Hohes Risiko | Hohes | ✅ erkannt (Runde 4) |
| Loewe | Unterhaltungselektronik | GB 2012 | 2013 Schutzschirm, dann Insolvenz | Fortbestand, Finanzierung | Hohes Risiko | Hohes | ✅ erkannt (Runde 4) |
| Centrosolar | Solar | GB 2012 | 2013 Schutzschirmverfahren | Fortbestand, Finanzierung, Bilanzqualität | Hohes Risiko | Hohes | ✅ erkannt (Runde 4) |
| Vapiano | Systemgastronomie | GB 2018 | 2020 Insolvenz | Fortbestand, Finanzierung | Hohes Risiko | Erhöhtes | ✅ erkannt (Runde 4, erst durch v2) |
| PAION | Pharma | GB 2021 | 2023 Insolvenz | Fortbestand, Finanzierung | Hohes Risiko | Erhöhtes | ✅ erkannt (Runde 4, erst durch v2) |
| Gigaset | Telekom-Hardware | GB 2022 | 2023 Insolvenz | Finanzierung | Erhöhtes Risiko | Erhöhtes | 🟡 teilweise |
| Adler Group | Immobilien | GB 2020 | 2021 Leerverkäufer-Vorwürfe, 2022 Testat verweigert | Finanzierung | Erhöhtes Risiko | Erhöhtes | 🟡 teilweise |
| Gerresheimer | Pharma-Verpackung | GB 2024 | 2025/26 Bilanzierungskrise, Going-Concern-Hinweis | Finanzierung | Erhöhtes Risiko | Erhöhtes | 🟡 teilweise |
| BayWa | Agrarhandel/Energie | GB 2023 | 2024 Sanierungsfall, Restrukturierung | Finanzierung | Erhöhtes Risiko | Erhöhtes | 🟡 teilweise |
| IVG | Immobilien | GB 2012 | 2013 Schutzschirmverfahren | Finanzierung | Erhöhtes Risiko | Erhöhtes | 🟡 teilweise (Runde 4) |
| Q-Cells | Solar | GB 2010 | 2012 Insolvenz | Bilanzqualität | Erhöhtes Risiko | Erhöhtes | 🟡 teilweise (Runde 4, Signal ohne Bezug zur Krise) |
| Senvion | Windkraft | GB 2017 | 2019 Insolvenz | keine (3× gelb) | Erhöhtes Risiko | Kein Hinweis | 🟡 teilweise (erst durch v2, in-sample) |
| Nanogate | Oberflächentechnik | GB 2018 | 2020 Schutzschirmverfahren, Insolvenz | keine (2× gelb) | Kein Hinweis | Kein Hinweis | ❌ verfehlt |
| GRENKE | Leasing (Finanzdienstleister) | GB 2019 | 2020 Leerverkäufer-Vorwürfe, BaFin-Sonderprüfung | keine | Kein Hinweis | Kein Hinweis | ❌ verfehlt |
| GESCO | Industrie-Holding | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Nemetschek | Software | GB 2024 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Jungheinrich | Intralogistik | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Bertrandt | Engineering-Dienstleister | GB 2022/23 | – (Vergleichsunternehmen) | Abhängigkeiten | Erhöhtes Risiko | Erhöhtes | ⚠️ kein Fehlalarm nach Definition, aber ein roter Bereich |
| Rational | Großküchentechnik | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Bechtle | IT-Dienstleister | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Fuchs | Schmierstoffe | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Steico | Baustoffe (Holzfaser) | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm |
| Stabilus | Industriekomponenten | GB 2022/23 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm (Runde 4) |
| ATOSS | Software | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | Kein Hinweis | ✅ kein Fehlalarm (Runde 4) |

„v1“ zeigt das Gesamturteil nach der ersten, vorab festgelegten Regelfassung auf denselben Fakten.

**Kennzahlen**

| | Regelwerk v1 | Regelwerk v2 |
|---|---|---|
| Krisenfälle mindestens „Erhöhtes Risiko“ (= „erkannt“ oder „teilweise“) | 17 von 20 | **18 von 20** |
| davon „Hohes Risiko“ (2+ rote Bereiche) | 9 von 20 | **11 von 20** |
| Vergleichsunternehmen mit „Hohes Risiko“ (Fehlalarm-Definition) | 0 von 10 | **0 von 10** |
| Vergleichsunternehmen mit „Erhöhtes Risiko“ (strengere Lesart) | 1 von 10 | 1 von 10 (Bertrandt) |
| Stichwort-Baseline ohne Bewertung: Berichte mit rotem Bereich | 30 von 30 (trennt nicht) | |

**Belastbar ist vor allem Runde 4**, denn nur dort standen die Regeln (v2) fest, bevor die Berichte gelesen wurden:
5 von 7 Krisenfällen „Hohes Risiko“, 2 „Erhöhtes Risiko“, keiner verfehlt; beide Vergleichsunternehmen ohne roten
Bereich. Mit v1 wären es dort 3 von 7 „Hohes Risiko“ gewesen (Vapiano und PAION wurden erst durch die neue Regel
„Jahresverlust über 50 % des Eigenkapitals“ zu „Hohes Risiko“). Die Verbesserung bei Senvion (v1 verfehlt, v2 teilweise)
ist dagegen **in-sample**: v2 entstand in Kenntnis dieses Falls.

**Kurz:**
- Das Frühsignal kam fast immer aus **Finanzierung** und **Fortbestand**: Covenant-Brüche (VARTA, Gigaset, Adler,
  SolarWorld, Loewe, Vapiano), Fälligkeiten ohne gesicherte Anschlussfinanzierung (LEONI, Gerresheimer, euromicron,
  IVG, Loewe), Schulden bei negativem EBITDA (BigBear.ai, SolarWorld, Mynaric, Praktiker, Centrosolar, Vapiano, PAION),
  Verluste, die das Eigenkapital aufzehren (Praktiker, Loewe, Centrosolar, Vapiano, PAION), negatives Eigenkapital
  (Mynaric, BigBear.ai).
- In sieben Fällen stand bereits ein Hinweis des Abschlussprüfers zur Fortführung oder Bestandsgefährdung im Bericht
  (VARTA, LEONI, SolarWorld, Mynaric, Praktiker, Loewe, Centrosolar).
- **Was das Tool nicht gesehen hat:** Bei Adler, BigBear.ai, Gerresheimer und GRENKE war der spätere Auslöser ein
  Bilanzierungs- oder Governance-Thema, das im Vorjahresbericht nicht belegbar war. GRENKE bleibt komplett verfehlt.
  **Nanogate** bleibt verfehlt (Verschuldungsgrad 3,8x knapp unter der Schwelle, zwei gelbe Bereiche).
- **Q-Cells** zählt nur formal als „teilweise“: Rot war die Bilanzqualität wegen einer Fehlerkorrektur nach
  DPR-Prüfung, nicht der spätere Grund der Insolvenz (Preisverfall, Rückzahlung der Wandelanleihe 2012).
- **Bertrandt** (gesund) hat einen roten Bereich: Die zwei größten Kunden stehen für rund 54 % des Umsatzes. Das ist
  ein echtes Klumpenrisiko, aber kein Krisensignal.
- Bei den Vergleichsunternehmen entstand Gelb fast nur durch große Key Audit Matters zum Firmenwert oder zu
  Leasingforderungen (ab 15 % der Bilanzsumme). Die neuen v2-Kennzahlen lösten bei keinem gesunden Unternehmen aus.

## Was sich mit Regelwerk v2 geändert hat
Nach Runde 3 wurden die Fehltreffer analysiert. Daraus entstanden vier zusätzliche Kennzahlen, eine Häufungsregel
und eine strengere Belegprüfung ([bewertungsregeln.md](bewertungsregeln.md), Abschnitt „Regelwerk Version 2“):

| Neu in v2 | Wirkung im Backtest |
|---|---|
| Eigenkapital negativ → Fortbestand rot | BigBear.ai 2023 und Mynaric (beide ohnehin „Hohes Risiko“) |
| Jahresverlust > 50 % des Eigenkapitals → rot, 25–50 % → gelb | Praktiker, Loewe, Centrosolar, Vapiano, PAION rot; VARTA und Senvion gelb |
| Eigenkapitalquote < 15 % → gelb (nicht für Finanzdienstleister) | u. a. Gigaset, LEONI, BayWa, Senvion, Praktiker, Centrosolar, Vapiano |
| Operativer Cashflow negativ → gelb | u. a. BigBear.ai, Mynaric, Senvion, SolarWorld, Loewe, PAION |
| Drei oder mehr gelbe Bereiche → „Erhöhtes Risiko“ | Senvion (vorher verfehlt) |
| Strengere Belegprüfung (Zitat ≥ 15 Zeichen, Zahl im Zitat oder erklärte Rechnung) | Keine Ampel geändert; bei Nanogate zählt „rund zwölf Prozent“ erst, nachdem ausgeschriebene Zahlen erlaubt wurden (vor Runde 4) |

## Erste Umstellung auf das Regelwerk im Code (nach Runde 2)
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
Die Stichwort-Baseline markierte bei **allen 30** Berichten mehrere Bereiche rot, auch bei allen zehn gesunden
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

In Runde 4 kamen diese Auslegungen dazu (Regeln unverändert):

10. **Prüferhinweis im alten Format** bei Praktiker, Loewe und Centrosolar (GB 2012), wie bei SolarWorld (Nr. 6).
11. **IVG:** Der Vorstand schreibt, eine Bestandsgefährdung *könnte* sich ergeben, falls Verkäufe oder Prolongationen
    nicht gelingen. Das wurde als „Bestandsgefährdung möglich“ (gelb) gewertet, nicht als „an Bedingungen geknüpft“ (rot).
    Mit der strengeren Lesart wie bei euromicron (Nr. 7) wäre IVG „Hohes Risiko“. Die vorsichtige Lesart zählt.
12. **PAION:** Das EBITDA wird nicht berichtet; es ist aus dem EBIT (−22,1 Mio. €) und geringen Abschreibungen klar
    negativ. Die Nettoverschuldung (rund 13 Mio. €) wurde aus EIB-Darlehen, Finanzschulden und Kasse berechnet.
13. **Centrosolar:** Der Geschäftswert sank von 49,4 auf 13,0 Mio. €; laut Bericht vor allem durch Abschreibungen.
    Schon ein Viertel davon läge über der Schwelle (10 % des Eigenkapitals).
14. **Vapiano:** Die Fortführungsannahme stützt sich auf neue Vereinbarungen mit Banken und Aktionären. Das wurde
    nicht zusätzlich als „an Bedingungen geknüpft“ gewertet (ohne Einfluss, der Verlust allein ergibt Rot).
15. **Stabilus GJ 2022/23** liegt im Archiv nur auf Englisch vor; ausgewertet wurde die englische Fassung.

## Grenzen
- **Kleine Stichprobe** (30 Berichte, 20 Krisenfälle, 10 Vergleichsunternehmen). Das ist ein Plausibilitätstest,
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
- **In-sample vs. out-of-sample:** Regelwerk v2 entstand in Kenntnis der ersten 21 Fälle; nur Runde 4 (9 Berichte)
  testet v2 sauber. Die v1-Spalte zeigt, wie die Regeln vor der Änderung entschieden hätten.
- **Längerer Abstand bei Q-Cells und PAION:** Zwischen Bericht und Insolvenz liegen gut 15 bzw. 22 Monate.
- **Stabilus:** In Runde 3 wurde versehentlich der Bericht 2023/24 statt 2022/23 ausgewertet. In Runde 4 wurde
  er durch den richtigen Bericht 2022/23 ersetzt; das Ergebnis ist gleich (kein roter Bereich).
- **Verfügbarkeit:** Der Wirecard-Bericht 2018 war für Runde 2 vorgesehen, ist aber nicht mehr frei abrufbar;
  stattdessen wurde LEONI 2021 aufgenommen.
- Die Geschäftsberichte selbst und die Anfragen mit Seitenauszügen sind aus urheberrechtlichen Gründen nicht im
  Repository enthalten. Folien, Onepager und alle Bewertungen mit Zitaten liegen unter [analysen/backtest/](../analysen/backtest/).
