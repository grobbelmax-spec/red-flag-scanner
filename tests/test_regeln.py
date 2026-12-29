"""Gesamturteil, Vorfilter und Formatprüfung der Antworten."""
import json

import pytest

from bausteine.abo_modus import einlesen
from bausteine.folien import gesamturteil
from bausteine.ki_analyse import ANTWORT_SCHEMA
from bausteine.vorfilter import relevante_seiten, relevante_seiten_gruppen


def ampeln(*werte):
    return {f"k{i}": {"ampel": w, "funde": []} for i, w in enumerate(werte)}


@pytest.mark.parametrize("werte, erwartet", [
    (("rot", "rot", "gruen"), "rot"),        # ab 2 roten Bereichen: Hohes Risiko
    (("rot", "gelb", "gelb"), "gelb"),       # genau 1 roter Bereich: Erhöhtes Risiko
    (("gelb", "gelb", "gruen"), "gruen"),    # zwei gelbe Bereiche lösen kein Urteil aus
    (("gelb", "gelb", "gelb"), "gelb"),      # Regelwerk v2: ab drei gelben Bereichen Erhöhtes Risiko
])
def test_gesamturteil(werte, erwartet):
    assert gesamturteil(ampeln(*werte))[0] == erwartet


def test_vorfilter_waehlt_seiten_mit_meisten_treffern():
    seiten = ["nichts", "covenant covenant", "covenant covenant waiver", "waiver"]
    assert relevante_seiten(seiten, ["covenant", "waiver"], max_seiten=2) == [2, 3]


def test_vorfilter_gruppen_bekommen_eigene_plaetze():
    seiten = ["sondereffekte " * 9, "sondereffekte " * 8, "EBITDA"]
    auswahl = relevante_seiten_gruppen(seiten, [["sondereffekte"], ["ebitda"]], je_gruppe=1)
    assert 3 in auswahl


def gueltige_antwort():
    return {"ampel": "rot", "begruendung": "Covenant gebrochen.",
            "funde": [{"beschreibung": "Waiver nötig", "seite": 2, "zitat": "waiver", "schwere": "hoch"}],
            "fragen_management": ["Wie ist der Stand der Refinanzierung?"]}


def schreiben(tmp_path, inhalt):
    (tmp_path / "antworten").mkdir()
    (tmp_path / "antworten" / "finanzierung.json").write_text(json.dumps(inhalt), encoding="utf-8")


def test_gueltige_antwort_wird_eingelesen(tmp_path):
    schreiben(tmp_path, gueltige_antwort())
    assert einlesen(str(tmp_path), "finanzierung", ANTWORT_SCHEMA)["ampel"] == "rot"


def test_unbekannte_ampel_wird_abgelehnt(tmp_path):
    antwort = gueltige_antwort()
    antwort["ampel"] = "orange"
    schreiben(tmp_path, antwort)
    with pytest.raises(ValueError, match="nicht erlaubt"):
        einlesen(str(tmp_path), "finanzierung", ANTWORT_SCHEMA)


def test_zusatzfelder_werden_abgelehnt(tmp_path):
    antwort = gueltige_antwort()
    antwort["funde"][0]["sicherheit"] = 0.9
    schreiben(tmp_path, antwort)
    with pytest.raises(ValueError, match="unbekanntes Feld"):
        einlesen(str(tmp_path), "finanzierung", ANTWORT_SCHEMA)


def test_fehlende_antwort_ergibt_none(tmp_path):
    assert einlesen(str(tmp_path), "finanzierung", ANTWORT_SCHEMA) is None
