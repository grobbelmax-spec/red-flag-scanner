# Ex-ante-Backtest: Bewertungsregeln (vor der Analyse festgelegt)

Diese Regeln wurden **vor** der Auswertung der Backtest-Berichte geschrieben und
committet (siehe Git-Zeitstempel). Sie sollen verhindern, dass das Wissen um den
späteren Ausgang („Rückschaufehler“) in die Ampeln einfließt. Eine Kategorie darf
nur rot oder gelb werden, wenn der Auslöser **wörtlich mit Seitenzahl** im Bericht
belegt ist. Was nicht im Bericht steht, zählt nicht.

## Ampel-Auslöser je Kategorie

| Kategorie | Rot, wenn mindestens einer zutrifft | Gelb, wenn mindestens einer zutrifft |
|---|---|---|
| Fortbestand | Prüfer- oder Managementhinweis auf wesentliche Unsicherheit / „substantial doubt“; Management nennt bestandsgefährdende Risiken als **eingetreten** oder an Bedingungen geknüpft (z. B. Refinanzierung, Kapitalerhöhung nötig) | Bestandsgefährdung als mögliches Risiko genannt; Fortführung hängt laut Bericht an Planannahmen; hoher Verlust bei knapper Liquidität (< 12 Monate Mittelabfluss) |
| Finanzierung | Covenant-Bruch, Waiver oder Covenant-Aussetzung; Net Debt / EBITDA (konservativ, QoE) > 4,0x; wesentliche Fälligkeiten in ≤ 24 Monaten ohne gesicherte Refinanzierung | Net Debt / EBITDA 3,0–4,0x; Covenant-Spielraum als knapp beschrieben; Finanzierung hängt an Kapitalmaßnahmen oder Asset-Verkäufen |
| Abhängigkeiten | Ein Kunde ≥ 20 % oder Top-Kunden zusammen ≥ 50 % vom Umsatz; Bericht nennt Wegfall eines Hauptkunden/-produkts mit wesentlicher Wirkung | Ein Kunde 10–20 %; Konzentration auf ein Produkt/einen Markt ausdrücklich als wesentliches Risiko benannt |
| Rechtliches | Laufende behördliche Untersuchung (BaFin, SEC, Staatsanwaltschaft) oder Verfahren, das der Bericht selbst als wesentlich einstuft | Verfahren/Sammelklagen ohne Bezifferung; Vorwürfe Dritter, die der Bericht erwähnt |
| Bilanzqualität | Eingeschränktes/versagtes Testat; Korrektur früherer Abschlüsse; „material weakness“ in internen Kontrollen; Wertminderung > 10 % des Eigenkapitals | Bereinigungen > 20 % des berichteten EBITDA; Key Audit Matter zu ermessensintensiver Bewertung mit hohem Bilanzanteil (z. B. Fair Value Immobilien, Goodwill); Umsatzrealisierung als ungewöhnlich beschrieben |

## Gesamturteil (unverändert aus dem Tool)
- 2 oder mehr rote Kategorien: **Hohes Risiko**
- genau 1 rote Kategorie: **Erhöhtes Risiko**
- keine rote Kategorie: **Kein Hinweis auf hohes Risiko**

## Was als „vorab erkannt“ zählt
- Krisenfall: Gesamturteil **Hohes Risiko** = erkannt; **Erhöhtes Risiko** = teilweise; sonst = verpasst.
- Gesunde Vergleichsfirma: **Hohes Risiko** = Fehlalarm.

## Ablauf gegen Rückschaufehler
1. Fälle bekommen Kürzel (Fall A–G), Firmennamen werden in den Anfragen ersetzt.
2. Bewertung strikt nach dieser Tabelle; jeder Auslöser braucht ein wörtliches Zitat, das das Tool auf der Seite prüft.
3. Zusätzlich läuft die reine Stichwort-Auswertung ohne KI (Demo-Modus) als Vergleich.
4. Grenzen: Der Bewerter (Claude) kennt die Fälle grundsätzlich. Die Regeln oben reduzieren diesen Einfluss, schließen ihn aber nicht aus. Ein sauberer Test bräuchte einen Bewerter ohne dieses Wissen.

## Regelwerk Version 2 (festgelegt am 29.12.2026, vor Runde 4)

Die Tabelle oben ist Version 1 und bleibt als vorab festgelegte Fassung stehen. Nach Runde 3 wurden die
Fehltreffer analysiert (Nanogate, Senvion, GRENKE verfehlt; mehrere Fälle nur „teilweise“). Daraus entstanden
diese Ergänzungen. **Sie sind also in Kenntnis der bisherigen 22 Fälle entstanden** und werden vor der Analyse der
9 frischen Berichte aus Runde 4 committet. Belastbar ist die Wirkung von Version 2 nur für Runde 4.

| Bereich | Neu: Rot | Neu: Gelb |
|---|---|---|
| Fortbestand | Eigenkapital negativ; Jahresverlust > 50 % des Eigenkapitals zu Jahresbeginn | Jahresverlust 25–50 % des Eigenkapitals zu Jahresbeginn |
| Finanzierung | – | Eigenkapitalquote < 15 % (nicht für Banken, Leasing, Versicherungen); operativer Cashflow negativ |

**Gesamturteil:** Zusätzlich gilt **Erhöhtes Risiko**, wenn drei oder mehr Bereiche gelb sind (Häufung schwacher Signale).
„Hohes Risiko“ bleibt unverändert bei zwei oder mehr roten Bereichen; die Fehlalarm-Definition bleibt gleich.

**Strengere Belegprüfung:** Ein Zitat muss mindestens 15 Zeichen lang sein. Bei Zahlen muss das Zitat eine Zahl
enthalten (als Ziffer oder ausgeschrieben, etwa „zwölf Prozent“); steht der Wert nicht selbst im Zitat, muss die
Anmerkung die Rechnung erklären. Sonst zählt der Fakt nicht.

**Runde 4 (festgelegt vor der Analyse):** 7 Krisenfälle (Praktiker 2012, IVG Immobilien 2012, Loewe 2012,
Centrosolar 2012, Vapiano 2018, Q-Cells 2010, Paion 2021) und 2 Vergleichsfirmen (ATOSS Software 2023 sowie
Stabilus GJ 2022/23, der eigentlich geplante Jahrgang; der versehentlich ausgewertete Bericht 2023/24 entfällt).
Damit umfasst der Backtest am Ende 30 Berichte: 20 Krisenfälle und 10 Vergleichsfirmen. Bei Q-Cells und Paion liegen
zwischen Bericht und Insolvenz mehr als 12 Monate; das wird offen ausgewiesen.

Begründung der Auswahl: Negatives Eigenkapital, Verluste, die das Eigenkapital aufzehren, eine dünne Eigenkapitaldecke
und ein negativer operativer Cashflow sind Standard-Warnsignale der Kreditanalyse. Sie gelten unabhängig von
einzelnen Fällen; die Schwellen sind runde, übliche Werte und wurden nicht an die Fälle angepasst.
