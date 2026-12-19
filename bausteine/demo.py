"""
Demo-Modus / Stichwort-Baseline
-------------------------------
Erzeugt Ergebnisse OHNE KI, nur über Stichwörter. Zwei Zwecke:
1. Den kompletten Ablauf (bis zum fertigen Onepager) kostenlos ausprobieren.
2. Als einfacher Vergleichsmaßstab ("Baseline"): Im Backtest sieht man dann,
   ob die KI wirklich besser ist als eine reine Stichwortsuche.

Achtung: Das ist KEINE inhaltliche Bewertung. Ein Stichwort wie "Rechtsstreit"
taucht auch auf, wenn dort steht "Es gibt keine wesentlichen Rechtsstreitigkeiten".
"""

import re

# Ab wie vielen Treffern die Baseline "gelb" bzw. "rot" vergibt (bewusst simpel)
SCHWELLE_GELB = 3
SCHWELLE_ROT = 10


def _saetze(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def kategorie_baseline(seiten: list[str], seitennummern: list[int], kategorie: dict) -> dict:
    begriffe = [b.lower() for b in kategorie["suchbegriffe"]]
    funde = []
    treffer_gesamt = 0
    for nr in seitennummern:
        for satz in _saetze(seiten[nr - 1]):
            gefunden = [b for b in begriffe if b in satz.lower()]
            if gefunden:
                treffer_gesamt += len(gefunden)
                if len(funde) < 5:
                    funde.append({
                        "beschreibung": f"Stichwort gefunden: {', '.join(gefunden)}",
                        "seite": nr,
                        "zitat": satz[:300],
                        "schwere": "mittel",
                        "zitat_geprueft": True,
                    })

    if treffer_gesamt >= SCHWELLE_ROT:
        ampel = "rot"
    elif treffer_gesamt >= SCHWELLE_GELB:
        ampel = "gelb"
    elif treffer_gesamt > 0:
        ampel = "gruen"
    else:
        ampel = "keine_angaben"

    return {
        "ampel": ampel,
        "begruendung": f"DEMO ohne KI: {treffer_gesamt} Stichwort-Treffer (keine inhaltliche Bewertung).",
        "funde": funde,
        "fragen_management": [],
    }
