"""
Schritt 5: Foliensatz erstellen (PowerPoint)
--------------------------------------------
Macht aus den Ergebnissen einen Foliensatz im Stil eines Due-Diligence-
Berichts: Titel, Executive Summary, Vorgehen, Red-Flag-Übersicht, eine Folie
je roter oder gelber Kategorie, Quality of Earnings, Empfehlung und Anhang.

Aufbau nach dem Top-down-Prinzip: Jeder Folientitel ist die Kernaussage der
Folie (aus den Ergebnissen abgeleitet), darunter folgen Begründung, Regeln und
Belege. Alle Folien nutzen dasselbe Raster (gleiche Ränder, gleiche Oberkante
des Inhalts, linke Spalte 8,0 Zoll, rechte Spalte 3,73 Zoll).

Die .pptx-Datei lässt sich in PowerPoint, Keynote oder Google Slides öffnen
und weiter bearbeiten. Alle Texte kommen aus den Ergebnissen, hier wird
nichts erfunden. Die Gesamteinschätzung folgt einer festen Regel
(Anzahl roter Kategorien), siehe gesamturteil().
"""

import re
from datetime import date

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# Farben: dunkles Petrol als Hauptfarbe, Grautöne, eigene Ampelfarben
PETROL = RGBColor(0x00, 0x4D, 0x4D)
PETROL_HELL = RGBColor(0xE6, 0xF0, 0xF0)
PETROL_MITTEL = RGBColor(0xB8, 0xD4, 0xD4)
AKZENT = RGBColor(0x2E, 0xB8, 0x72)
DUNKEL = RGBColor(0x26, 0x2B, 0x2E)
GRAU = RGBColor(0x6B, 0x72, 0x76)
LINIE = RGBColor(0xD5, 0xD9, 0xDB)
WEISS = RGBColor(0xFF, 0xFF, 0xFF)
AMPEL_FARBE = {"rot": RGBColor(0xD6, 0x3B, 0x3B), "gelb": RGBColor(0xF0, 0xA8, 0x20),
               "gruen": RGBColor(0x2E, 0xA0, 0x5A), "keine_angaben": RGBColor(0xA8, 0xAE, 0xB2)}
AMPEL_TEXT = {"rot": "Rot", "gelb": "Gelb", "gruen": "Grün", "keine_angaben": "Keine Angaben"}
AMPEL_RANG = {"rot": 0, "gelb": 1, "keine_angaben": 2, "gruen": 3}
SCHWERE_FARBE = {"hoch": AMPEL_FARBE["rot"], "mittel": AMPEL_FARBE["gelb"], "niedrig": AMPEL_FARBE["keine_angaben"]}
SCHWERE_RANG = {"hoch": 0, "mittel": 1, "niedrig": 2}
SCHRIFT = "Calibri"

BREITE, HOEHE = Inches(13.333), Inches(7.5)

# Raster in Zoll: gleiche Werte auf allen Folien
LX = 0.6                  # linker Rand
VOLL = 12.133             # Inhaltsbreite (rechter Rand ebenfalls 0,6)
LW = 8.0                  # linke Spalte
RX, RW = 9.0, 3.733       # rechte Spalte
OBEN = 1.85               # Oberkante des Inhalts
UNTEN = 6.75              # Unterkante des Inhalts
RAND = Inches(LX)


def I(zoll: float) -> int:
    return Inches(zoll)


# ---------- Text-Helfer ----------

def _zahl(wert: float, nachkomma: int = 1) -> str:
    """Deutsche Zahlenschreibweise: 1.384,9 (Minus als echtes Minuszeichen)"""
    text = f"{wert:,.{nachkomma}f}"
    return text.replace(",", "X").replace(".", ",").replace("X", ".").replace("-", "−")


_ABKUERZUNGEN = {"mio", "mrd", "tsd", "nr", "ca", "bzw", "vgl", "abs", "ziff", "dr", "prof", "st", "z", "b", "u",
                 "a", "inkl", "ggf", "rd", "gem", "lt"}


_MONATE = r"(Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\b"


def _saetze(text: str) -> list[str]:
    """Zerlegt Text in Sätze; Abkürzungen wie „Mio. €“ oder „z. B.“ beenden keinen Satz."""
    text = " ".join(str(text).split())
    saetze, anfang = [], 0
    for treffer in re.finditer(r"([A-Za-zÄÖÜäöüß0-9)%€\]]+)\. (?=[A-ZÄÖÜ„\"(])", text):
        wort = treffer.group(1)
        if wort.lower() in _ABKUERZUNGEN or (len(wort) == 1 and wort.isalpha()):
            continue
        if wort.isdigit() and re.match(_MONATE, text[treffer.end():]):   # Datum wie „31. August 2023“
            continue
        saetze.append(text[anfang:treffer.end() - 1].strip())
        anfang = treffer.end()
    rest = text[anfang:].strip()
    if rest:
        saetze.append(rest)
    return [s if s.endswith((".", "!", "?")) else s + "." for s in saetze if s]


def _kernsatz(text: str) -> str:
    """Die Kernaussage einer Begründung: der erste Satz mit einer Zahl, sonst der erste Satz."""
    saetze = _saetze(text)
    if not saetze:
        return ""
    for satz in saetze:
        if re.search(r"\d", satz):
            return satz
    return saetze[0]


def _ohne(text: str, satz: str) -> str:
    """Begründung ohne den Satz, der schon im Titel steht."""
    return " ".join(s for s in _saetze(text) if s != satz)


def _kurzname(name: str) -> str:
    """„Finanzierung und Covenants“ → „Finanzierung“, „Fortbestand (Going Concern)“ → „Fortbestand“"""
    return name.split(" (")[0].split(" und ")[0].strip()


def _aufzaehlung(teile: list[str]) -> str:
    return teile[0] if len(teile) == 1 else ", ".join(teile[:-1]) + " und " + teile[-1]


