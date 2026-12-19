"""
Quality of Earnings light
-------------------------
In einer echten Financial Due Diligence sind zwei Fragen zentral:
1. Wie hoch ist das "normale", nachhaltige Ergebnis? -> bereinigtes EBITDA
   (berichtetes EBITDA plus/minus Sondereffekte wie Restrukturierung, Verkaufsgewinne)
2. Was zählt alles als Schulden? -> Net Debt
   (Finanzschulden + schuldenähnliche Posten wie Leasing und Pensionen - flüssige Mittel)

Die KI SUCHT die Zahlen mit Beleg im Bericht. Das RECHNEN macht der Code,
damit jede Summe nachvollziehbar ist.
"""

from bausteine.ki_analyse import ki_anfrage, seiten_als_text, zitat_pruefen
from bausteine.vorfilter import relevante_seiten_gruppen

# Pro Gruppe holt der Vorfilter eigene Seiten, damit seltene Tabellen nicht untergehen
SUCHGRUPPEN = [
    ["ebitda"],
    ["sondereffekt", "einmaleffekt", "bereinigt", "adjusted", "non-gaap"],
    ["wertminderung", "impairment", "veräußerungsgewinn", "erzielte gewinn"],
    ["nettofinanzschulden", "nettofinanzverschuldung", "nettoverschuldung", "net debt"],
    ["finanzschulden", "finanzverbindlichkeiten", "liquide mittel", "zahlungsmittel",
     "cash and cash equivalents", "convertible notes", "long-term debt", "total debt"],
    ["leasingverbindlichkeiten", "lease liabilit"],
    ["pensionsrückstellungen", "rückstellungen für pensionen", "pensionsverpflichtungen"],
]
SUCHBEGRIFFE = [b for gruppe in SUCHGRUPPEN for b in gruppe]

_BELEG = {
    "seite": {"type": "integer"},
    "zitat": {"type": "string"},
}

SCHEMA = {
    "type": "object",
    "properties": {
        "einheit": {"type": "string", "description": "z. B. 'Mio. EUR'"},
        "ebitda_gefunden": {"type": "boolean"},
        "ebitda_berichtet": {"type": "number"},
        "ebitda_seite": {"type": "integer"},
        "ebitda_zitat": {"type": "string"},
        "anpassungen": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "bezeichnung": {"type": "string"},
                    "betrag": {"type": "number", "description": "positiv = wird zum EBITDA addiert (Aufwand herausgerechnet), negativ = wird abgezogen (Ertrag herausgerechnet)"},
                    "einschaetzung": {"type": "string", "enum": ["nachvollziehbar", "fraglich"]},
                    "kommentar": {"type": "string"},
                    **_BELEG,
                },
                "required": ["bezeichnung", "betrag", "einschaetzung", "kommentar", "seite", "zitat"],
                "additionalProperties": False,
            },
        },
        "net_debt_posten": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "bezeichnung": {"type": "string"},
                    "betrag": {"type": "number", "description": "immer positiv angeben"},
                    "art": {"type": "string", "enum": ["finanzschulden", "schuldenaehnlich", "liquiditaet"]},
                    **_BELEG,
                },
                "required": ["bezeichnung", "betrag", "art", "seite", "zitat"],
                "additionalProperties": False,
            },
        },
    },
    "required": ["einheit", "ebitda_gefunden", "ebitda_berichtet", "ebitda_seite", "ebitda_zitat",
                 "anpassungen", "net_debt_posten"],
    "additionalProperties": False,
}

SYSTEM_PROMPT = """Du bist Analyst in einem Financial-Due-Diligence-Team und bereitest eine
"Quality of Earnings light"-Analyse auf Basis eines öffentlichen Geschäftsberichts vor.

Aufgabe:
- Finde das berichtete EBITDA des Konzerns für das Berichtsjahr (nicht Vorjahr, nicht Segment).
  Wird kein EBITDA berichtet: ebitda_gefunden = false, Betrag 0.
- Liste die Sondereffekte bzw. Bereinigungen auf, die das Unternehmen selbst nennt. Beurteile jeweils,
  ob die Bereinigung nachvollziehbar oder fraglich ist (z. B. "einmalige" Kosten, die jedes Jahr auftreten).
- Liste die Posten für eine Net-Debt-Überleitung: Finanzschulden, schuldenähnliche Posten
  (Leasing, Pensionen, ggf. weitere) und flüssige Mittel. Beträge immer positiv.
- Alle Beträge in derselben Einheit, die du in "einheit" angibst.
- Jede Zahl braucht Seite und ein wörtliches kurzes Zitat von genau dieser Seite.
- Nur Zahlen aus den mitgeschickten Seiten. Nichts schätzen oder ergänzen.
- Rechne NICHT selbst, das macht das Programm."""


def qoe_seiten(seiten: list[str]) -> list[int]:
    return relevante_seiten_gruppen(seiten, SUCHGRUPPEN, max_seiten=16)


def anfrage_qoe(seiten: list[str], firma: str) -> str | None:
    """Baut den Text für die QoE-Anfrage (für API und Export/Import-Modus gleich)."""
    seitennummern = qoe_seiten(seiten)
    if not seitennummern:
        return None
    return (f"Unternehmen: {firma}\n\nRelevante Seiten aus dem Geschäftsbericht:\n\n"
            f"{seiten_als_text(seiten, seitennummern)}")


def qoe_analysieren(client, seiten: list[str], firma: str, zaehler) -> dict | None:
    """API-Weg."""
    nutzer_text = anfrage_qoe(seiten, firma)
    if nutzer_text is None:
        return None
    daten = ki_anfrage(client, SYSTEM_PROMPT, nutzer_text, SCHEMA, zaehler)
    if daten is None:
        return None
    return berechnen(daten, seiten)


def berechnen(daten: dict, seiten: list[str]) -> dict:
    """Rechnet bereinigtes EBITDA, Net Debt und Verschuldungsgrad aus den gefundenen Posten."""
    daten["ebitda_zitat_geprueft"] = zitat_pruefen(seiten, daten["ebitda_seite"], daten["ebitda_zitat"])
    for posten in daten["anpassungen"] + daten["net_debt_posten"]:
        posten["zitat_geprueft"] = zitat_pruefen(seiten, posten["seite"], posten["zitat"])

    summe_anpassungen = sum(a["betrag"] for a in daten["anpassungen"])
    daten["ebitda_bereinigt"] = daten["ebitda_berichtet"] + summe_anpassungen
    # Variante "konservativ": nur nachvollziehbare Bereinigungen anerkennen
    daten["ebitda_konservativ"] = daten["ebitda_berichtet"] + sum(
        a["betrag"] for a in daten["anpassungen"] if a["einschaetzung"] == "nachvollziehbar")

    def summe(art):
        return sum(p["betrag"] for p in daten["net_debt_posten"] if p["art"] == art)

    daten["finanzschulden"] = summe("finanzschulden")
    daten["schuldenaehnlich"] = summe("schuldenaehnlich")
    daten["liquiditaet"] = summe("liquiditaet")
    daten["net_debt_eng"] = daten["finanzschulden"] - daten["liquiditaet"]
    daten["net_debt_weit"] = daten["net_debt_eng"] + daten["schuldenaehnlich"]

    basis = daten["ebitda_konservativ"]
    daten["leverage_weit"] = daten["net_debt_weit"] / basis if daten["ebitda_gefunden"] and basis > 0 else None
    return daten
