"""
Regelwerk: Ampel aus belegten Fakten
------------------------------------
Das Sprachmodell vergibt die Ampel nicht selbst. Es liefert je Prüfbereich eine
feste Liste von Fakten (z. B. "Covenant gebrochen: ja, Seite 103, Zitat ..."),
und dieser Code leitet daraus die Ampel nach festen Regeln ab.

Vorteile:
- Gleiche Fakten ergeben immer die gleiche Ampel (nachvollziehbar, testbar).
- Ein Fakt zählt nur, wenn sein Zitat auf der genannten Seite bestätigt ist.
- Die Regeln stehen an einer Stelle und lassen sich ändern, ohne neu zu bewerten.

Die Schwellen entsprechen backtest/bewertungsregeln.md (Version 1 und Ergänzungen der Version 2).
"""

import re

from bausteine.ki_analyse import zitat_pruefen

# Version des Regelwerks (v1: vorab festgelegt vor dem Backtest; v2: Ergänzungen nach Runde 3, siehe backtest/bewertungsregeln.md)
REGELWERK_VERSION = 2

# Fakten je Prüfbereich: (Name, Typ, Frage an das Modell)
# Typ "ja_nein": wert true/false. Typ "zahl": wert Zahl oder null (nicht angegeben).
FAKTEN = {
    "fortbestand": [
        ("pruefer_hinweis_unsicherheit", "ja_nein",
         "Weist der Abschlussprüfer oder das Management auf eine wesentliche Unsicherheit zur Fortführung "
         "(„material uncertainty“, „substantial doubt“) hin?"),
        ("bestandsgefaehrdung_akut", "ja_nein",
         "Nennt das Management bestandsgefährdende Risiken als eingetreten oder knüpft es den Fortbestand an "
         "Bedingungen wie eine Refinanzierung oder Kapitalerhöhung?"),
        ("bestandsgefaehrdung_moeglich", "ja_nein",
         "Wird eine Bestandsgefährdung (Insolvenz, Liquidation) als mögliches Risiko ausdrücklich genannt?"),
        ("fortfuehrung_an_planannahmen", "ja_nein",
         "Hängt die Fortführungsprognose laut Bericht ausdrücklich an Planannahmen?"),
        ("liquiditaet_unter_12_monaten", "ja_nein",
         "Reicht die Liquidität beim aktuellen Mittelabfluss rechnerisch weniger als 12 Monate?"),
        # Regelwerk v2: klassische Bilanz-Warnsignale aus der Kreditanalyse
        ("eigenkapital_negativ", "ja_nein", "Ist das Konzern-Eigenkapital zum Stichtag negativ?"),
        ("verlust_prozent_eigenkapital", "zahl",
         "Jahresfehlbetrag (Konzern) in Prozent des Eigenkapitals zu Beginn des Jahres; null bei Gewinn "
         "oder wenn nicht berechenbar."),
    ],
    "finanzierung": [
        ("covenant_ereignis", "ja_nein",
         "Gab es einen Covenant-Bruch, einen Waiver oder eine Aussetzung von Covenants?"),
        ("faelligkeit_ohne_refinanzierung", "ja_nein",
         "Werden wesentliche Finanzschulden innerhalb von 24 Monaten fällig, ohne dass die Refinanzierung gesichert ist?"),
        ("verschuldungsgrad", "zahl",
         "Net Debt / EBITDA laut Bericht (Faktor, z. B. 4.95); null, wenn nicht angegeben oder nicht berechenbar."),
        ("negatives_ebitda_mit_nettoverschuldung", "ja_nein",
         "Ist das EBITDA negativ, während eine Nettoverschuldung besteht?"),
        ("finanzdienstleister", "ja_nein",
         "Ist das Unternehmen eine Bank, Leasinggesellschaft oder Versicherung (Verschuldungsgrad nicht aussagekräftig)?"),
        ("covenant_spielraum_knapp", "ja_nein",
         "Wird der Spielraum zu Covenants als knapp beschrieben?"),
        ("abhaengig_von_kapitalmassnahmen", "ja_nein",
         "Hängt die Finanzierung laut Bericht an Kapitalmaßnahmen oder Verkäufen von Unternehmensteilen?"),
        # Regelwerk v2
        ("eigenkapitalquote", "zahl", "Eigenkapitalquote des Konzerns zum Stichtag in Prozent; null, wenn nicht angegeben."),
        ("operativer_cashflow_negativ", "ja_nein",
         "Ist der Cashflow aus laufender Geschäftstätigkeit im Berichtsjahr negativ?"),
    ],
    "abhaengigkeiten": [
        ("groesster_kunde_prozent", "zahl", "Umsatzanteil des größten Kunden in Prozent; null, wenn nicht angegeben."),
        ("top_kunden_prozent", "zahl",
         "Gemeinsamer Umsatzanteil der genannten größten Kunden in Prozent; null, wenn nicht angegeben."),
        ("wegfall_hauptkunde", "ja_nein",
         "Nennt der Bericht den Wegfall eines Hauptkunden oder Hauptprodukts mit wesentlicher Wirkung?"),
        ("konzentration_wesentliches_risiko", "ja_nein",
         "Wird eine Konzentration auf Kunden, ein Produkt oder einen Markt ausdrücklich als wesentliches Risiko benannt?"),
    ],
    "rechtliches": [
        ("behoerdliche_untersuchung", "ja_nein",
         "Läuft eine behördliche Untersuchung (z. B. BaFin, SEC, Kartellamt, Staatsanwaltschaft) gegen das Unternehmen?"),
        ("verfahren_wesentlich", "ja_nein", "Stuft der Bericht selbst ein Verfahren als wesentlich ein?"),
        ("verfahren_benannt", "ja_nein",
         "Wird ein konkretes Verfahren oder eine Sammelklage benannt (Standardsätze zählen nicht)?"),
        ("vorwuerfe_dritter", "ja_nein", "Erwähnt der Bericht öffentliche Vorwürfe Dritter gegen das Unternehmen?"),
    ],
    "bilanzqualitaet": [
        ("testat_eingeschraenkt", "ja_nein", "Ist der Bestätigungsvermerk eingeschränkt oder versagt?"),
        ("korrektur_frueherer_abschluesse", "ja_nein",
         "Wurden frühere Abschlüsse korrigiert (Restatement, IAS 8)?"),
        ("schwaeche_kontrollsystem", "ja_nein",
         "Wird eine wesentliche Schwäche im internen Kontrollsystem („material weakness“) berichtet?"),
        ("wertminderung_prozent_eigenkapital", "zahl",
         "Wertminderungen des Jahres in Prozent des Eigenkapitals; null, wenn nicht wesentlich oder nicht angegeben."),
        ("bereinigungen_prozent_ebitda", "zahl",
         "Bereinigungen (Sondereffekte) in Prozent des berichteten EBITDA (bei negativem EBITDA: vom Betrag); "
         "null, wenn nicht angegeben."),
        ("kam_ermessen_prozent_bilanzsumme", "zahl",
         "Größter Key Audit Matter zu einer ermessensintensiven Bewertung (z. B. Goodwill, Fair Value, Vorräte, "
         "Forderungen) in Prozent der Bilanzsumme; null, wenn keiner."),
        ("umsatzrealisierung_ungewoehnlich", "ja_nein",
         "Wird die Umsatzrealisierung als ungewöhnlich oder auffällig beschrieben?"),
    ],
}

