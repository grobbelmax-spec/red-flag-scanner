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
        # Bei Zahlen eine Anmerkung setzen, damit Schwellen unabhängig vom Zitattext getestet werden
        anm = "" if isinstance(wert, bool) else "Testwert"
        fakten[name] = {"wert": wert, "seite": seite, "zitat": zitat, "anmerkung": anm}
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
    f = mit("finanzierung", covenant_ereignis=(True, 1, "einen Waiver erteilt"))
    assert ampel_berechnen("finanzierung", f, SEITEN)["ampel"] == "gruen"


def test_waiver_ist_rot():
    f = mit("finanzierung", covenant_ereignis=(True, 2, "einen Waiver erteilt"))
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
            finanzdienstleister=(True, 2, "Die Banken haben einen Waiver"))
    assert ampel_berechnen("finanzierung", f, SEITEN)["ampel"] == "gruen"


@pytest.mark.parametrize("anteil, erwartet", [(9, "gruen"), (10, "gelb"), (19.9, "gelb"), (20, "rot"), (23, "rot")])
def test_kundenkonzentration(anteil, erwartet):
    f = mit("abhaengigkeiten", groesster_kunde_prozent=(anteil, 2, "23 % des Umsatzes"))
    assert ampel_berechnen("abhaengigkeiten", f, SEITEN)["ampel"] == erwartet


def test_behoerdliche_untersuchung_ist_rot():
    f = mit("rechtliches", behoerdliche_untersuchung=(True, 3, "Das Bundeskartellamt ermittelt"))
    assert ampel_berechnen("rechtliches", f, SEITEN)["ampel"] == "rot"


@pytest.mark.parametrize("anteil, erwartet", [(14.7, "gruen"), (15, "gelb"), (53, "gelb")])
def test_key_audit_matter_schwelle(anteil, erwartet):
    f = mit("bilanzqualitaet", kam_ermessen_prozent_bilanzsumme=(anteil, 3, "Net Debt / EBITDA lag bei 3,4x"))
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


# ---------- Regelwerk v2 ----------
from bausteine.folien import gesamturteil
from bausteine.regeln import beleg_ausreichend

SEITEN_V2 = [
    "Das Eigenkapital ist mit minus 49,3 Mio. € negativ. Die Eigenkapitalquote beträgt 12,7 %.",
    "Der Cashflow aus laufender Geschäftstätigkeit war mit -28,9 Mio. € negativ.",
]


def test_zu_kurzes_zitat_zaehlt_nicht():
    assert not beleg_ausreichend({"wert": True, "zitat": "negativ", "anmerkung": ""}, ist_zahl=False)


def test_zahl_braucht_zahl_im_zitat():
    assert not beleg_ausreichend({"wert": 12.7, "zitat": "Die Eigenkapitalquote beträgt", "anmerkung": ""}, True)
    assert beleg_ausreichend({"wert": 12.7, "zitat": "Die Eigenkapitalquote beträgt 12,7 %", "anmerkung": ""}, True)


def test_ausgeschriebene_zahl_zaehlt():
    f = {"wert": 12, "zitat": "Kein Kunde trägt mehr als rund zwölf Prozent bei", "anmerkung": ""}
    assert beleg_ausreichend(f, True)
    # „einer“ ist kein Zahlwort: ohne Ziffer oder Zahlwort zählt das Zitat nicht
    assert not beleg_ausreichend({"wert": 12, "zitat": "Kein Kunde trägt einen großen Anteil bei", "anmerkung": ""}, True)


def test_gerechnete_zahl_braucht_anmerkung():
    f = {"wert": 9.6, "zitat": "Development costs of EUR 174 m", "anmerkung": ""}
    assert not beleg_ausreichend(f, True)
    f["anmerkung"] = "174 / 1.808 Mio. € Bilanzsumme"
    assert beleg_ausreichend(f, True)


def test_negatives_eigenkapital_ist_rot():
    f = mit("fortbestand", eigenkapital_negativ=(True, 1, "Das Eigenkapital ist mit minus 49,3 Mio. € negativ"))
    assert ampel_berechnen("fortbestand", f, SEITEN_V2)["ampel"] == "rot"


def test_niedrige_eigenkapitalquote_gelb_ausser_finanzdienstleister():
    f = mit("finanzierung", eigenkapitalquote=(12.7, 1, "Die Eigenkapitalquote beträgt 12,7 %"))
    assert ampel_berechnen("finanzierung", f, SEITEN_V2)["ampel"] == "gelb"
    f = mit("finanzierung", eigenkapitalquote=(12.7, 1, "Die Eigenkapitalquote beträgt 12,7 %"),
            finanzdienstleister=(True, 1, "Das Eigenkapital ist mit minus 49,3 Mio. € negativ"))
    assert ampel_berechnen("finanzierung", f, SEITEN_V2)["ampel"] == "gruen"


def test_negativer_operativer_cashflow_gelb():
    f = mit("finanzierung", operativer_cashflow_negativ=(True, 2, "Cashflow aus laufender Geschäftstätigkeit war mit -28,9"))
    assert ampel_berechnen("finanzierung", f, SEITEN_V2)["ampel"] == "gelb"


def test_verlust_schwellen():
    for wert, erwartet in [(20, "gruen"), (30, "gelb"), (60, "rot")]:
        f = mit("fortbestand", verlust_prozent_eigenkapital=(wert, 1, "Die Eigenkapitalquote beträgt 12,7 %"))
        f["verlust_prozent_eigenkapital"]["anmerkung"] = "Beispielrechnung"
        assert ampel_berechnen("fortbestand", f, SEITEN_V2)["ampel"] == erwartet


def test_haeufung_gelber_bereiche():
    g = {"ampel": "gelb"}; gr = {"ampel": "gruen"}
    assert gesamturteil({"a": g, "b": g, "c": gr, "d": gr, "e": gr})[0] == "gruen"
    assert gesamturteil({"a": g, "b": g, "c": g, "d": gr, "e": gr})[0] == "gelb"