def _zeilen(text, breite: float, groesse: float, fett: bool = False) -> int:
    """Schätzt, wie viele Zeilen ein Text in einem Feld der Breite (Zoll) braucht (Calibri)."""
    zeichen = max(8, int((breite - 0.1) * 72 / (groesse * (0.53 if fett else 0.49))))
    anzahl = 0
    for absatz in (text if isinstance(text, list) else [text]):
        if isinstance(absatz, list):
            absatz = "".join(t for t, *_ in absatz)
        laenge, zeilen = 0, 1
        for wort in str(absatz).split():
            if laenge == 0:
                laenge = len(wort)
            elif laenge + 1 + len(wort) <= zeichen:
                laenge += 1 + len(wort)
            else:
                zeilen, laenge = zeilen + 1, len(wort)
        anzahl += zeilen
    return anzahl


def _hoehe(text, breite: float, groesse: float, fett: bool = False) -> float:
    """Geschätzte Höhe in Zoll (Zeilenabstand 1,2, Absatzabstand 4 pt, Innenränder)."""
    absaetze = len(text) if isinstance(text, list) else 1
    return _zeilen(text, breite, groesse, fett) * groesse * 1.2 / 72 + (absaetze - 1) * 4 / 72 + 0.08


def _text(folie, x, y, b, h, text, groesse=12, farbe=DUNKEL, fett=False, ausrichtung=PP_ALIGN.LEFT,
          anker=MSO_ANCHOR.TOP, kursiv=False):
    """Setzt ein Textfeld (Maße in Zoll). text: String, Liste von Absätzen oder Absatz als Liste
    von (Text, fett[, Farbe])-Teilen für gemischte Formatierung."""
    feld = folie.shapes.add_textbox(I(x), I(y), I(b), I(h))
    rahmen = feld.text_frame
    rahmen.word_wrap = True
    rahmen.auto_size = MSO_AUTO_SIZE.NONE
    rahmen.vertical_anchor = anker
    rahmen.margin_left = rahmen.margin_right = Inches(0.05)
    rahmen.margin_top = rahmen.margin_bottom = Inches(0.03)
    absaetze = text if isinstance(text, list) else [text]
    for i, inhalt in enumerate(absaetze):
        absatz = rahmen.paragraphs[0] if i == 0 else rahmen.add_paragraph()
        absatz.alignment = ausrichtung
        teile = inhalt if isinstance(inhalt, list) else [(inhalt, fett)]
        for teil in teile:
            lauf = absatz.add_run()
            lauf.text = teil[0]
            lauf.font.name, lauf.font.size, lauf.font.bold = SCHRIFT, Pt(groesse), teil[1]
            lauf.font.italic = kursiv
            lauf.font.color.rgb = teil[2] if len(teil) > 2 else farbe
        if i > 0:
            absatz.space_before = Pt(4)
    return feld


def _ohne_stil(form):
    """Entfernt die Design-Vorgabe (Schatten, Effekte) des Standard-Themes; Farben sind explizit gesetzt."""
    stil = form._element.find(qn("p:style"))
    if stil is not None:
        form._element.remove(stil)


def _form(folie, art, x, y, b, h, fuellung, linie=None):
    form = folie.shapes.add_shape(art, I(x), I(y), I(b), I(h))
    form.fill.solid()
    form.fill.fore_color.rgb = fuellung
    if linie is None:
        form.line.fill.background()
    else:
        form.line.color.rgb = linie
        form.line.width = Pt(0.75)
    _ohne_stil(form)
    return form


def _linie(folie, x1, y1, x2, y2, farbe=LINIE, staerke=0.75):
    linie = folie.shapes.add_connector(1, I(x1), I(y1), I(x2), I(y2))
    linie.line.color.rgb, linie.line.width = farbe, Pt(staerke)
    _ohne_stil(linie)
    return linie


def _punkt(folie, x, y, ampel, groesse=0.2):
    return _form(folie, MSO_SHAPE.OVAL, x, y, groesse, groesse, AMPEL_FARBE[ampel])


def _kopf(folie, x, y, b, text, farbe=PETROL):
    """Abschnittsüberschrift in Versalien mit feiner Linie darunter."""
    _text(folie, x, y, b, 0.28, text.upper(), 10, farbe, True)
    _linie(folie, x + 0.05, y + 0.3, x + b - 0.05, y + 0.3, LINIE)
    return y + 0.4


def _inhaltsfolie(praes, rubrik, titel, firma, jahr, nummer, ampel=None):
    """Leere Folie mit Rubrik (Tracker), Aktionstitel, Trennlinie und Fußzeile.
    Der Titel beginnt auf allen Folien auf derselben Höhe; lange Titel werden kleiner gesetzt."""
    folie = praes.slides.add_slide(praes.slide_layouts[6])
    _form(folie, MSO_SHAPE.RECTANGLE, 0, 0, 0.12, 7.5, PETROL)
    x_rubrik = LX
    if ampel:
        _punkt(folie, LX + 0.05, 0.4, ampel, 0.16)
        x_rubrik = LX + 0.27
    _text(folie, x_rubrik, 0.32, VOLL - (x_rubrik - LX), 0.3, rubrik.upper(), 10, GRAU, True)
    groesse = 22
    while groesse > 16 and _zeilen(titel, VOLL, groesse, True) > 2:
        groesse -= 1
    _text(folie, LX, 0.6, VOLL, 0.95, titel, groesse, PETROL, True)
    _linie(folie, LX, 1.6, LX + VOLL, 1.6, LINIE, 1)
    _text(folie, LX, 7.05, 10.5, 0.3,
          f"{firma} · Geschäftsbericht {jahr} · Outside-in-Screening auf Basis öffentlicher Informationen, "
          "ersetzt keine Due Diligence", 9, GRAU)
    _text(folie, LX + VOLL - 0.6, 7.05, 0.6, 0.3, str(nummer), 9, GRAU, ausrichtung=PP_ALIGN.RIGHT)
    return folie