# Regeln: (Prüfbereich, Stufe, Text für den Bericht, Bedingung)
# Die Bedingung bekommt ein Hilfsobjekt b: b.ja(name), b.zahl(name) -> Zahl oder None
REGELN = [
    ("fortbestand", "rot", "Prüfer oder Management: wesentliche Unsicherheit zur Fortführung",
     lambda b: b.ja("pruefer_hinweis_unsicherheit")),
    ("fortbestand", "rot", "Bestandsgefährdung eingetreten oder an Bedingungen geknüpft",
     lambda b: b.ja("bestandsgefaehrdung_akut")),
    ("fortbestand", "gelb", "Bestandsgefährdung als mögliches Risiko genannt",
     lambda b: b.ja("bestandsgefaehrdung_moeglich")),
    ("fortbestand", "gelb", "Fortführung hängt an Planannahmen", lambda b: b.ja("fortfuehrung_an_planannahmen")),
    ("fortbestand", "gelb", "Liquidität reicht weniger als 12 Monate", lambda b: b.ja("liquiditaet_unter_12_monaten")),
    # Regelwerk v2
    ("fortbestand", "rot", "Eigenkapital negativ", lambda b: b.ja("eigenkapital_negativ")),
    ("fortbestand", "rot", "Jahresverlust über 50 % des Eigenkapitals",
     lambda b: (b.zahl("verlust_prozent_eigenkapital") or 0) > 50),
    ("fortbestand", "gelb", "Jahresverlust 25–50 % des Eigenkapitals",
     lambda b: 25 < (b.zahl("verlust_prozent_eigenkapital") or 0) <= 50),

    ("finanzierung", "rot", "Covenant-Bruch, Waiver oder Covenant-Aussetzung", lambda b: b.ja("covenant_ereignis")),
    ("finanzierung", "rot", "Wesentliche Fälligkeit in ≤ 24 Monaten ohne gesicherte Refinanzierung",
     lambda b: b.ja("faelligkeit_ohne_refinanzierung")),
    ("finanzierung", "rot", "Verschuldungsgrad über 4,0x",
     lambda b: not b.ja("finanzdienstleister") and (b.verschuldung() or 0) > 4.0),
    ("finanzierung", "rot", "Negatives EBITDA bei Nettoverschuldung (wie > 4,0x gewertet)",
     lambda b: not b.ja("finanzdienstleister") and b.negatives_ebitda()),
    ("finanzierung", "gelb", "Verschuldungsgrad 3,0–4,0x",
     lambda b: not b.ja("finanzdienstleister") and 3.0 <= (b.verschuldung() or 0) <= 4.0),
    ("finanzierung", "gelb", "Covenant-Spielraum knapp", lambda b: b.ja("covenant_spielraum_knapp")),
    ("finanzierung", "gelb", "Finanzierung hängt an Kapitalmaßnahmen oder Verkäufen",
     lambda b: b.ja("abhaengig_von_kapitalmassnahmen")),
    # Regelwerk v2 (nicht für Banken, Leasing, Versicherungen)
    ("finanzierung", "gelb", "Eigenkapitalquote unter 15 %",
     lambda b: not b.ja("finanzdienstleister") and b.zahl("eigenkapitalquote") is not None
     and b.zahl("eigenkapitalquote") < 15),
    ("finanzierung", "gelb", "Operativer Cashflow negativ", lambda b: b.ja("operativer_cashflow_negativ")),

    ("abhaengigkeiten", "rot", "Ein Kunde ≥ 20 % des Umsatzes", lambda b: (b.zahl("groesster_kunde_prozent") or 0) >= 20),
    ("abhaengigkeiten", "rot", "Größte Kunden zusammen ≥ 50 % des Umsatzes",
     lambda b: (b.zahl("top_kunden_prozent") or 0) >= 50),
    ("abhaengigkeiten", "rot", "Wegfall eines Hauptkunden oder Hauptprodukts", lambda b: b.ja("wegfall_hauptkunde")),
    ("abhaengigkeiten", "gelb", "Ein Kunde 10–20 % des Umsatzes",
     lambda b: 10 <= (b.zahl("groesster_kunde_prozent") or 0) < 20),
    ("abhaengigkeiten", "gelb", "Konzentration ausdrücklich als wesentliches Risiko benannt",
     lambda b: b.ja("konzentration_wesentliches_risiko")),

    ("rechtliches", "rot", "Laufende behördliche Untersuchung", lambda b: b.ja("behoerdliche_untersuchung")),
    ("rechtliches", "rot", "Verfahren laut Bericht wesentlich", lambda b: b.ja("verfahren_wesentlich")),
    ("rechtliches", "gelb", "Konkret benanntes Verfahren", lambda b: b.ja("verfahren_benannt")),
    ("rechtliches", "gelb", "Vorwürfe Dritter", lambda b: b.ja("vorwuerfe_dritter")),

    ("bilanzqualitaet", "rot", "Eingeschränktes oder versagtes Testat", lambda b: b.ja("testat_eingeschraenkt")),
    ("bilanzqualitaet", "rot", "Korrektur früherer Abschlüsse", lambda b: b.ja("korrektur_frueherer_abschluesse")),
    ("bilanzqualitaet", "rot", "Wesentliche Schwäche im internen Kontrollsystem", lambda b: b.ja("schwaeche_kontrollsystem")),
    ("bilanzqualitaet", "rot", "Wertminderungen über 10 % des Eigenkapitals",
     lambda b: (b.zahl("wertminderung_prozent_eigenkapital") or 0) > 10),
    ("bilanzqualitaet", "gelb", "Bereinigungen über 20 % des EBITDA",
     lambda b: (b.bereinigungen() or 0) > 20),
    ("bilanzqualitaet", "gelb", "Key Audit Matter mit Ermessen ≥ 15 % der Bilanzsumme",
     lambda b: (b.zahl("kam_ermessen_prozent_bilanzsumme") or 0) >= 15),
    ("bilanzqualitaet", "gelb", "Umsatzrealisierung als ungewöhnlich beschrieben",
     lambda b: b.ja("umsatzrealisierung_ungewoehnlich")),
]


