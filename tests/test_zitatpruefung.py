"""Die Zitatprüfung ist der wichtigste Schutz gegen erfundene Belege."""
from bausteine.ki_analyse import normalisieren, zitat_pruefen

SEITEN = [
    "Deckblatt",
    "Die Finanzierungs-\nvereinbarung enthält Covenants, die zum 31.12. nicht eingehalten wurden.",
    "Der Abschlussprüfer weist auf eine wesentliche Unsicherheit hin, die bedeutende Zweifel aufwirft.",
]


def test_zitat_steht_auf_seite():
    assert zitat_pruefen(SEITEN, 3, "wesentliche Unsicherheit")


def test_zitat_auf_falscher_seite_wird_abgelehnt():
    assert not zitat_pruefen(SEITEN, 2, "wesentliche Unsicherheit")


def test_erfundenes_zitat_wird_abgelehnt():
    assert not zitat_pruefen(SEITEN, 3, "Der Fortbestand ist gesichert")


def test_silbentrennung_und_zeilenumbruch_werden_angeglichen():
    assert zitat_pruefen(SEITEN, 2, "Finanzierungsvereinbarung enthält Covenants")


def test_ligaturen_und_gross_kleinschreibung():
    assert normalisieren("Deﬁzit  im\nAbschluss") == "defizit im abschluss"


def test_ungueltige_seite_und_leeres_zitat():
    assert not zitat_pruefen(SEITEN, 0, "Deckblatt")
    assert not zitat_pruefen(SEITEN, 99, "Deckblatt")
    assert not zitat_pruefen(SEITEN, 1, "   ")