def gesamturteil(ergebnisse: dict) -> tuple[str, str]:
    """Feste Regel statt Bauchgefühl: wie viele Kategorien sind rot?"""
    rot = sum(1 for e in ergebnisse.values() if e["ampel"] == "rot")
    gelb = sum(1 for e in ergebnisse.values() if e["ampel"] == "gelb")
    if rot >= 2:
        return "rot", "Hohes Risiko: Vor jedem weiteren Prozessschritt ist eine vertiefte Due Diligence nötig."
    if rot == 1:
        return "gelb", "Erhöhtes Risiko: Die rote Kategorie gezielt vertieft prüfen."
    # Regelwerk v2: Häufung – drei oder mehr gelbe Bereiche zählen wie ein roter
    if gelb >= 3:
        return "gelb", "Erhöhtes Risiko: Gelbe Warnsignale in mehreren Bereichen; gezielt vertieft prüfen."
    return "gruen", "Keine wesentlichen Red Flags im öffentlichen Bericht. Übliche Due Diligence genügt."


def _hauptfund(erg: dict) -> dict | None:
    """Der wichtigste Fund einer Kategorie: zuerst 'hoch', sonst der erste."""
    for schwere in ("hoch", "mittel", "niedrig"):
        for fund in erg["funde"]:
            if fund["schwere"] == schwere:
                return fund
    return None


def _urteil_teile(urteil: str) -> tuple[str, str]:
    """„Hohes Risiko: Vor jedem …“ → („Hohes Risiko“, „Vor jedem …“)"""
    if ":" in urteil:
        stufe, rest = urteil.split(":", 1)
        return stufe.strip(), rest.strip()
    saetze = _saetze(urteil)
    return saetze[0].rstrip("."), " ".join(saetze[1:])


def _sortiert(ergebnisse: dict) -> list[tuple[str, dict]]:
    """Prüfbereiche nach Ampel (rot zuerst), sonst in Katalog-Reihenfolge."""
    return sorted(ergebnisse.items(), key=lambda kv: AMPEL_RANG.get(kv[1]["ampel"], 2))


def _beleg(fund: dict) -> tuple[str, RGBColor]:
    if fund.get("zitat_geprueft"):
        return f"S. {fund['seite']} · Zitat geprüft ✓", GRAU
    return f"S. {fund['seite']} · Zitat nicht gefunden ⚠", AMPEL_FARBE["rot"]


# ---------- die einzelnen Folien ----------

def _titelfolie(praes, firma, jahr, modus, ergebnisse):
    folie = praes.slides.add_slide(praes.slide_layouts[6])
    _form(folie, MSO_SHAPE.RECTANGLE, 0, 0, 5.2, 7.5, PETROL)
    _form(folie, MSO_SHAPE.RECTANGLE, 5.2, 0, 0.12, 7.5, AKZENT)
    _text(folie, 0.7, 2.3, 4.2, 0.5, "RED-FLAG-SCREENING", 14, AKZENT, True)
    _text(folie, 0.7, 2.8, 4.2, 1.5, firma, 40, WEISS, True)
    _text(folie, 0.7, 4.3, 4.2, 0.5, f"Geschäftsbericht {jahr}", 18, WEISS)
    _text(folie, 6.0, 2.3, 6.7, 1.4, "Outside-in-Vorprüfung auf Due-Diligence-Warnsignale", 28, PETROL, True)
    farbe, urteil = gesamturteil(ergebnisse)
    stufe, _ = _urteil_teile(urteil)
    _punkt(folie, 6.05, 3.93, farbe, 0.26)
    _text(folie, 6.4, 3.85, 6.3, 0.45, f"Gesamturteil: {stufe}", 16, DUNKEL, True)
    _text(folie, 6.0, 4.55, 6.7, 1.2,
          ["Grundlage: veröffentlichter Geschäftsbericht. Jeder Fund ist mit Seitenzahl und wörtlichem Zitat "
           "belegt; die Ampeln berechnet der Code nach festen Regeln.", f"Erstellt am {date.today():%d.%m.%Y}"],
          13, GRAU)
    if modus == "demo":
        _text(folie, 6.0, 5.8, 6.7, 0.6, "DEMO ohne KI: Ampeln beruhen nur auf Stichwort-Treffern.", 13,
              AMPEL_FARBE["rot"], True)


def _summary_titel(ergebnisse, katalog, stufe):
    rot = [_kurzname(katalog[s]["name"]) for s, e in ergebnisse.items() if e["ampel"] == "rot"]
    gelb = [_kurzname(katalog[s]["name"]) for s, e in ergebnisse.items() if e["ampel"] == "gelb"]
    if rot:
        return f"{stufe}: Rote Warnsignale bei {_aufzaehlung(rot)}"
    if len(gelb) >= 3:
        return f"{stufe}: Gelbe Warnsignale in {len(gelb)} von {len(ergebnisse)} Prüfbereichen"
    if gelb:
        return f"Keine roten Warnsignale; gelbe Hinweise bei {_aufzaehlung(gelb)}"
    return f"Keine wesentlichen Warnsignale in {len(ergebnisse)} Prüfbereichen"


def _kennzahlen(qoe: dict) -> list[tuple[str, str]]:
    werte = [("EBITDA laut Bericht", _zahl(qoe["ebitda_berichtet"])),
             ("EBITDA konservativ bereinigt", _zahl(qoe["ebitda_konservativ"]))]
    if abs(qoe["net_debt_eng"] - qoe["net_debt_weit"]) < 0.05:
        werte.append(("Net Debt", _zahl(qoe["net_debt_eng"])))
    else:
        werte += [("Net Debt (eng)", _zahl(qoe["net_debt_eng"])),
                  ("Net Debt (weit, inkl. schuldenähnlich)", _zahl(qoe["net_debt_weit"]))]
    if qoe.get("leverage_weit"):
        werte.append(("Verschuldungsgrad (weit)", f"{_zahl(qoe['leverage_weit'])}x"))
    elif qoe["ebitda_konservativ"] <= 0:
        werte.append(("Verschuldungsgrad", "nicht berechenbar, EBITDA negativ"))
    else:
        werte.append(("Verschuldungsgrad", "n. a."))
    return werte


