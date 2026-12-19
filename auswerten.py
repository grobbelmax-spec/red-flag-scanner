"""
Auswertung starten (kostenlos, keine KI)
========================================
    python3 auswerten.py

Liest ergebnisse/uebersicht.csv und vergleicht mit
  - pruefung_von_hand.csv  (deine eigenen Ampeln)
  - backtest.csv           (welche Firmen später Problemfälle waren)
Vorlagen für beide Dateien liegen im Ordner "vorlagen".
"""

import os

from bausteine.auswertung import abgleich_von_hand, backtest

SCANNER = "ergebnisse/uebersicht.csv"

if not os.path.exists(SCANNER):
    print("Noch keine Ergebnisse. Erst scanner.py laufen lassen.")
else:
    if os.path.exists("pruefung_von_hand.csv"):
        print("\n".join(abgleich_von_hand(SCANNER, "pruefung_von_hand.csv")))
    else:
        print("pruefung_von_hand.csv fehlt (Vorlage im Ordner vorlagen).")
    print()
    if os.path.exists("backtest.csv"):
        print("\n".join(backtest(SCANNER, "backtest.csv")))
    else:
        print("backtest.csv fehlt (Vorlage im Ordner vorlagen).")
