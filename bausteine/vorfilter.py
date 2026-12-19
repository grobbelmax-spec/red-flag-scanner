"""
Schritt 2: Vorfilter
--------------------
Ein Geschäftsbericht hat oft 300+ Seiten. Statt alles an die KI zu schicken
(teuer und unscharf), suchen wir pro Kategorie die Seiten, auf denen die
Suchbegriffe aus dem Prüfkatalog am häufigsten vorkommen.
"""


def relevante_seiten(seiten: list[str], suchbegriffe: list[str], max_seiten: int = 8) -> list[int]:
    """Gibt die Seitennummern (ab 1 gezählt) mit den meisten Treffern zurück."""
    treffer_pro_seite = []
    for index, text in enumerate(seiten):
        text_klein = text.lower()
        anzahl = sum(text_klein.count(begriff.lower()) for begriff in suchbegriffe)
        if anzahl > 0:
            treffer_pro_seite.append((anzahl, index + 1))

    # Seiten mit den meisten Treffern zuerst, dann die besten max_seiten nehmen
    treffer_pro_seite.sort(reverse=True)
    beste = [seitennr for _, seitennr in treffer_pro_seite[:max_seiten]]
    return sorted(beste)   # wieder in Seitenreihenfolge, liest sich besser


def relevante_seiten_gruppen(seiten: list[str], gruppen: list[list[str]], je_gruppe: int = 3,
                             max_seiten: int = 14) -> list[int]:
    """Wie relevante_seiten, aber jede Begriffsgruppe bekommt eigene Plätze.

    Hintergrund (Test mit Leoni 2022): Bei einer gemeinsamen Liste verdrängen häufige
    Wörter wie "Sondereffekte" die seltenen, aber wichtigen Tabellenseiten (z. B. die
    einzige Seite mit dem EBITDA). Deshalb holen wir pro Gruppe die besten Seiten."""
    auswahl: list[int] = []
    for begriffe in gruppen:
        for nr in relevante_seiten(seiten, begriffe, max_seiten=je_gruppe):
            if nr not in auswahl and len(auswahl) < max_seiten:
                auswahl.append(nr)
    return sorted(auswahl)