def _executive_summary(praes, firma, jahr, ergebnisse, katalog, qoe, nummer):
    farbe, urteil = gesamturteil(ergebnisse)
    stufe, empfehlung = _urteil_teile(urteil)
    folie = _inhaltsfolie(praes, "Executive Summary", _summary_titel(ergebnisse, katalog, stufe), firma, jahr, nummer)
    # Gesamturteil als Band über die volle Breite
    _form(folie, MSO_SHAPE.RECTANGLE, LX, OBEN, VOLL, 0.6, PETROL_HELL)
    _form(folie, MSO_SHAPE.RECTANGLE, LX, OBEN, 0.1, 0.6, AMPEL_FARBE[farbe])
    _text(folie, LX + 0.25, OBEN, 8.6, 0.6, [[(f"Gesamturteil: {stufe}.  ", True), (empfehlung, False)]], 13,
          anker=MSO_ANCHOR.MIDDLE)
    zaehler = " · ".join(f"{sum(1 for e in ergebnisse.values() if e['ampel'] == a)} {AMPEL_TEXT[a].lower()}"
                         for a in ("rot", "gelb", "gruen"))
    _text(folie, RX, OBEN, RW - 0.2, 0.6, zaehler, 12, GRAU, True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE)
    # eine Zeile je Prüfbereich, rot zuerst
    y0 = OBEN + 0.8
    zeile = (UNTEN - y0) / max(len(ergebnisse), 1)
    for i, (schluessel, erg) in enumerate(_sortiert(ergebnisse)):
        y = y0 + i * zeile
        _punkt(folie, LX + 0.05, y + 0.1, erg["ampel"])
        _text(folie, LX + 0.35, y + 0.03, 2.35, zeile - 0.06, katalog[schluessel]["name"], 12, DUNKEL, True)
        kern = _kernsatz(erg["begruendung"]) or "–"
        groesse = 11 if _hoehe(kern, 5.2, 11) <= zeile - 0.06 else 10
        _text(folie, LX + 2.8, y + 0.03, 5.2, zeile - 0.06, kern, groesse, DUNKEL)
        if i < len(ergebnisse) - 1:
            _linie(folie, LX, y + zeile, LX + LW, y + zeile)
    # Kennzahlen rechts, gleiche Ober- und Unterkante wie die Zeilen
    _form(folie, MSO_SHAPE.RECTANGLE, RX, y0, RW, UNTEN - y0, PETROL)
    if qoe and qoe.get("ebitda_gefunden"):
        _text(folie, RX + 0.25, y0 + 0.15, RW - 0.5, 0.3, "KENNZAHLEN · QoE LIGHT", 11, AKZENT, True)
        werte = _kennzahlen(qoe)
        schritt = (UNTEN - y0 - 0.95) / len(werte)
        yy = y0 + 0.6
        for name, wert in werte:
            _text(folie, RX + 0.25, yy, RW - 0.5, 0.28, name, 10, PETROL_MITTEL)
            lang = len(wert) > 12
            _text(folie, RX + 0.25, yy + 0.24, RW - 0.5, 0.45, wert, 12 if lang else 20, WEISS, True)
            yy += schritt
        _text(folie, RX + 0.25, UNTEN - 0.38, RW - 0.5, 0.28, f"in {qoe.get('einheit', '')}", 9, PETROL_MITTEL)
    else:
        _text(folie, RX + 0.25, y0 + 0.15, RW - 0.5, 1, "Keine QoE-Auswertung in diesem Lauf.", 12, WEISS)


def _vorgehen(praes, firma, jahr, katalog, nummer):
    folie = _inhaltsfolie(praes, "Methodik",
                          "Vorgehen: Die KI liefert belegte Fakten, die Ampel berechnet der Code nach festen Regeln",
                          firma, jahr, nummer)
    schritte = [("1  Lesen", "Geschäftsbericht seitenweise einlesen"),
                ("2  Vorfiltern", "Pro Prüfbereich die relevantesten Seiten über Suchbegriffe finden"),
                ("3  Fakten", "KI beantwortet feste Faktenfragen, jeweils mit Seite und wörtlichem Zitat"),
                ("4  Prüfen", "Code prüft jedes Zitat im Bericht und berechnet die Ampel nach festen Regeln")]
    b = (VOLL - 3 * 0.06) / 4
    for i, (titel, text) in enumerate(schritte):
        x = LX + i * (b + 0.06)
        form = _form(folie, MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON, x, OBEN, b, 0.7, PETROL)
        form.text_frame.text = titel
        form.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        lauf = form.text_frame.paragraphs[0].runs[0]
        lauf.font.name, lauf.font.size, lauf.font.bold, lauf.font.color.rgb = SCHRIFT, Pt(14), True, WEISS
        _text(folie, x + 0.3, OBEN + 0.8, b - 0.6, 0.8, text, 11, DUNKEL, ausrichtung=PP_ALIGN.CENTER)
    # Prüfbereiche links, Grenzen rechts: gleiche Oberkante
    y_ab = 3.65
    y = _kopf(folie, LX, y_ab, LW, "Prüfbereiche (austauschbarer Prüfkatalog) und je eine Leitfrage")
    zeile = (UNTEN - y) / max(len(katalog), 1)
    for i, kat in enumerate(katalog.values()):
        yy = y + i * zeile
        _text(folie, LX, yy, 2.5, zeile, kat["name"], 11, DUNKEL, True)
        frage = kat["pruefpunkte"][0]
        _text(folie, LX + 2.6, yy, LW - 2.6, zeile, frage, 11 if _hoehe(frage, LW - 2.6, 11) <= zeile else 10, DUNKEL)
    _form(folie, MSO_SHAPE.RECTANGLE, RX, y_ab, RW, UNTEN - y_ab, PETROL_HELL)
    _text(folie, RX + 0.2, y_ab + 0.12, RW - 0.4, 0.3, "GRENZEN", 10, PETROL, True)
    _text(folie, RX + 0.2, y_ab + 0.5, RW - 0.4, UNTEN - y_ab - 0.6,
          ["Nur öffentliche Informationen, kein Datenraum.",
           "Was nicht im Bericht steht, findet das Tool nicht.",
           "Ein Fakt zählt nur, wenn sein Zitat auf der genannten Seite gefunden wird.",
           "Ergebnis ist ein Screening vor der Due Diligence, kein Ersatz dafür."], 11, DUNKEL)


