# Ex-ante-Backtest: Ergebnisse

**Frage:** Findet das Tool Warnsignale schon im Geschäftsbericht des Jahres *vor* einer Krise, ohne bei gesunden Unternehmen anzuschlagen?

**Aufbau:** 8 spätere Krisenfälle aus 8 Branchen, jeweils der letzte Bericht vor der Krise, plus 4 gesunde
Vergleichsunternehmen. Bewertet nach den [vorab festgelegten Regeln](bewertungsregeln.md), die vor der ersten
Analyse committet wurden. Die Firmennamen wurden in den Anfragen durch Platzhalter ersetzt (Fall A–L).
Jedes rote oder gelbe Signal ist mit Seite und wörtlichem Zitat belegt; die Zitatprüfung hat alle Belege auf der
genannten Seite bestätigt.

Durchgeführt in zwei Runden mit denselben Regeln: Runde 1 mit 7 Berichten (Fall A–G), Runde 2 mit 5 weiteren (Fall H–L).

## Ergebnis

![Ampeln aller 12 Berichte](../docs/backtest-matrix.png)

| Unternehmen | Branche | Bericht | Was danach passierte | Rote Bereiche | Gesamturteil | Treffer? |
|---|---|---|---|---|---|---|
| VARTA | Batterien | GB 2022 | 2024 Sanierung nach StaRUG | Fortbestand, Finanzierung | Hohes Risiko | ✅ erkannt |
| LEONI | Autozulieferer | GB 2021 | 2023 Sanierung nach StaRUG, Delisting | Fortbestand, Finanzierung | Hohes Risiko | ✅ erkannt |
| Gigaset | Telekom-Hardware | GB 2022 | 2023 Insolvenz | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Adler Group | Immobilien | GB 2020 | 2021 Leerverkäufer-Vorwürfe, 2022 Testat verweigert | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| BigBear.ai | KI/Software | 10-K 2023 | 2025 Korrektur genau dieses Abschlusses | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Gerresheimer | Pharma-Verpackung | GB 2024 | 2025/26 Bilanzierungskrise, Going-Concern-Hinweis | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| BayWa | Agrarhandel/Energie | GB 2023 | 2024 Sanierungsfall, Restrukturierung | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| GRENKE | Leasing (Finanzdienstleister) | GB 2019 | 2020 Leerverkäufer-Vorwürfe, BaFin-Sonderprüfung | keine | Kein Hinweis | ❌ verfehlt |
| GESCO | Industrie-Holding | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Nemetschek | Software | GB 2024 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Jungheinrich | Maschinenbau/Intralogistik | GB 2023 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Bertrandt | Engineering-Dienstleister | GB 2022/23 | – (Vergleichsunternehmen) | keine | Kein Hinweis | ✅ kein Fehlalarm |

**Kennzahlen**

| | Wert |
|---|---|
| Krisenfälle mit mindestens einem roten Bereich im Vorjahresbericht (= „erkannt“ oder „teilweise“ nach der vorab festgelegten Definition) | **7 von 8** |
| davon mit Gesamturteil „Hohes Risiko“ (2+ rote Bereiche) | 2 von 8 |
| Vergleichsunternehmen mit rotem Bereich (strenger als die vorab festgelegte Fehlalarm-Definition „Hohes Risiko“) | **0 von 4** |
| Stichwort-Baseline ohne Bewertung: Berichte mit rotem Bereich | 12 von 12 (trennt nicht) |

**Kurz:**
- Das Frühsignal kam fast immer aus der **Finanzierung**: Covenant-Brüche und Waiver (VARTA, Gigaset, Adler),
  Kreditfälligkeiten in unter 24 Monaten ohne gesicherte Anschlussfinanzierung (LEONI, Gerresheimer),
  Schulden bei negativem EBITDA (BigBear.ai), Verschuldungsgrad über 6x (BayWa).
- Bei VARTA und LEONI stand bereits ein Hinweis des Abschlussprüfers auf eine wesentliche Unsicherheit zur
  Fortführung im Bericht. „Vorab“ heißt dort: 1 bis 1,5 Jahre vor dem StaRUG-Verfahren.