def fakten_schema(bereich: str) -> dict:
    """JSON-Schema für die Fakten eines Prüfbereichs (für API-Anfrage und Formatprüfung)."""
    eigenschaften = {}
    for name, typ, _ in FAKTEN[bereich]:
        eigenschaften[name] = {
            "type": "object",
            "properties": {
                "wert": {"type": "boolean"} if typ == "ja_nein" else {"type": ["number", "null"]},
                "seite": {"type": ["integer", "null"]},
                "zitat": {"type": "string"},
                "anmerkung": {"type": "string"},
            },
            "required": ["wert", "seite", "zitat", "anmerkung"],
            "additionalProperties": False,
        }
    return {"type": "object", "properties": eigenschaften, "required": list(eigenschaften),
            "additionalProperties": False}


def fakten_anleitung(bereich: str) -> str:
    """Die Fragen an das Modell als lesbare Liste."""
    zeilen = [f"- {name} ({'ja/nein' if typ == 'ja_nein' else 'Zahl oder null'}): {frage}"
              for name, typ, frage in FAKTEN[bereich]]
    return ("Beantworte zusätzlich diese Fakten. Für jeden Fakt mit wert true oder einer Zahl: Seite und wörtliches "
            "Zitat als Beleg angeben (bei Zahlen das Zitat mit der Ausgangszahl; eine eigene Rechnung kurz in "
            "\"anmerkung\" erklären). Bei false oder null: seite null und zitat leer.\n" + "\n".join(zeilen))