def _uebersicht(praes, firma, jahr, ergebnisse, katalog, nummer):
    alle = [f for e in ergebnisse.values() for f in e["funde"]]
    hoch = sum(1 for f in alle if f["schwere"] == "hoch")
    if alle:
        titel = (f"Red-Flag-Übersicht: {len(alle)} belegte {'Fund' if len(alle) == 1 else 'Funde'}, "
                 f"{hoch} davon mit hoher Schwere")
    else:
        titel = "Red-Flag-Übersicht: Keine belegten Funde in den geprüften Seiten"
    folie = _inhaltsfolie(praes, "Übersicht", titel, firma, jahr, nummer)
    regeln_da = any("ausloeser" in e for e in ergebnisse.values())
    spalten = [("Prüfbereich", 2.7), ("Ampel", 0.95), ("Funde", 0.75), ("Wichtigster Fund", 4.45)]
    spalten += [("Ausgelöste Regel", 2.68)] if regeln_da else []
    spalten += [("Seite", VOLL - sum(b for _, b in spalten))]
    zeilen = len(ergebnisse) + 1
    zh = min(0.8, (UNTEN - OBEN - 0.45 - 0.45) / max(len(ergebnisse), 1))
    form = folie.shapes.add_table(zeilen, len(spalten), RAND, I(OBEN), I(VOLL), I(0.45 + zh * len(ergebnisse)))
    tabelle = form.table
    for i, (_, breite) in enumerate(spalten):
        tabelle.columns[i].width = I(breite)
    tabelle.rows[0].height = I(0.45)
    for r in range(1, zeilen):
        tabelle.rows[r].height = I(zh)

    def zelle(r, c, text, fett=False, farbe=DUNKEL, hintergrund=WEISS, groesse=11, mitte=False):
        z = tabelle.cell(r, c)
        z.fill.solid()
        z.fill.fore_color.rgb = hintergrund
        z.vertical_anchor = MSO_ANCHOR.MIDDLE
        z.margin_left = z.margin_right = Inches(0.08)
        z.text = text
        absatz = z.text_frame.paragraphs[0]
        if mitte:
            absatz.alignment = PP_ALIGN.CENTER
        lauf = absatz.runs[0]
        lauf.font.name, lauf.font.size, lauf.font.bold, lauf.font.color.rgb = SCHRIFT, Pt(groesse), fett, farbe

    for c, (name, _) in enumerate(spalten):
        zelle(0, c, name, True, WEISS, PETROL, 11, mitte=name in ("Ampel", "Funde", "Seite"))
    for r, (schluessel, erg) in enumerate(_sortiert(ergebnisse), start=1):
        hintergrund = PETROL_HELL if r % 2 == 0 else WEISS
        fund = _hauptfund(erg)
        werte = [(katalog[schluessel]["name"], True, DUNKEL, hintergrund, 11, False),
                 (AMPEL_TEXT[erg["ampel"]], True, WEISS, AMPEL_FARBE[erg["ampel"]], 11, True),
                 (str(len(erg["funde"])), False, DUNKEL, hintergrund, 11, True),
                 (fund["beschreibung"] if fund else "–", False, DUNKEL, hintergrund, 10, False)]
        if regeln_da:
            regeln = [t for _, t in erg.get("ausloeser", [])]
            text = (regeln[0] + (f" (+{len(regeln) - 1} weitere)" if len(regeln) > 1 else "")) if regeln else "–"
            werte.append((text, False, DUNKEL, hintergrund, 10, False))
        werte.append((str(fund["seite"]) if fund else "–", False, DUNKEL, hintergrund, 11, True))
        for c, (text, fett, farbe, hg, groesse, mitte) in enumerate(werte):
            zelle(r, c, text, fett, farbe, hg, groesse, mitte)
    y = OBEN + 0.45 + zh * len(ergebnisse) + 0.15
    _text(folie, LX, y, VOLL, 0.3, "Sortiert nach Ampel. Rote und gelbe Bereiche folgen je auf einer eigenen Folie, "
          "alle Belegstellen im Anhang.", 10, GRAU)


def _kategoriefolie(praes, firma, jahr, name, erg, nummer, lfd, gesamt):
    kern = _kernsatz(erg["begruendung"]) or name
    rubrik = f"Vertiefung {lfd}/{gesamt} · {name} · Ampel {AMPEL_TEXT[erg['ampel']]}"
    folie = _inhaltsfolie(praes, rubrik, kern, firma, jahr, nummer, erg["ampel"])
    y = OBEN
    # 1) Einordnung: übrige Sätze der Begründung
    rest = _ohne(erg["begruendung"], kern)
    if rest:
        y = _kopf(folie, LX, y, LW, "Einordnung")
        h = max(0.5, _hoehe(rest, LW - 0.35, 12) + 0.12)
        _form(folie, MSO_SHAPE.RECTANGLE, LX, y, LW, h, PETROL_HELL)
        _form(folie, MSO_SHAPE.RECTANGLE, LX, y, 0.08, h, AMPEL_FARBE[erg["ampel"]])
        _text(folie, LX + 0.22, y, LW - 0.3, h, rest, 12, DUNKEL, anker=MSO_ANCHOR.MIDDLE)
        y += h + 0.2
    # 2) Ausgelöste Regeln: zeigen, warum die Ampel so steht
    if erg.get("ausloeser"):
        y = _kopf(folie, LX, y, LW, f"Ausgelöste Regeln → Ampel {AMPEL_TEXT[erg['ampel']]}")
        for stufe, text in erg["ausloeser"]:
            _punkt(folie, LX + 0.07, y + 0.08, stufe, 0.15)
            _text(folie, LX + 0.32, y, LW - 0.4, 0.3, text, 11, DUNKEL)
            y += 0.28
        y += 0.17
    # 3) Belege aus dem Bericht
    funde = sorted(erg["funde"], key=lambda f: SCHWERE_RANG.get(f["schwere"], 2))
    y = _kopf(folie, LX, y, LW, "Belege aus dem Bericht")
    gezeigt = 0
    for fund in funde:
        zitat = f"„{' '.join(fund['zitat'].split())}“"
        h_titel = _hoehe(fund["beschreibung"], LW - 2.2, 11, True)
        h = 0.1 + h_titel + _hoehe(zitat, LW - 0.4, 10)
        if y + h > UNTEN + 0.12:
            break
        _form(folie, MSO_SHAPE.RECTANGLE, LX, y, LW, h, WEISS, LINIE)
        _form(folie, MSO_SHAPE.RECTANGLE, LX, y, 0.08, h, SCHWERE_FARBE[fund["schwere"]])
        _text(folie, LX + 0.2, y + 0.05, LW - 2.2, h_titel, fund["beschreibung"], 11, DUNKEL, True)
        beleg, farbe = _beleg(fund)
        _text(folie, LX + LW - 2.05, y + 0.06, 1.95, 0.3, beleg, 9, farbe, ausrichtung=PP_ALIGN.RIGHT)
        _text(folie, LX + 0.2, y + 0.03 + h_titel, LW - 0.4, h - h_titel - 0.05, zitat, 10, GRAU, kursiv=True)
        y += h + 0.12
        gezeigt += 1
    if not funde:
        _text(folie, LX, y, LW, 0.4, "Keine Funde in den geprüften Seiten.", 11, GRAU)
        y += 0.5
    elif gezeigt < len(funde):
        weitere = len(funde) - gezeigt
        _text(folie, LX, y - 0.05, LW, 0.3, f"+ {weitere} weitere{'r' if weitere == 1 else ''} "
              f"Fund{'' if weitere == 1 else 'e'} im Anhang", 9, GRAU)
        y += 0.3
    else:
        y -= 0.12
    # Fragen an das Management rechts: gleiche Ober- und Unterkante wie die linke Spalte
    fragen = erg["fragen_management"][:4] or ["–"]
    absaetze = [f"{i}. {f}" for i, f in enumerate(fragen, start=1)] if fragen != ["–"] else fragen
    unten = max(y, OBEN + 0.55 + _hoehe(absaetze, RW - 0.4, 12) + 0.2, OBEN + 2.6)
    _form(folie, MSO_SHAPE.RECTANGLE, RX, OBEN, RW, unten - OBEN, PETROL_HELL)
    _text(folie, RX + 0.2, OBEN + 0.1, RW - 0.4, 0.3, "FRAGEN AN DAS MANAGEMENT", 10, PETROL, True)
    _text(folie, RX + 0.2, OBEN + 0.5, RW - 0.4, unten - OBEN - 0.6, absaetze, 12, DUNKEL)