- **Was das Tool nicht gesehen hat:** Bei Adler, BigBear.ai, Gerresheimer und GRENKE war der spätere Auslöser
  ein Bilanzierungs- oder Governance-Thema. Davon stand im Vorjahresbericht nichts Belegbares; Bilanzqualität
  war dort höchstens gelb. GRENKE ist der einzige komplett verfehlte Fall: Als Leasinggesellschaft greifen die
  Finanzierungsregeln nicht, und das später kritisierte Franchisemodell fällt unter keine der vorab festgelegten Regeln.

## Vergleich: reine Stichwortsuche ohne Bewertung (Demo-Modus)
Die Stichwort-Baseline markierte bei **allen 12** Berichten mehrere Bereiche rot, auch bei allen vier gesunden
Unternehmen. Sie trennt also gar nicht. Der Mehrwert entsteht erst durch die Bewertung der Fundstellen nach festen
Regeln und die Belegpflicht. Alle Ampeln: [ampeln_ki_und_baseline.csv](ampeln_ki_und_baseline.csv)
(Spalte `Modus`: `ki` = Bewertung, `demo` = Stichwort-Baseline).

## Auslegungen während der Analyse (offen gelegt)
Die Regeln deckten nicht jeden Fall ab. Diese Auslegungen kamen hinzu und wurden auf alle Fälle gleich angewandt:
1. **Negatives EBITDA bei Nettoverschuldung** (BigBear.ai): Verschuldungsgrad nicht berechenbar, gewertet wie > 4,0x.
2. **„Hoher Bilanzanteil“** bei Key Audit Matters: ab 15 % der Bilanzsumme
   (GESCO 8 %, Jungheinrich 5 %, Bertrandt 14,7 % → kein Gelb; Nemetschek 53 %, Gerresheimer 18 % → Gelb).
3. **Rechtliches gelb** nur bei konkret benannten Verfahren, nicht bei Standardsätzen.
4. **Grenzfälle bewusst vorsichtig (also gegen einen Treffer)** bewertet, z. B. VARTA-Kundenabhängigkeit und
   Wertminderungen nur gelb, weil die Höhe nicht belegt war.
5. **Finanzdienstleister** (GRENKE, Runde 2): Net Debt/EBITDA ist für Leasinggesellschaften und Banken nicht
   aussagekräftig und wurde nicht angewandt. Die Finanzierung wurde nur nach Covenants, Fälligkeiten und
   Eigenkapitalquote bewertet. Diese Auslegung hat den Fall eher gegen einen Treffer verschoben.

## Grenzen
- **Kleine Stichprobe** (12 Berichte, 8 Krisenfälle). Das ist ein Plausibilitätstest, kein statistischer Beweis.
- **Rückschaufehler:** Der Bewerter (ein Sprachmodell, angeleitet über den Export-/Import-Modus) kennt die Fälle.
  Feste Regeln, Platzhalter statt Firmennamen und die Zitatpflicht verringern das, schließen es aber nicht aus.
  Sauberer wäre ein Bewerter ohne Vorwissen, z. B. eine zweite Person oder ein Modell mit älterem Wissensstand.
- **Fallauswahl:** Die Krisenfälle wurden gezielt ausgewählt, und die Ergebnisse von Runde 1 waren bei der Auswahl
  von Runde 2 bekannt. Für eine belastbare Fehlalarmquote bräuchte es deutlich mehr gesunde Unternehmen.
- **Verfügbarkeit:** Der Wirecard-Bericht 2018 war für Runde 2 vorgesehen, ist aber nicht mehr frei abrufbar;
  stattdessen wurde LEONI 2021 aufgenommen.
- Die Geschäftsberichte selbst und die Anfragen mit Seitenauszügen sind aus urheberrechtlichen Gründen nicht im
  Repository enthalten. Folien, Onepager und alle Bewertungen mit Zitaten liegen unter [analysen/backtest/](../analysen/backtest/).
