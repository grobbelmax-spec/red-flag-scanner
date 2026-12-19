"""Regelwerk: gleiche belegte Fakten ergeben immer die gleiche Ampel."""
import pytest

from bausteine.abo_modus import _pruefen
from bausteine.ki_analyse import antwort_schema
from bausteine.regeln import FAKTEN, ampel_berechnen

SEITEN = [
    "Der Abschlussprüfer verweist auf eine wesentliche Unsicherheit.",
    "Die Banken haben einen Waiver erteilt. Der größte Kunde steht für 23 % des Umsatzes.",
    "Net Debt / EBITDA lag bei 3,4x. Das Bundeskartellamt ermittelt.",
]


def leer(bereich):
    """Alle Fakten eines Bereichs auf 'nein' bzw. 'nicht angegeben'."""
    return {name: {"wert": False if typ == "ja_nein" else None, "seite": None, "zitat": "", "anmerkung": ""}
            for name, typ, _ in FAKTEN[bereich]}


def mit(bereich, **belegte):
    fakten = leer(bereich)
    for name, (wert, seite, zitat) in belegte.items():
        fakten[name] = {"wert": wert, "seite": seite, "zitat": zitat, "anmerkung": ""}
    return fakten


@pytest.mark.parametrize("bereich", list(FAKTEN))
def test_ohne_fakten_gruen(bereich):
    assert ampel_berechnen(bereich, leer(bereich), SEITEN)["ampel"] == "gruen"


def test_pruefer_hinweis_ist_rot():
    f = mit("fortbestand", pruefer_hinweis_unsicherheit=(True, 1, "wesentliche Unsicherheit"))
    erg = ampel_berechnen("fortbestand", f, SEITEN)
    assert erg["ampel"] == "rot"
    assert erg["ausloeser"][0][0] == "rot"


def test_unbelegter_fakt_zaehlt_nicht():
    f = mit("fortbestand", pruefer_hinweis_unsicherheit=(True, 1, "Insolvenz droht unmittelbar"))
    erg = ampel_berechnen("fortbestand", f, SEITEN)
    assert erg["ampel"] == "gruen"
    assert erg["unbelegte_fakten"] == ["pruefer_hinweis_unsicherheit"]


def test_falsche_seite_zaehlt_nicht():
    f = mit("finanzierung", covenant_ereignis=(True, 1, "Waiver erteilt"))
    assert ampel_berechnen("finanzierung", f, SEITEN)["ampel"] == "gruen"


def test_waiver_ist_rot():
    f = mit("finanzierung", covenant_ereignis=(True, 2, "Waiver erteilt"))
    assert ampel_berechnen("finanzierung", f, SEITEN)["ampel"] == "rot"


@pytest.mark.parametrize("faktor, erwartet", [(2.9, "gruen"), (3.4, "gelb"), (4.0, "gelb"), (4.1, "rot")])
def test_verschuldungsgrad_schwellen(faktor, erwartet):
    f = mit("finanzierung", verschuldungsgrad=(faktor, 3, "Net Debt / EBITDA lag bei 3,4x"))
    assert ampel_berechnen("finanzierung", f, SEITEN)["ampel"] == erwartet


def test_qoe_verschuldungsgrad_hat_vorrang():
    f = mit("finanzierung", verschuldungsgrad=(3.4, 3, "Net Debt / EBITDA lag bei 3,4x"))
    qoe = {"leverage_weit": 5.2, "ebitda_gefunden": True, "ebitda_konservativ": 100, "net_debt_weit": 520}
    assert ampel_berechnen("finanzierung", f, SEITEN, qoe)["ampel"] == "rot"


def test_negatives_ebitda_aus_qoe_ist_rot():
    qoe = {"leverage_weit": None, "ebitda_gefunden": True, "ebitda_konservativ": -30, "net_debt_weit": 150}
    assert ampel_berechnen("finanzierung", leer("finanzierung"), SEITEN, qoe)["ampel"] == "rot"


def test_finanzdienstleister_ohne_verschuldungsregel():
    f = mit("finanzierung", verschuldungsgrad=(9.0, 3, "Net Debt / EBITDA lag bei 3,4x"),
            finanzdienstleister=(True, 2, "Die Banken"))
    assert ampel_berechnen("finanzierung", f, SEITEN)["ampel"] == "gruen"


@pytest.mark.parametrize("anteil, erwartet", [(9, "gruen"), (10, "gelb"), (19.9, "gelb"), (20, "rot"), (23, "rot")])
def test_kundenkonzentration(anteil, erwartet):
    f = mit("abhaengigkeiten", groesster_kunde_prozent=(anteil, 2, "23 % des Umsatzes"))
    assert ampel_berechnen("abhaengigkeiten", f, SEITEN)["ampel"] == erwartet


def test_behoerdliche_untersuchung_ist_rot():
    f = mit("rechtliches", behoerdliche_untersuchung=(True, 3, "Bundeskartellamt ermittelt"))
    assert ampel_berechnen("rechtliches", f, SEITEN)["ampel"] == "rot"


@pytest.mark.parametrize("anteil, erwartet", [(14.7, "gruen"), (15, "gelb"), (53, "gelb")])
def test_key_audit_matter_schwelle(anteil, erwartet):
    f = mit("bilanzqualitaet", kam_ermessen_prozent_bilanzsumme=(anteil, 1, "Abschlussprüfer"))
    assert ampel_berechnen("bilanzqualitaet", f, SEITEN)["ampel"] == erwartet


@pytest.mark.parametrize("bereich", list(FAKTEN))
def test_schema_akzeptiert_leere_fakten(bereich):
    antwort = {"begruendung": "x", "funde": [], "fragen_management": [], "fakten": leer(bereich)}
    fehler = []
    _pruefen(antwort, antwort_schema(bereich), bereich, fehler)
    assert fehler == []


def test_schema_verlangt_alle_fakten():
    fakten = leer("rechtliches")
    del fakten["vorwuerfe_dritter"]
    fehler = []
    _pruefen({"begruendung": "x", "funde": [], "fragen_management": [], "fakten": fakten},
             antwort_schema("rechtliches"), "rechtliches", fehler)
    assert any("vorwuerfe_dritter" in f for f in fehler)


def test_bereinigungen_aus_qoe():
    qoe = {"leverage_weit": 1.0, "ebitda_gefunden": True, "ebitda_berichtet": 100.0, "ebitda_konservativ": 100.0,
           "net_debt_weit": 100.0, "anpassungen": [{"betrag": 15.0}, {"betrag": -10.0}]}
    assert ampel_berechnen("bilanzqualitaet", leer("bilanzqualitaet"), SEITEN, qoe)["ampel"] == "gelb"
