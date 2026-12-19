"""Quality of Earnings light: Die KI liefert nur Zahlen mit Beleg, gerechnet wird im Code."""
import pytest

from bausteine.qoe import berechnen

SEITEN = ["EBITDA 100,0", "Restrukturierung 20,0 Sonstiges 10,0", "Anleihe 500,0 Leasing 50,0 Kasse 150,0 Pensionen 40,0"]


def daten(ebitda=100.0):
    return {
        "einheit": "Mio. EUR", "ebitda_gefunden": True, "ebitda_berichtet": ebitda,
        "ebitda_seite": 1, "ebitda_zitat": "EBITDA 100,0",
        "anpassungen": [
            {"bezeichnung": "Restrukturierung", "betrag": 20.0, "einschaetzung": "nachvollziehbar",
             "kommentar": "", "seite": 2, "zitat": "Restrukturierung 20,0"},
            {"bezeichnung": "Sonstiges", "betrag": 10.0, "einschaetzung": "fraglich",
             "kommentar": "", "seite": 2, "zitat": "Sonstiges 10,0"},
        ],
        "net_debt_posten": [
            {"bezeichnung": "Anleihe", "betrag": 500.0, "art": "finanzschulden", "seite": 3, "zitat": "Anleihe 500,0"},
            {"bezeichnung": "Leasing", "betrag": 50.0, "art": "finanzschulden", "seite": 3, "zitat": "Leasing 50,0"},
            {"bezeichnung": "Kasse", "betrag": 150.0, "art": "liquiditaet", "seite": 3, "zitat": "Kasse 150,0"},
            {"bezeichnung": "Pensionen", "betrag": 40.0, "art": "schuldenaehnlich", "seite": 3, "zitat": "Pensionen 40,0"},
        ],
    }


def test_bereinigtes_und_konservatives_ebitda():
    q = berechnen(daten(), SEITEN)
    assert q["ebitda_bereinigt"] == pytest.approx(130.0)      # alle Bereinigungen
    assert q["ebitda_konservativ"] == pytest.approx(120.0)    # nur nachvollziehbare


def test_net_debt_eng_und_weit():
    q = berechnen(daten(), SEITEN)
    assert q["net_debt_eng"] == pytest.approx(400.0)          # 550 Schulden - 150 Kasse
    assert q["net_debt_weit"] == pytest.approx(440.0)         # + Pensionen


def test_verschuldungsgrad_auf_konservativer_basis():
    q = berechnen(daten(), SEITEN)
    assert q["leverage_weit"] == pytest.approx(440.0 / 120.0)


def test_kein_verschuldungsgrad_bei_negativem_ebitda():
    q = berechnen(daten(ebitda=-80.0), SEITEN)
    assert q["leverage_weit"] is None


def test_belege_werden_geprueft():
    d = daten()
    d["anpassungen"][1]["zitat"] = "steht nirgends"
    q = berechnen(d, SEITEN)
    assert q["ebitda_zitat_geprueft"]
    assert q["anpassungen"][0]["zitat_geprueft"]
    assert not q["anpassungen"][1]["zitat_geprueft"]
