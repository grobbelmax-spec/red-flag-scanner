"""
Auswertung: Wie gut ist der Scanner?
------------------------------------
Zwei Prüfungen, beide ohne KI-Kosten:

1. Abgleich mit der Prüfung von Hand (pruefung_von_hand.csv)
   Du liest einige Berichte selbst und trägst pro Kategorie deine Ampel ein.
   -> Wie oft stimmt der Scanner mit dir überein?

2. Backtest (backtest.csv)
   Ältere Berichte von Firmen, bei denen wir wissen, ob sie später in Schieflage
   gerieten (problemfall = ja/nein).
   -> Wie viele Problemfälle hat der Scanner vorher rot markiert, und wie viele
      Fehlalarme gab es bei gesunden Firmen?

Beides wird getrennt für "ki" und "demo" (Stichwort-Baseline) ausgegeben.
So sieht man, ob die KI wirklich mehr bringt als eine Stichwortsuche.
"""

import csv
from collections import defaultdict


def _lesen(pfad: str) -> list[dict]:
    with open(pfad, newline="", encoding="utf-8") as datei:
        return list(csv.DictReader(datei, delimiter=";"))


def _auffaellig(ampel: str) -> bool:
    return ampel in ("rot", "gelb")


def abgleich_von_hand(scanner_pfad: str, hand_pfad: str) -> list[str]:
    scanner = _lesen(scanner_pfad)
    hand = {(z["Firma"], z["Jahr"], z["Kategorie"]): z["Ampel_Hand"].strip().lower() for z in _lesen(hand_pfad)}
    zahlen = defaultdict(lambda: {"vergleiche": 0, "gleich": 0, "auffaellig_gleich": 0,
                                  "hand_auffaellig": 0, "erkannt": 0})
    for z in scanner:
        schluessel = (z["Firma"], z["Jahr"], z["Kategorie"])
        if schluessel not in hand:
            continue
        h, s, m = hand[schluessel], z["Ampel"], z["Modus"]
        zahlen[m]["vergleiche"] += 1
        zahlen[m]["gleich"] += h == s
        zahlen[m]["auffaellig_gleich"] += _auffaellig(h) == _auffaellig(s)
        if _auffaellig(h):
            zahlen[m]["hand_auffaellig"] += 1
            zahlen[m]["erkannt"] += _auffaellig(s)

    ausgabe = ["Abgleich mit der Prüfung von Hand"]
    if not zahlen:
        ausgabe.append("  Keine passenden Einträge gefunden (Firma/Jahr/Kategorie müssen übereinstimmen).")
    for modus, n in sorted(zahlen.items()):
        v = n["vergleiche"]
        ausgabe += [f"  Modus {modus}: {v} Vergleiche",
                    f"    Exakt gleiche Ampel:            {n['gleich']}/{v} ({n['gleich'] / v:.0%})",
                    f"    Gleich bei auffällig ja/nein:   {n['auffaellig_gleich']}/{v} ({n['auffaellig_gleich'] / v:.0%})"]
        if n["hand_auffaellig"]:
            ausgabe.append(f"    Von dir als auffällig markiert, vom Scanner erkannt: "
                           f"{n['erkannt']}/{n['hand_auffaellig']}")
    return ausgabe


def backtest(scanner_pfad: str, backtest_pfad: str) -> list[str]:
    scanner = _lesen(scanner_pfad)
    faelle = {(z["Firma"], z["Jahr"]): z["problemfall"].strip().lower() in ("ja", "j", "1", "true")
              for z in _lesen(backtest_pfad)}

    # Pro Firma/Jahr/Modus: Hat der Scanner mindestens einmal "rot" vergeben?
    rot = defaultdict(bool)
    for z in scanner:
        if (z["Firma"], z["Jahr"]) in faelle:
            rot[(z["Firma"], z["Jahr"], z["Modus"])] |= z["Ampel"] == "rot"

    ausgabe = ["Backtest"]
    modi = sorted({m for (_, _, m) in rot})
    if not modi:
        ausgabe.append("  Keine passenden Einträge gefunden (Firma/Jahr müssen übereinstimmen).")
    for modus in modi:
        probleme = [(f, j) for (f, j), p in faelle.items() if p and (f, j, modus) in rot]
        gesunde = [(f, j) for (f, j), p in faelle.items() if not p and (f, j, modus) in rot]
        erkannt = sum(rot[(f, j, modus)] for f, j in probleme)
        fehlalarm = sum(rot[(f, j, modus)] for f, j in gesunde)
        ausgabe += [f"  Modus {modus}:",
                    f"    Problemfälle vorab rot markiert: {erkannt}/{len(probleme)}",
                    f"    Fehlalarme bei gesunden Firmen:  {fehlalarm}/{len(gesunde)}"]
    return ausgabe