def _bruecke(folie, x, y, b, h, schritte, einheit, titel):
    """Zeichnet eine Brücke (Wasserfall) aus Rechtecken, auch mit negativen Werten.
    schritte: Liste von (Beschriftung, Wert, 'summe' oder 'delta')."""
    _kopf(folie, x, y, b, f"{titel} (in {einheit})")
    y_oben, hoehe = y + 0.85, h - 1.75
    stand, punkte = 0.0, []
    for name, wert, art in schritte:      # erst alle Stände berechnen, um die Skala zu finden
        start, ende = (0.0, wert) if art == "summe" else (stand, stand + wert)
        stand = ende
        punkte.append((name, wert, art, start, ende))
    werte = [0.0] + [p[3] for p in punkte] + [p[4] for p in punkte]
    hoch, tief = max(werte), min(werte)
    skala = hoehe / (hoch - tief) if hoch != tief else 0

    def y_von(wert):
        return y_oben + (hoch - wert) * skala

    spalte = b / len(punkte)
    _linie(folie, x, y_von(0), x + b, y_von(0), GRAU)
    for i, (name, wert, art, start, ende) in enumerate(punkte):
        oben, unten = y_von(max(start, ende)), y_von(min(start, ende))
        farbe = PETROL if art == "summe" else (AKZENT if wert >= 0 else AMPEL_FARBE["rot"])
        _form(folie, MSO_SHAPE.RECTANGLE, x + i * spalte + spalte * 0.18, oben, spalte * 0.64, max(unten - oben, 0.03),
              farbe)
        vorzeichen = "+" if art == "delta" and wert > 0 else ""
        nach_unten = wert < 0
        _text(folie, x + i * spalte, unten + 0.02 if nach_unten else oben - 0.3, spalte, 0.28,
              f"{vorzeichen}{_zahl(wert)}", 11, DUNKEL, True, PP_ALIGN.CENTER)
        _text(folie, x + i * spalte, y_oben + hoehe + 0.35, spalte, 0.55, name, 9, GRAU, ausrichtung=PP_ALIGN.CENTER)


def _kachel(folie, x, y, b, h, titel, wert, einheit, quelle, zitat, hinweis):
    """Große Kennzahl mit Beleg, wenn es nichts zu überleiten gibt."""
    _kopf(folie, x, y, b, titel)
    _form(folie, MSO_SHAPE.RECTANGLE, x, y + 0.45, b, h - 0.45, WEISS, LINIE)
    _text(folie, x + 0.25, y + 0.65, b - 0.5, 0.75, [[(wert, True), (f"  {einheit}", False, GRAU)]], 36, PETROL)
    yy = y + 1.55
    if quelle:
        _text(folie, x + 0.25, yy, b - 0.5, 0.28, quelle, 9, GRAU)
        yy += 0.3
    if zitat:
        _text(folie, x + 0.25, yy, b - 0.5, 0.5, f"„{zitat}“", 10, GRAU, kursiv=True)
        yy += 0.5
    _text(folie, x + 0.25, yy + 0.1, b - 0.5, y + h - yy - 0.2, hinweis, 11, DUNKEL)


