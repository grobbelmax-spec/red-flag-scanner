"""
Schritt 1: Bericht lesen
------------------------
Zieht den Text aus jeder Seite des Geschäftsberichts.
Ergebnis ist eine Liste: Eintrag 0 = Seite 1, Eintrag 1 = Seite 2, ...

Funktioniert mit PDF und mit bereits extrahiertem Text (.txt).
Bei .txt erkennen wir die Seiten an Seitenumbruch-Zeichen oder an der
Kopfzeile mit Seitenzahl, z. B. "GESCHÄFTSBERICHT 2022 | 57".
"""

import re

from pypdf import PdfReader

# Kopfzeile "IRGENDEIN TITEL 2022 | 57" in einer eigenen Zeile
KOPFZEILE = re.compile(r"(?m)^[^\n|]{0,60}\b\d{4}\s*\|\s*(\d{1,3})\s*$")


def _pdf_lesen(pfad: str) -> list[str]:
    reader = PdfReader(pfad)
    return [seite.extract_text() or "" for seite in reader.pages]   # Bilder-Seiten haben keinen Text


def _text_lesen(pfad: str) -> list[str]:
    with open(pfad, encoding="utf-8", errors="replace") as datei:
        text = datei.read()
    if "\f" in text:                       # Seitenumbruch-Zeichen vorhanden
        return text.split("\f")

    treffer = list(KOPFZEILE.finditer(text))
    if not treffer:                        # keine Seiten erkennbar: alles als eine Seite
        return [text]
    letzte = max(int(t.group(1)) for t in treffer)
    seiten = [""] * letzte
    seiten[0] = text[:treffer[0].start()]  # alles vor der ersten Kopfzeile
    for i, t in enumerate(treffer):
        ende = treffer[i + 1].start() if i + 1 < len(treffer) else len(text)
        nr = int(t.group(1))
        seiten[nr - 1] += text[t.end():ende]   # Text nach der Kopfzeile gehört zu dieser Seite
    return seiten


def seiten_lesen(pfad: str) -> list[str]:
    if pfad.lower().endswith(".txt"):
        return _text_lesen(pfad)
    return _pdf_lesen(pfad)