MINDESTLAENGE_ZITAT = 15


# Ausgeschriebene Zahlen wie „rund zwölf Prozent“ (Deutsch und Englisch; „ein“/„one“ fehlen bewusst, weil sie meist Artikel sind)
ZAHLWOERTER = {
    "eins": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5, "sechs": 6, "sieben": 7,
    "acht": 8, "neun": 9, "zehn": 10, "elf": 11, "zwölf": 12, "dreizehn": 13, "vierzehn": 14,
    "fünfzehn": 15, "sechzehn": 16, "siebzehn": 17, "achtzehn": 18, "neunzehn": 19, "zwanzig": 20,
    "dreißig": 30, "vierzig": 40, "fünfzig": 50, "sechzig": 60, "siebzig": 70, "achtzig": 80,
    "neunzig": 90, "hundert": 100,
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
    "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20,
    "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
    "ninety": 90, "hundred": 100,
}


def _zahlwoerter(text: str) -> list[float]:
    """Ausgeschriebene Zahlen im Text als Werte (nur ganze Wörter)."""
    return [float(ZAHLWOERTER[w]) for w in re.findall(r"[a-zäöüß]+", text.lower()) if w in ZAHLWOERTER]


def _zahl_im_text(wert: float, text: str) -> bool:
    """Steht der Wert (z. B. 38, 38,0, 38.0 oder „zwölf“) im Text?"""
    if any(abs(w - wert) < 0.051 for w in _zahlwoerter(text)):
        return True
    ziffern = re.findall(r"\d+(?:[.,]\d+)?", text)
    for z in ziffern:
        try:
            if abs(float(z.replace(",", ".")) - wert) < 0.051:
                return True
        except ValueError:
            pass
    return False


