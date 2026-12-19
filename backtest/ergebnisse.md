# Ex-ante-Backtest: Ergebnisse

**Frage:** Findet das Tool Warnsignale schon im Geschäftsbericht des Jahres *vor* einer Krise?

**Aufbau:** 5 spätere Krisenfälle aus 5 Branchen, jeweils der letzte Bericht vor der Krise,
plus 2 gesunde Vergleichsfirmen. Bewertet nach den [vorab festgelegten Regeln](bewertungsregeln.md)
(committet vor der ersten Analyse), Firmennamen in den Anfragen anonymisiert (Fall A–G).
Jedes rote oder gelbe Signal ist mit Seite und wörtlichem Zitat belegt; das Tool hat alle Zitate auf der Seite bestätigt.

## Ergebnis

| Unternehmen | Branche | Bericht | Was danach passierte | Rote Bereiche | Gesamturteil | Treffer? |
|---|---|---|---|---|---|---|
| VARTA | Batterien | GB 2022 | 2024 Sanierung nach StaRUG | Fortbestand, Finanzierung | Hohes Risiko | ✅ erkannt |
| Gigaset | Telekom-Hardware | GB 2022 | 2023 Insolvenz | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Adler Group | Immobilien | GB 2020 | 2021 Leerverkäufer-Vorwürfe, 2022 Testat verweigert | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| BigBear.ai | KI/Software | 10-K 2023 | 2025 Korrektur genau dieses Abschlusses | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| Gerresheimer | Pharma-Verpackung | GB 2024 | 2025/26 Bilanzierungskrise, Going-Concern-Hinweis | Finanzierung | Erhöhtes Risiko | 🟡 teilweise |
| GESCO | Industrie-Holding | GB 2023 | – (Vergleichsfirma) | keine | Kein Hinweis | ✅ kein Fehlalarm |
| Nemetschek | Software | GB 2024 | – (Vergleichsfirma) | keine | Kein Hinweis | ✅ kein Fehlalarm |

**Kurz:**
- In **allen 5 Krisenfällen** stand im Vorjahresbericht mindestens ein **rotes** Warnsignal, bei **keiner** der 2 Vergleichsfirmen.
- Nur 1 von 5 Fällen erreichte das strenge Urteil „Hohes Risiko“ (2+ rote Bereiche).
- Das Frühsignal kam fast immer aus der **Finanzierung**: Covenant-Brüche und Waiver (VARTA, Gigaset, Adler), ein Brückenkredit mit Fälligkeit in unter 24 Monaten (Gerresheimer), Schulden bei negativem EBITDA (BigBear.ai).
- **Was das Tool nicht gesehen hat:** In 3 Fällen (Adler, BigBear.ai, Gerresheimer) war der eigentliche Auslöser später ein Bilanzierungsthema. Davon stand im Vorjahresbericht nichts; Bilanzqualität war dort höchstens gelb.

## Vergleich: reine Stichwortsuche ohne KI (Demo-Modus)
Die Stichwort-Baseline markierte bei **allen 7** Berichten 3–5 Bereiche rot, auch bei den gesunden Firmen.
Sie trennt also gar nicht. Der Mehrwert entsteht erst durch die Bewertung der Fundstellen nach festen Regeln.
Alle Ampeln: [ampeln_ki_und_baseline.csv](ampeln_ki_und_baseline.csv) (Modus `ki` bzw. `demo`).

## Auslegungen während der Analyse (offen gelegt)
Die Regeln deckten nicht jeden Fall ab. Diese Auslegungen kamen hinzu und wurden auf alle Fälle gleich angewandt:
1. **Negatives EBITDA bei Nettoverschuldung** (BigBear.ai): Verschuldungsgrad nicht berechenbar, gewertet wie > 4,0x.
2. **„Hoher Bilanzanteil“** bei Key Audit Matters: ab 15 % der Bilanzsumme (GESCO 8 % → kein Gelb; Nemetschek 53 %, Gerresheimer 18 % → Gelb).
3. **Rechtliches gelb** nur bei konkret benannten Verfahren, nicht bei Standardsätzen.
4. **Grenzfälle bewusst vorsichtig (also gegen einen Treffer)** bewertet, z. B. VARTA-Kundenabhängigkeit und Wertminderungen nur gelb, weil die Höhe nicht belegt war.

## Grenzen
- **Kleine Stichprobe** (7 Berichte). Das ist ein Plausibilitätstest, kein statistischer Beweis.
- **Rückschaufehler:** Der Bewerter (Claude im Abo-Modus) kennt die Fälle. Feste Regeln, Anonymisierung und Zitatpflicht verringern das, schließen es aber nicht aus. Sauberer wäre ein Bewerter ohne Vorwissen, z. B. ein API-Lauf mit älterem Modell oder eine zweite Person.
- **Fallauswahl:** Die Krisenfälle wurden gezielt ausgewählt, die Vergleichsfirmen nur zwei. Für eine Fehlalarmquote bräuchte es deutlich mehr gesunde Firmen.
- Bei VARTA war die Krise im Bericht 2022 bereits sichtbar (Prüferhinweis); „vorab“ heißt hier: 1,5 Jahre vor dem StaRUG-Verfahren.