def _qoe_folie(praes, firma, jahr, qoe, nummer):
    einheit = qoe.get("einheit", "")
    if qoe.get("leverage_weit"):
        titel = f"Quality of Earnings light: Verschuldungsgrad (weit) von {_zahl(qoe['leverage_weit'])}x"
    elif qoe["ebitda_konservativ"] <= 0 < qoe["net_debt_weit"]:
        titel = (f"Quality of Earnings light: EBITDA negativ ({_zahl(qoe['ebitda_konservativ'])} {einheit}) "
                 f"bei Net Debt von {_zahl(qoe['net_debt_weit'])} {einheit}")
    else:
        titel = "Quality of Earnings light: EBITDA-Überleitung und Net Debt"
    folie = _inhaltsfolie(praes, "Quality of Earnings light", titel, firma, jahr, nummer)
    halb = (VOLL - 0.4) / 2
    h = 3.35
    # EBITDA: Brücke, wenn es belegte Bereinigungen gibt, sonst Kennzahl mit Beleg
    nachvollziehbar = [a for a in qoe["anpassungen"] if a["einschaetzung"] == "nachvollziehbar"]
    if nachvollziehbar:
        schritte = [("EBITDA laut Bericht", qoe["ebitda_berichtet"], "summe")]
        schritte += [(a["bezeichnung"], a["betrag"], "delta") for a in nachvollziehbar]
        schritte.append(("EBITDA konservativ", qoe["ebitda_konservativ"], "summe"))
        _bruecke(folie, LX, OBEN, halb, h, schritte, einheit, "EBITDA-Überleitung")
    else:
        quelle = (f"S. {qoe['ebitda_seite']} · Zitat geprüft ✓" if qoe.get("ebitda_zitat_geprueft")
                  else (f"S. {qoe['ebitda_seite']}" if qoe.get("ebitda_seite") else ""))
        _kachel(folie, LX, OBEN, halb, h, "EBITDA laut Bericht", _zahl(qoe["ebitda_berichtet"]), einheit, quelle,
                " ".join(qoe.get("ebitda_zitat", "").split()),
                "Keine Bereinigung mit Beleg als nachvollziehbar eingestuft; das konservativ bereinigte EBITDA "
                f"bleibt bei {_zahl(qoe['ebitda_konservativ'])} {einheit}.")
    # Net Debt: Brücke bei mehreren Posten, sonst Kennzahl mit Beleg
    posten = qoe["net_debt_posten"]
    x2 = LX + halb + 0.4
    if len(posten) > 1:
        nd = [(p["bezeichnung"], p["betrag"] if p["art"] != "liquiditaet" else -p["betrag"], "delta")
              for p in posten if p["art"] != "schuldenaehnlich"]
        nd.append(("Net Debt eng", qoe["net_debt_eng"], "summe"))
        nd += [(p["bezeichnung"], p["betrag"], "delta") for p in posten if p["art"] == "schuldenaehnlich"]
        nd.append(("Net Debt weit", qoe["net_debt_weit"], "summe"))
        _bruecke(folie, x2, OBEN, halb, h, nd, einheit, "Net-Debt-Überleitung")
    else:
        p = posten[0] if posten else {}
        quelle = (f"S. {p['seite']} · Zitat geprüft ✓" if p.get("zitat_geprueft")
                  else (f"S. {p['seite']}" if p.get("seite") else ""))
        _kachel(folie, x2, OBEN, halb, h, "Net Debt", _zahl(qoe["net_debt_weit"]), einheit, quelle,
                " ".join(p.get("zitat", "").split()),
                "Nettoverschuldung laut Bericht; schuldenähnliche Posten (z. B. Pensionen) wurden nicht "
                "zusätzlich erfasst.")
    # Verschuldungsgrad als Band über die volle Breite
    y = OBEN + h + 0.25
    if qoe.get("leverage_weit"):
        text = [[("Verschuldungsgrad (weit): ", True),
                 (f"Net Debt weit {_zahl(qoe['net_debt_weit'])} / EBITDA konservativ "
                  f"{_zahl(qoe['ebitda_konservativ'])} = {_zahl(qoe['leverage_weit'])}x.", False)]]
    elif qoe["ebitda_konservativ"] <= 0:
        text = [[("Verschuldungsgrad: ", True),
                 ("nicht sinnvoll berechenbar, weil das EBITDA negativ ist. Die Schulden lassen sich aus dem "
                  "laufenden Ergebnis nicht bedienen.", False)]]
    else:
        text = [[("Verschuldungsgrad: ", True), ("nicht berechenbar.", False)]]
    _form(folie, MSO_SHAPE.RECTANGLE, LX, y, VOLL, 0.65, PETROL_HELL)
    _form(folie, MSO_SHAPE.RECTANGLE, LX, y, 0.08, 0.65, PETROL)
    _text(folie, LX + 0.25, y, VOLL - 0.4, 0.65, text, 12, DUNKEL, anker=MSO_ANCHOR.MIDDLE)
    fraglich = [a for a in qoe["anpassungen"] if a["einschaetzung"] != "nachvollziehbar"]
    hinweis = "Die KI liefert Beträge mit Seite und Zitat, die Rechnung macht der Code. Konservativ zählen nur " \
              "nachvollziehbare Bereinigungen."
    if fraglich:
        hinweis += " Nicht übernommen (fraglich): " + "; ".join(f"{a['bezeichnung']} ({_zahl(a['betrag'])})"
                                                              for a in fraglich) + "."
    _text(folie, LX, y + 0.75, VOLL, 0.4, hinweis, 9, GRAU)