def beleg_ausreichend(fakt: dict, ist_zahl: bool) -> bool:
    """Regelwerk v2: strengere Belegprüfung zusätzlich zum wörtlichen Zitat.
    - Das Zitat muss mindestens 15 Zeichen lang sein (kein „ja“ oder Einzelwort).
    - Bei Zahlen muss das Zitat eine Zahl enthalten (Ziffern oder ausgeschrieben). Steht der Wert nicht selbst im Zitat,
      muss die Anmerkung erklären, wie er berechnet wurde."""
    zitat = " ".join(fakt.get("zitat", "").split())
    if len(zitat) < MINDESTLAENGE_ZITAT:
        return False
    if ist_zahl:
        if not re.search(r"\d", zitat) and not _zahlwoerter(zitat):
            return False
        if not _zahl_im_text(float(fakt["wert"]), zitat) and not fakt.get("anmerkung", "").strip():
            return False
    return True


class _Belege:
    """Hilfsobjekt für die Regeln: liefert nur belegte Fakten."""

    def __init__(self, fakten: dict, seiten: list[str], qoe: dict | None):
        self.fakten, self.seiten, self.qoe = fakten, seiten, qoe
        self.unbelegt: list[str] = []

    def _belegt(self, name: str) -> bool:
        f = self.fakten.get(name)
        if not f or f["wert"] in (False, None):
            return False
        ok = (f["seite"] is not None and zitat_pruefen(self.seiten, f["seite"], f["zitat"])
              and beleg_ausreichend(f, ist_zahl=not isinstance(f["wert"], bool)))
        f["zitat_geprueft"] = ok
        if not ok and name not in self.unbelegt:
            self.unbelegt.append(name)
        return ok

    def ja(self, name: str) -> bool:
        return self._belegt(name)

    def zahl(self, name: str) -> float | None:
        return self.fakten[name]["wert"] if self._belegt(name) else None

    def verschuldung(self) -> float | None:
        """Bevorzugt den im Code gerechneten QoE-Wert (konservativ, Net Debt weit), sonst den Wert laut Bericht."""
        if self.qoe and self.qoe.get("leverage_weit") is not None:
            return self.qoe["leverage_weit"]
        return self.zahl("verschuldungsgrad")

    def bereinigungen(self) -> float | None:
        """Bereinigungen in % des EBITDA: belegter Fakt, sonst aus der QoE-Rechnung."""
        wert = self.zahl("bereinigungen_prozent_ebitda")
        q = self.qoe
        if wert is None and q and q.get("ebitda_gefunden") and q.get("ebitda_berichtet"):
            wert = sum(abs(a["betrag"]) for a in q["anpassungen"]) / abs(q["ebitda_berichtet"]) * 100
        return wert

    def negatives_ebitda(self) -> bool:
        if self.ja("negatives_ebitda_mit_nettoverschuldung"):
            return True
        q = self.qoe
        return bool(q and q.get("ebitda_gefunden") and q["ebitda_konservativ"] <= 0 and q["net_debt_weit"] > 0)


def ampel_berechnen(bereich: str, fakten: dict, seiten: list[str], qoe: dict | None = None) -> dict:
    """Wendet die Regeln an. Ergebnis: Ampel, ausgelöste Regeln, unbelegte Fakten."""
    b = _Belege(fakten, seiten, qoe)
    ausloeser = [(stufe, text) for kat, stufe, text, bedingung in REGELN if kat == bereich and bedingung(b)]
    if any(s == "rot" for s, _ in ausloeser):
        ampel = "rot"
    elif ausloeser:
        ampel = "gelb"
    else:
        ampel = "gruen"
    # Auch nicht ausgelöste, aber behauptete Fakten prüfen, damit unbelegte sichtbar werden
    for name in fakten:
        b._belegt(name)
    return {"ampel": ampel, "ausloeser": ausloeser, "unbelegte_fakten": b.unbelegt}
