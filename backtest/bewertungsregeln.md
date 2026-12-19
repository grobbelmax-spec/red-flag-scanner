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