def _naechste_schritte(praes, firma, jahr, ergebnisse, katalog, nummer):
    farbe, urteil = gesamturteil(ergebnisse)
    stufe, empfehlung = _urteil_teile(urteil)
    rote = [katalog[s]["name"] for s, e in _sortiert(ergebnisse) if e["ampel"] == "rot"]
    gelbe = [katalog[s]["name"] for s, e in _sortiert(ergebnisse) if e["ampel"] == "gelb"]
    if rote:
        titel = f"Empfehlung: Vertiefte Due Diligence mit Fokus auf {_aufzaehlung([_kurzname(n) for n in rote])}"
    elif gelbe:
        titel = f"Empfehlung: Gelbe Bereiche gezielt vertiefen ({_aufzaehlung([_kurzname(n) for n in gelbe])})"
    else:
        titel = "Empfehlung: Keine wesentlichen Red Flags, übliche Due Diligence genügt"
    folie = _inhaltsfolie(praes, "Empfehlung und nächste Schritte", titel, firma, jahr, nummer)
    # Fragen: zuerst aus roten, dann aus gelben Kategorien
    fragen = []
    for ampel in ("rot", "gelb"):
        for s, e in ergebnisse.items():
            if e["ampel"] == ampel:
                fragen += [(katalog[s]["name"], ampel, f) for f in e["fragen_management"][:2]]
    fragen = fragen[:6]
    x, b = 5.2, LX + VOLL - 5.2
    y = _kopf(folie, x, OBEN, b, "Priorisierte Fragen an das Management")
    for i, (bereich, ampel, frage) in enumerate(fragen, start=1):
        h = max(0.62, _hoehe(frage, b - 0.6, 12) + 0.3)
        if y + h > UNTEN + 0.1:
            break
        _form(folie, MSO_SHAPE.OVAL, x + 0.02, y + 0.04, 0.34, 0.34, PETROL)
        _text(folie, x + 0.02, y + 0.04, 0.34, 0.34, str(i), 11, WEISS, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
        _text(folie, x + 0.55, y, b - 0.6, h - 0.28, frage, 12, DUNKEL)
        _punkt(folie, x + 0.6, y + h - 0.22, ampel, 0.11)
        _text(folie, x + 0.75, y + h - 0.3, b - 0.8, 0.26, bereich, 9, GRAU)
        if i > 1:
            _linie(folie, x + 0.55, y - 0.05, x + b, y - 0.05)
        y += h + 0.1
    if not fragen:
        _text(folie, x, y, b, 0.4, "Keine offenen Fragen aus roten oder gelben Bereichen.", 12, GRAU)
        y += 0.5
    # Urteil links, gleiche Ober- und Unterkante wie die Fragen
    punkte = [f"• {n}" for n in rote + gelbe]
    bedarf = OBEN + 2.0 + (_hoehe(["Schwerpunkte der vertieften Prüfung:"] + punkte, 3.6, 12) + 0.15 if punkte else 0)
    unten = min(max(y - 0.1, bedarf, OBEN + 2.2), UNTEN)
    _form(folie, MSO_SHAPE.RECTANGLE, LX, OBEN, 4.2, unten - OBEN, PETROL)
    _punkt(folie, LX + 0.3, OBEN + 0.3, farbe, 0.36)
    _text(folie, LX + 0.8, OBEN + 0.27, 3.2, 0.45, stufe, 20, WEISS, True)
    _text(folie, LX + 0.3, OBEN + 0.9, 3.6, 1.2, empfehlung, 13, WEISS)
    if punkte:
        _text(folie, LX + 0.3, OBEN + 2.0, 3.6, unten - OBEN - 2.1, ["Schwerpunkte der vertieften Prüfung:"] + punkte,
              12, PETROL_MITTEL)


def _anhang(praes, firma, jahr, ergebnisse, katalog, nummer):
    """Alle Funde als Belegliste, bei Bedarf auf mehrere Folien verteilt."""
    alle = [(katalog[s]["name"], f) for s, e in _sortiert(ergebnisse) for f in e["funde"]]
    je_folie = 10
    for teil in range(0, max(len(alle), 1), je_folie):
        stueck = alle[teil:teil + je_folie]
        titel = f"Anhang: Belegstellen aller {len(alle)} Funde mit Seite und Prüfstatus des Zitats"
        folie = _inhaltsfolie(praes, "Anhang", titel, firma, jahr, nummer)
        nummer += 1
        breiten = [2.7, 0.75, 7.2, VOLL - 2.7 - 0.75 - 7.2]
        form = folie.shapes.add_table(len(stueck) + 1, 4, RAND, I(OBEN), I(VOLL), I(0.4 * (len(stueck) + 1)))
        tabelle = form.table
        for i, breite in enumerate(breiten):
            tabelle.columns[i].width = I(breite)
        for r in range(len(stueck) + 1):
            tabelle.rows[r].height = I(0.4)
        kopf = ["Prüfbereich", "Seite", "Fund", "Zitat geprüft"]
        for r, werte in enumerate([kopf] + [[b, str(f["seite"]), f["beschreibung"],
                                              "ja ✓" if f.get("zitat_geprueft") else "nein ⚠"] for b, f in stueck]):
            for c, text in enumerate(werte):
                z = tabelle.cell(r, c)
                z.fill.solid()
                z.fill.fore_color.rgb = PETROL if r == 0 else (PETROL_HELL if r % 2 == 0 else WEISS)
                z.vertical_anchor = MSO_ANCHOR.MIDDLE
                z.margin_left = z.margin_right = Inches(0.08)
                z.text = text
                absatz = z.text_frame.paragraphs[0]
                if c in (1, 3):
                    absatz.alignment = PP_ALIGN.CENTER
                lauf = absatz.runs[0]
                lauf.font.name, lauf.font.size, lauf.font.bold = SCHRIFT, Pt(10), r == 0
                lauf.font.color.rgb = WEISS if r == 0 else DUNKEL
    return nummer


def folien_schreiben(pfad: str, firma: str, jahr: str, ergebnisse: dict, katalog: dict,
                     modus: str, qoe: dict | None = None) -> None:
    """Erstellt den kompletten Foliensatz und speichert ihn als .pptx.
    Reihenfolge (top-down): Gesamturteil → Methode → Übersicht → Vertiefungen → QoE → Empfehlung → Belege."""
    praes = Presentation()
    praes.slide_width, praes.slide_height = BREITE, HOEHE
    _titelfolie(praes, firma, jahr, modus, ergebnisse)
    nummer = 2
    _executive_summary(praes, firma, jahr, ergebnisse, katalog, qoe, nummer); nummer += 1
    _vorgehen(praes, firma, jahr, katalog, nummer); nummer += 1
    _uebersicht(praes, firma, jahr, ergebnisse, katalog, nummer); nummer += 1
    vertiefung = [(s, e) for s, e in _sortiert(ergebnisse) if e["ampel"] in ("rot", "gelb")]
    for lfd, (schluessel, erg) in enumerate(vertiefung, start=1):   # grüne Bereiche stehen nur in der Übersicht
        _kategoriefolie(praes, firma, jahr, katalog[schluessel]["name"], erg, nummer, lfd, len(vertiefung))
        nummer += 1
    if qoe and qoe.get("ebitda_gefunden"):
        _qoe_folie(praes, firma, jahr, qoe, nummer); nummer += 1
    _naechste_schritte(praes, firma, jahr, ergebnisse, katalog, nummer); nummer += 1
    _anhang(praes, firma, jahr, ergebnisse, katalog, nummer)
    praes.save(pfad)
