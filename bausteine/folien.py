"""
Schritt 5: Foliensatz erstellen (PowerPoint)
--------------------------------------------
Macht aus den Ergebnissen einen Foliensatz im Stil eines Due-Diligence-
Berichts: Titel, Executive Summary, Vorgehen, Red-Flag-Übersicht, eine Folie
je Kategorie, Quality of Earnings, nächste Schritte und Anhang.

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
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Farben: dunkles Petrol als Hauptfarbe, Grautöne, eigene Ampelfarben
PETROL = RGBColor(0x00, 0x4D, 0x4D)
PETROL_HELL = RGBColor(0xE6, 0xF0, 0xF0)
AKZENT = RGBColor(0x2E, 0xB8, 0x72)
DUNKEL = RGBColor(0x26, 0x2B, 0x2E)
GRAU = RGBColor(0x6B, 0x72, 0x76)
LINIE = RGBColor(0xD5, 0xD9, 0xDB)
WEISS = RGBColor(0xFF, 0xFF, 0xFF)
AMPEL_FARBE = {"rot": RGBColor(0xD6, 0x3B, 0x3B), "gelb": RGBColor(0xF0, 0xA8, 0x20),
               "gruen": RGBColor(0x2E, 0xA0, 0x5A), "keine_angaben": RGBColor(0xA8, 0xAE, 0xB2)}
AMPEL_TEXT = {"rot": "Rot", "gelb": "Gelb", "gruen": "Grün", "keine_angaben": "Keine Angaben"}
SCHWERE_FARBE = {"hoch": AMPEL_FARBE["rot"], "mittel": AMPEL_FARBE["gelb"], "niedrig": AMPEL_FARBE["keine_angaben"]}
SCHRIFT = "Calibri"

BREITE, HOEHE = Inches(13.333), Inches(7.5)
RAND = Inches(0.6)


# ---------- kleine Helfer ----------

def _kurz(text: str, max_zeichen: int) -> str:
    """Kürzt Text an einer Wortgrenze und hängt … an."""
    text = " ".join(str(text).split())
    if len(text) <= max_zeichen:
        return text
    return text[:max_zeichen].rsplit(" ", 1)[0].rstrip(",;:") + " …"


def _erster_satz(text: str, max_zeichen: int) -> str:
    """Nimmt den ersten Satz, wenn er kurz genug ist, sonst wird gekürzt."""
    text = " ".join(str(text).split())
    # Satzende = Punkt nach einem Wort und vor einem Großbuchstaben ("Mio. €" zählt nicht)
    abkuerzungen = {"mio", "mrd", "tsd", "nr", "ca", "bzw", "vgl", "abs", "ziff", "dr", "prof", "st"}
    satz = text
    for treffer in re.finditer(r"([A-Za-zÄÖÜäöüß)]+)\. (?=[A-ZÄÖÜ])", text):
        if treffer.group(1).lower() not in abkuerzungen and len(treffer.group(1)) > 1:
            satz = text[:treffer.end() - 1]
            break
    satz = satz.rstrip(". ") + "."
    return satz if len(satz) <= max_zeichen else _kurz(text, max_zeichen)


def _weitere(anzahl: int) -> str:
    return f"+ {anzahl} weiterer Fund im Anhang" if anzahl == 1 else f"+ {anzahl} weitere Funde im Anhang"


def _zahl(wert: float, nachkomma: int = 1) -> str:
    """Deutsche Zahlenschreibweise: 1.384,9"""
    text = f"{wert:,.{nachkomma}f}"
    return text.replace(",", "X").replace(".", ",").replace("X", ".")


def _text(folie, x, y, b, h, text, groesse=12, farbe=DUNKEL, fett=False, ausrichtung=PP_ALIGN.LEFT,
          anker=MSO_ANCHOR.TOP, kursiv=False):
    """Setzt ein Textfeld. text darf eine Liste von Absätzen sein."""
    feld = folie.shapes.add_textbox(x, y, b, h)
    rahmen = feld.text_frame
    rahmen.word_wrap = True
    rahmen.vertical_anchor = anker
    rahmen.margin_left = rahmen.margin_right = Inches(0.05)
    rahmen.margin_top = rahmen.margin_bottom = Inches(0.03)
    absaetze = text if isinstance(text, list) else [text]
    for i, inhalt in enumerate(absaetze):
        absatz = rahmen.paragraphs[0] if i == 0 else rahmen.add_paragraph()
        absatz.alignment = ausrichtung
        lauf = absatz.add_run()
        lauf.text = inhalt
        lauf.font.name, lauf.font.size, lauf.font.bold = SCHRIFT, Pt(groesse), fett
        lauf.font.italic, lauf.font.color.rgb = kursiv, farbe
        if i > 0:
            absatz.space_before = Pt(4)
    return feld


def _form(folie, art, x, y, b, h, fuellung, linie=None):
    form = folie.shapes.add_shape(art, x, y, b, h)
    form.fill.solid()
    form.fill.fore_color.rgb = fuellung
    if linie is None:
        form.line.fill.background()
    else:
        form.line.color.rgb = linie
        form.line.width = Pt(0.75)
    form.shadow.inherit = False
    return form


def _ampel_punkt(folie, x, y, ampel, groesse=Inches(0.22)):
    return _form(folie, MSO_SHAPE.OVAL, x, y, groesse, groesse, AMPEL_FARBE[ampel])


def _inhaltsfolie(praes, titel, untertitel, firma, jahr, nummer):
    """Leere Folie mit Aktionstitel, Trennlinie und Fußzeile."""
    folie = praes.slides.add_slide(praes.slide_layouts[6])
    _form(folie, MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.12), HOEHE, PETROL)
    _text(folie, RAND, Inches(0.35), BREITE - 2 * RAND, Inches(0.8), titel, 22, PETROL, True,
          anker=MSO_ANCHOR.BOTTOM)
    if untertitel:
        _text(folie, RAND, Inches(1.15), BREITE - 2 * RAND, Inches(0.4), untertitel, 12, GRAU)
    linie = folie.shapes.add_connector(1, RAND, Inches(1.6), BREITE - RAND, Inches(1.6))
    linie.line.color.rgb, linie.line.width = LINIE, Pt(1)
    _text(folie, RAND, HOEHE - Inches(0.45), Inches(10), Inches(0.3),
          f"{firma} · Geschäftsbericht {jahr} · Outside-in-Screening auf Basis öffentlicher Informationen, "
          "ersetzt keine Due Diligence", 9, GRAU)
    _text(folie, BREITE - RAND - Inches(0.6), HOEHE - Inches(0.45), Inches(0.6), Inches(0.3), str(nummer), 9,
          GRAU, ausrichtung=PP_ALIGN.RIGHT)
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


# ---------- die einzelnen Folien ----------

def _titelfolie(praes, firma, jahr, modus):
    folie = praes.slides.add_slide(praes.slide_layouts[6])
    _form(folie, MSO_SHAPE.RECTANGLE, 0, 0, Inches(5.2), HOEHE, PETROL)
    _form(folie, MSO_SHAPE.RECTANGLE, Inches(5.2), 0, Inches(0.12), HOEHE, AKZENT)
    _text(folie, Inches(0.7), Inches(2.3), Inches(4.2), Inches(0.5), "RED-FLAG-SCREENING", 14, AKZENT, True)
    _text(folie, Inches(0.7), Inches(2.8), Inches(4.2), Inches(1.6), firma, 40, WEISS, True)
    _text(folie, Inches(0.7), Inches(4.3), Inches(4.2), Inches(0.5), f"Geschäftsbericht {jahr}", 18, WEISS)
    _text(folie, Inches(6.0), Inches(2.6), Inches(6.6), Inches(1.4),
          "Outside-in-Vorprüfung auf Due-Diligence-Warnsignale", 28, PETROL, True)
    _text(folie, Inches(6.0), Inches(4.0), Inches(6.6), Inches(1.2),
          ["Grundlage: veröffentlichter Geschäftsbericht. Jeder Fund ist mit Seitenzahl und wörtlichem Zitat "
           "belegt.", f"Erstellt am {date.today():%d.%m.%Y}"], 13, GRAU)
    if modus == "demo":
        _text(folie, Inches(6.0), Inches(5.4), Inches(6.6), Inches(0.6),
              "DEMO ohne KI: Ampeln beruhen nur auf Stichwort-Treffern.", 13, AMPEL_FARBE["rot"], True)


def _executive_summary(praes, firma, jahr, ergebnisse, katalog, qoe, nummer):
    farbe, urteil = gesamturteil(ergebnisse)
    rot = sum(1 for e in ergebnisse.values() if e["ampel"] == "rot")
    if rot:
        titel = f"Executive Summary: {rot} von {len(ergebnisse)} Prüfbereichen zeigen rote Warnsignale"
    else:
        titel = f"Executive Summary: Keine roten Warnsignale in {len(ergebnisse)} Prüfbereichen"
    folie = _inhaltsfolie(praes, titel, None, firma, jahr, nummer)
    # Gesamturteil als farbiges Band
    _form(folie, MSO_SHAPE.RECTANGLE, RAND, Inches(1.85), Inches(8.0), Inches(0.7), PETROL_HELL)
    _form(folie, MSO_SHAPE.RECTANGLE, RAND, Inches(1.85), Inches(0.1), Inches(0.7), AMPEL_FARBE[farbe])
    _text(folie, RAND + Inches(0.25), Inches(1.85), Inches(7.6), Inches(0.7), urteil, 14, DUNKEL, True,
          anker=MSO_ANCHOR.MIDDLE)
    # eine Zeile je Kategorie
    y = Inches(2.8)
    for schluessel, erg in ergebnisse.items():
        _ampel_punkt(folie, RAND, y + Inches(0.05), erg["ampel"])
        _text(folie, RAND + Inches(0.35), y, Inches(2.4), Inches(0.75), katalog[schluessel]["name"], 12,
              DUNKEL, True)
        _text(folie, RAND + Inches(2.8), y, Inches(5.2), Inches(0.75), _erster_satz(erg["begruendung"], 190), 11, DUNKEL)
        y += Inches(0.8)
    # Kennzahlen-Kasten rechts
    x = Inches(9.0)
    _form(folie, MSO_SHAPE.RECTANGLE, x, Inches(1.85), Inches(3.73), Inches(4.95), PETROL)
    _text(folie, x + Inches(0.25), Inches(2.0), Inches(3.3), Inches(0.4), "KENNZAHLEN (QoE light)", 12, AKZENT, True)
    if qoe and qoe.get("ebitda_gefunden"):
        einheit = qoe.get("einheit", "")
        werte = [("EBITDA laut Bericht", _zahl(qoe["ebitda_berichtet"])),
                 ("EBITDA bereinigt (konservativ)", _zahl(qoe["ebitda_konservativ"])),
                 ("Net Debt (eng)", _zahl(qoe["net_debt_eng"])),
                 ("Net Debt (weit, inkl. schuldenähnlich)", _zahl(qoe["net_debt_weit"])),
                 ("Verschuldungsgrad (weit)", f"{_zahl(qoe['leverage_weit'])}x" if qoe["leverage_weit"] else "n. a.")]
        yy = Inches(2.5)
        for name, wert in werte:
            _text(folie, x + Inches(0.25), yy, Inches(3.3), Inches(0.3), name, 10, PETROL_HELL)
            _text(folie, x + Inches(0.25), yy + Inches(0.25), Inches(3.3), Inches(0.5), wert, 20, WEISS, True)
            yy += Inches(0.8)
        _text(folie, x + Inches(0.25), Inches(6.45), Inches(3.3), Inches(0.3), f"in {einheit}", 9, PETROL_HELL)
    else:
        _text(folie, x + Inches(0.25), Inches(2.5), Inches(3.3), Inches(1), "Keine QoE-Auswertung in diesem Lauf.",
              12, WEISS)


def _vorgehen(praes, firma, jahr, katalog, nummer):
    folie = _inhaltsfolie(praes, "Vorgehen: Vier Schritte vom Geschäftsbericht zur belegten Red-Flag-Liste",
                          "Jeder Fund verweist auf Seite und wörtliches Zitat. Ampeln und Zahlen berechnet der Code, nicht die KI.",
                          firma, jahr, nummer)
    schritte = [("1  Lesen", "Geschäftsbericht seitenweise einlesen"),
                ("2  Vorfiltern", "Pro Prüfbereich die relevantesten Seiten über Suchbegriffe finden"),
                ("3  Fakten", "KI beantwortet feste Faktenfragen, jeweils mit Seite und Zitat"),
                ("4  Prüfen", "Code prüft jedes Zitat und berechnet die Ampel nach festen Regeln")]
    b, x = Inches(2.95), RAND
    for titel, text in schritte:
        form = _form(folie, MSO_SHAPE.CHEVRON, x, Inches(1.95), b, Inches(0.8), PETROL)
        form.text_frame.text = titel
        lauf = form.text_frame.paragraphs[0].runs[0]
        lauf.font.name, lauf.font.size, lauf.font.bold, lauf.font.color.rgb = SCHRIFT, Pt(14), True, WEISS
        _text(folie, x + Inches(0.2), Inches(2.9), b - Inches(0.4), Inches(0.9), text, 11, DUNKEL)
        x += b + Inches(0.05)
    # Prüfbereiche
    _text(folie, RAND, Inches(4.0), Inches(7.5), Inches(0.4), "PRÜFBEREICHE (austauschbarer Prüfkatalog)", 12,
          PETROL, True)
    y = Inches(4.45)
    for kat in katalog.values():
        _text(folie, RAND, y, Inches(7.5), Inches(0.4),
              f"{kat['name']}: {_kurz(kat['pruefpunkte'][0], 95)}", 11, DUNKEL)
        y += Inches(0.4)
    # Grenzen
    x = Inches(8.6)
    _form(folie, MSO_SHAPE.RECTANGLE, x, Inches(4.0), Inches(4.13), Inches(2.7), PETROL_HELL)
    _text(folie, x + Inches(0.2), Inches(4.1), Inches(3.8), Inches(0.4), "GRENZEN", 12, PETROL, True)
    _text(folie, x + Inches(0.2), Inches(4.5), Inches(3.8), Inches(2.2),
          ["Nur öffentliche Informationen, kein Datenraum.",
           "Was nicht im Bericht steht, findet das Tool nicht.",
           "Ergebnis ist ein Screening vor der Due Diligence, kein Ersatz dafür."], 11, DUNKEL)


def _uebersicht(praes, firma, jahr, ergebnisse, katalog, nummer):
    folie = _inhaltsfolie(praes, "Red-Flag-Übersicht: Wichtigster Fund je Prüfbereich", None, firma, jahr, nummer)
    spalten = [("Prüfbereich", Inches(2.6)), ("Ampel", Inches(1.3)), ("Funde", Inches(0.8)),
               ("davon hoch", Inches(1.1)), ("Wichtigster Fund", Inches(5.6)), ("Seite", Inches(0.73))]
    zeilen = len(ergebnisse) + 1
    tabelle = folie.shapes.add_table(zeilen, len(spalten), RAND, Inches(1.85), BREITE - 2 * RAND,
                                     Inches(0.5) * zeilen).table
    for i, (name, breite) in enumerate(spalten):
        tabelle.columns[i].width = breite

    def zelle(r, c, text, fett=False, farbe=DUNKEL, hintergrund=WEISS, groesse=11):
        z = tabelle.cell(r, c)
        z.fill.solid()
        z.fill.fore_color.rgb = hintergrund
        z.vertical_anchor = MSO_ANCHOR.MIDDLE
        z.text = text
        lauf = z.text_frame.paragraphs[0].runs[0]
        lauf.font.name, lauf.font.size, lauf.font.bold, lauf.font.color.rgb = SCHRIFT, Pt(groesse), fett, farbe

    for c, (name, _) in enumerate(spalten):
        zelle(0, c, name, True, WEISS, PETROL)
    for r, (schluessel, erg) in enumerate(ergebnisse.items(), start=1):
        hintergrund = PETROL_HELL if r % 2 == 0 else WEISS
        fund = _hauptfund(erg)
        zelle(r, 0, katalog[schluessel]["name"], True, hintergrund=hintergrund)
        zelle(r, 1, AMPEL_TEXT[erg["ampel"]], True, WEISS, AMPEL_FARBE[erg["ampel"]])
        zelle(r, 2, str(len(erg["funde"])), hintergrund=hintergrund)
        zelle(r, 3, str(sum(1 for f in erg["funde"] if f["schwere"] == "hoch")), hintergrund=hintergrund)
        zelle(r, 4, _kurz(fund["beschreibung"], 120) if fund else "–", hintergrund=hintergrund, groesse=10)
        zelle(r, 5, str(fund["seite"]) if fund else "–", hintergrund=hintergrund)


def _kategoriefolie(praes, firma, jahr, name, erg, nummer):
    untertitel = None
    if "ausloeser" in erg:   # Ampel aus dem Regelwerk: ausgelöste Regeln nennen
        untertitel = "Regel: " + ("; ".join(t for _, t in erg["ausloeser"]) or "keine Regel ausgelöst")
    folie = _inhaltsfolie(praes, f"{name}: Ampel {AMPEL_TEXT[erg['ampel']]}", _kurz(untertitel, 150) if untertitel
                          else None, firma, jahr, nummer)
    # Einschätzung als Band oben
    _form(folie, MSO_SHAPE.RECTANGLE, RAND, Inches(1.85), Inches(8.0), Inches(0.85), PETROL_HELL)
    _form(folie, MSO_SHAPE.RECTANGLE, RAND, Inches(1.85), Inches(0.1), Inches(0.85), AMPEL_FARBE[erg["ampel"]])
    _text(folie, RAND + Inches(0.25), Inches(1.85), Inches(7.6), Inches(0.85), _kurz(erg["begruendung"], 260), 12,
          DUNKEL, True, anker=MSO_ANCHOR.MIDDLE)
    funde = sorted(erg["funde"], key=lambda f: ["hoch", "mittel", "niedrig"].index(f["schwere"]))[:4]
    karten_b = Inches(8.0)
    y = Inches(2.85)
    for fund in funde:
        _form(folie, MSO_SHAPE.RECTANGLE, RAND, y, karten_b, Inches(0.92), WEISS, LINIE)
        _form(folie, MSO_SHAPE.RECTANGLE, RAND, y, Inches(0.08), Inches(0.92), SCHWERE_FARBE[fund["schwere"]])
        _text(folie, RAND + Inches(0.2), y + Inches(0.04), Inches(6.2), Inches(0.32),
              _kurz(fund["beschreibung"], 85), 11, DUNKEL, True)
        beleg = f"S. {fund['seite']} · " + ("Zitat geprüft ✓" if fund.get("zitat_geprueft") else "Zitat nicht gefunden ⚠")
        _text(folie, RAND + Inches(6.4), y + Inches(0.05), Inches(1.5), Inches(0.3), beleg, 9,
              GRAU if fund.get("zitat_geprueft") else AMPEL_FARBE["rot"], ausrichtung=PP_ALIGN.RIGHT)
        _text(folie, RAND + Inches(0.2), y + Inches(0.36), karten_b - Inches(0.4), Inches(0.55),
              f"„{_kurz(fund['zitat'], 200)}“", 10, GRAU, kursiv=True)
        y += Inches(1.0)
    if not funde:
        _text(folie, RAND, y, karten_b, Inches(0.5), "Keine Funde in den geprüften Seiten.", 12, GRAU)
    if len(erg["funde"]) > 4:
        _text(folie, RAND, y - Inches(0.05), karten_b, Inches(0.3), _weitere(len(erg['funde']) - 4), 9, GRAU)
    # Fragen an das Management rechts
    x = Inches(9.0)
    _form(folie, MSO_SHAPE.RECTANGLE, x, Inches(1.85), Inches(3.73), Inches(4.95), PETROL_HELL)
    _text(folie, x + Inches(0.2), Inches(1.95), Inches(3.3), Inches(0.4), "FRAGEN AN DAS MANAGEMENT", 11, PETROL, True)
    fragen = [f"{i}. {_kurz(f, 150)}" for i, f in enumerate(erg["fragen_management"][:4], start=1)]
    _text(folie, x + Inches(0.2), Inches(2.4), Inches(3.35), Inches(4.3), fragen or ["–"], 11, DUNKEL)


def _bruecke(folie, x, y, b, h, schritte, einheit, titel):
    """Zeichnet eine Brücke (Wasserfall) aus Rechtecken.
    schritte: Liste von (Beschriftung, Wert, 'summe' oder 'delta')."""
    _text(folie, x, y, b, Inches(0.35), titel, 12, PETROL, True)
    y_oben, hoehe = y + Inches(0.75), h - Inches(1.5)
    stand, punkte = 0.0, []
    for name, wert, art in schritte:      # erst alle Stände berechnen, um die Skala zu finden
        if art == "summe":
            start, ende = 0.0, wert
            stand = wert
        else:
            start, ende = stand, stand + wert
            stand = ende
        punkte.append((name, wert, art, start, ende))
    werte = [0.0] + [p[3] for p in punkte] + [p[4] for p in punkte]
    hoch, tief = max(werte), min(werte)
    skala = hoehe / (hoch - tief) if hoch != tief else 0

    def y_von(wert):
        return int(y_oben + (hoch - wert) * skala)

    spalte = b / len(punkte)
    null = folie.shapes.add_connector(1, x, y_von(0), x + b, y_von(0))
    null.line.color.rgb, null.line.width = GRAU, Pt(0.75)
    for i, (name, wert, art, start, ende) in enumerate(punkte):
        oben, unten = y_von(max(start, ende)), y_von(min(start, ende))
        farbe = PETROL if art == "summe" else (AKZENT if wert >= 0 else AMPEL_FARBE["rot"])
        bx = int(x + i * spalte + spalte * 0.15)
        _form(folie, MSO_SHAPE.RECTANGLE, bx, oben, int(spalte * 0.7), max(unten - oben, Inches(0.03)), farbe)
        vorzeichen = "+" if art == "delta" and wert > 0 else ""
        _text(folie, int(x + i * spalte), oben - Inches(0.3), int(spalte), Inches(0.3),
              f"{vorzeichen}{_zahl(wert)}", 10, DUNKEL, True, PP_ALIGN.CENTER)
        _text(folie, int(x + i * spalte), y_oben + hoehe + Inches(0.1), int(spalte), Inches(0.6),
              _kurz(name, 40), 9, GRAU, ausrichtung=PP_ALIGN.CENTER)
    _text(folie, x, y, b, Inches(0.35), f"in {einheit}", 9, GRAU, ausrichtung=PP_ALIGN.RIGHT)


def _qoe_folie(praes, firma, jahr, qoe, nummer):
    if qoe.get("leverage_weit"):
        titel = f"Quality of Earnings light: Verschuldungsgrad (weit) von {_zahl(qoe['leverage_weit'])}x"
    else:
        titel = "Quality of Earnings light: EBITDA auch konservativ bereinigt negativ"
    folie = _inhaltsfolie(praes, titel,
                          "Die KI liefert Beträge mit Seite und Zitat, die Rechnung macht der Code. "
                          "Konservativ zählen nur nachvollziehbare Bereinigungen.", firma, jahr, nummer)
    einheit = qoe.get("einheit", "")
    schritte = [("EBITDA laut Bericht", qoe["ebitda_berichtet"], "summe")]
    schritte += [(a["bezeichnung"], a["betrag"], "delta") for a in qoe["anpassungen"]
                 if a["einschaetzung"] == "nachvollziehbar"]
    schritte.append(("EBITDA konservativ", qoe["ebitda_konservativ"], "summe"))
    _bruecke(folie, RAND, Inches(1.8), Inches(5.8), Inches(4.9), schritte, einheit, "EBITDA-Überleitung")
    nd = [(p["bezeichnung"], p["betrag"] if p["art"] != "liquiditaet" else -p["betrag"], "delta")
          for p in qoe["net_debt_posten"] if p["art"] != "schuldenaehnlich"]
    nd.append(("Net Debt eng", qoe["net_debt_eng"], "summe"))
    nd += [(p["bezeichnung"], p["betrag"], "delta") for p in qoe["net_debt_posten"] if p["art"] == "schuldenaehnlich"]
    nd.append(("Net Debt weit", qoe["net_debt_weit"], "summe"))
    _bruecke(folie, Inches(6.9), Inches(1.8), Inches(5.8), Inches(4.9), nd, einheit, "Net-Debt-Überleitung")
    fraglich = [a for a in qoe["anpassungen"] if a["einschaetzung"] != "nachvollziehbar"]
    if fraglich:
        _text(folie, RAND, Inches(6.6), Inches(12), Inches(0.35),
              "Nicht übernommen (fraglich): " + "; ".join(f"{a['bezeichnung']} ({_zahl(a['betrag'])})"
                                                          for a in fraglich), 9, GRAU)


def _naechste_schritte(praes, firma, jahr, ergebnisse, katalog, nummer):
    farbe, urteil = gesamturteil(ergebnisse)
    folie = _inhaltsfolie(praes, "Empfehlung und nächste Schritte", None, firma, jahr, nummer)
    _form(folie, MSO_SHAPE.RECTANGLE, RAND, Inches(1.85), Inches(4.2), Inches(4.95), PETROL)
    _ampel_punkt(folie, RAND + Inches(0.3), Inches(2.1), farbe, Inches(0.4))
    _text(folie, RAND + Inches(0.3), Inches(2.7), Inches(3.6), Inches(2.0), urteil, 16, WEISS, True)
    rote = [katalog[s]["name"] for s, e in ergebnisse.items() if e["ampel"] == "rot"]
    if rote:
        _text(folie, RAND + Inches(0.3), Inches(4.6), Inches(3.6), Inches(2.0),
              ["Schwerpunkte der vertieften Prüfung:"] + [f"• {n}" for n in rote], 12, PETROL_HELL)
    # Fragen: zuerst aus roten, dann aus gelben Kategorien
    fragen = []
    for ampel in ("rot", "gelb"):
        for s, e in ergebnisse.items():
            if e["ampel"] == ampel:
                fragen += [(katalog[s]["name"], f) for f in e["fragen_management"][:2]]
    x = Inches(5.2)
    _text(folie, x, Inches(1.85), Inches(7.5), Inches(0.4), "PRIORISIERTE FRAGEN AN DAS MANAGEMENT", 12, PETROL, True)
    y = Inches(2.3)
    for i, (bereich, frage) in enumerate(fragen[:7], start=1):
        _form(folie, MSO_SHAPE.OVAL, x, y + Inches(0.03), Inches(0.32), Inches(0.32), AKZENT)
        _text(folie, x, y + Inches(0.03), Inches(0.32), Inches(0.32), str(i), 11, WEISS, True, PP_ALIGN.CENTER,
              MSO_ANCHOR.MIDDLE)
        _text(folie, x + Inches(0.45), y, Inches(7.0), Inches(0.62), [_kurz(frage, 150)], 11, DUNKEL)
        _text(folie, x + Inches(0.45), y + Inches(0.38), Inches(7.0), Inches(0.25), bereich, 8, GRAU)
        y += Inches(0.64)


def _anhang(praes, firma, jahr, ergebnisse, katalog, nummer):
    """Alle Funde als Belegliste, bei Bedarf auf mehrere Folien verteilt."""
    alle = [(katalog[s]["name"], f) for s, e in ergebnisse.items() for f in e["funde"]]
    je_folie = 14
    for teil in range(0, max(len(alle), 1), je_folie):
        stueck = alle[teil:teil + je_folie]
        folie = _inhaltsfolie(praes, "Anhang: Belegstellen aller Funde", None, firma, jahr, nummer)
        nummer += 1
        tabelle = folie.shapes.add_table(len(stueck) + 1, 4, RAND, Inches(1.85), BREITE - 2 * RAND,
                                         Inches(0.38) * (len(stueck) + 1)).table
        for i, breite in enumerate([Inches(2.4), Inches(0.7), Inches(7.6), Inches(1.43)]):
            tabelle.columns[i].width = breite
        kopf = ["Prüfbereich", "Seite", "Fund", "Zitat geprüft"]
        for c, text in enumerate(kopf):
            z = tabelle.cell(0, c)
            z.fill.solid(); z.fill.fore_color.rgb = PETROL
            z.text = text
            lauf = z.text_frame.paragraphs[0].runs[0]
            lauf.font.name, lauf.font.size, lauf.font.bold, lauf.font.color.rgb = SCHRIFT, Pt(10), True, WEISS
        for r, (bereich, fund) in enumerate(stueck, start=1):
            werte = [bereich, str(fund["seite"]), _kurz(fund["beschreibung"], 130),
                     "ja" if fund.get("zitat_geprueft") else "nein ⚠"]
            for c, text in enumerate(werte):
                z = tabelle.cell(r, c)
                z.fill.solid(); z.fill.fore_color.rgb = PETROL_HELL if r % 2 == 0 else WEISS
                z.text = text
                lauf = z.text_frame.paragraphs[0].runs[0]
                lauf.font.name, lauf.font.size, lauf.font.color.rgb = SCHRIFT, Pt(9), DUNKEL
    return nummer


def folien_schreiben(pfad: str, firma: str, jahr: str, ergebnisse: dict, katalog: dict,
                     modus: str, qoe: dict | None = None) -> None:
    """Erstellt den kompletten Foliensatz und speichert ihn als .pptx."""
    praes = Presentation()
    praes.slide_width, praes.slide_height = BREITE, HOEHE
    _titelfolie(praes, firma, jahr, modus)
    nummer = 2
    _executive_summary(praes, firma, jahr, ergebnisse, katalog, qoe, nummer); nummer += 1
    _vorgehen(praes, firma, jahr, katalog, nummer); nummer += 1
    _uebersicht(praes, firma, jahr, ergebnisse, katalog, nummer); nummer += 1
    for schluessel, erg in ergebnisse.items():
        if erg["ampel"] in ("rot", "gelb"):          # grüne Bereiche stehen nur in der Übersicht
            _kategoriefolie(praes, firma, jahr, katalog[schluessel]["name"], erg, nummer); nummer += 1
    if qoe and qoe.get("ebitda_gefunden"):
        _qoe_folie(praes, firma, jahr, qoe, nummer); nummer += 1
    _naechste_schritte(praes, firma, jahr, ergebnisse, katalog, nummer); nummer += 1
    _anhang(praes, firma, jahr, ergebnisse, katalog, nummer)
    praes.save(pfad)
