"""
Schritt 3: KI-Analyse mit Claude
--------------------------------
Pro Kategorie schicken wir die vorgefilterten Seiten an Claude und bekommen
eine feste Struktur zurück: belegte Fakten (z. B. "Covenant gebrochen: ja,
Seite, Zitat"), Funde mit Seitenzahl und Zitat und Fragen an das Management.
Danach prüfen wir selbst, ob jedes Zitat wirklich auf der angegebenen Seite
steht. Die Ampel vergibt nicht das Modell, sondern das Regelwerk in
regeln.py aus den belegten Fakten.
"""

import json
import re
import unicodedata

from bausteine import kosten

MODELL = "claude-opus-5-5"

# Die Antwortstruktur, an die sich Claude halten muss (JSON-Schema).
# Für Prüfbereiche mit Regelwerk kommt "fakten" hinzu (siehe antwort_schema),
# für eigene Prüfkataloge ohne Regelwerk vergibt das Modell die Ampel selbst.
ANTWORT_SCHEMA = {
    "type": "object",
    "properties": {
        "ampel": {"type": "string", "enum": ["rot", "gelb", "gruen", "keine_angaben"]},
        "begruendung": {"type": "string"},
        "funde": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "beschreibung": {"type": "string"},
                    "seite": {"type": "integer"},
                    "zitat": {"type": "string"},
                    "schwere": {"type": "string", "enum": ["hoch", "mittel", "niedrig"]},
                },
                "required": ["beschreibung", "seite", "zitat", "schwere"],
                "additionalProperties": False,
            },
        },
        "fragen_management": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["ampel", "begruendung", "funde", "fragen_management"],
    "additionalProperties": False,
}

SYSTEM_PROMPT = """Du bist Analyst in einem Financial-Due-Diligence-Team und machst ein
Red-Flag-Screening auf Basis eines öffentlichen Geschäftsberichts (Outside-in, ohne Datenraum).

Regeln:
- Stütze jede Aussage auf die mitgeschickten Seiten. Nichts ergänzen, was dort nicht steht.
- "zitat" muss ein wörtlicher, kurzer Ausschnitt (max. 1-2 Sätze) von genau der angegebenen Seite sein.
- Wenn Fakten abgefragt werden: Beantworte jeden Fakt nur auf Basis der Seiten. Die Ampel berechnet
  danach ein festes Regelwerk aus den belegten Fakten; ein Fakt ohne bestätigtes Zitat zählt nicht.
- Sonst Ampel: "rot" = wesentliches Risiko mit möglicher Kaufpreis- oder Vertragsrelevanz,
  "gelb" = beobachten bzw. im Datenraum vertiefen, "gruen" = keine Auffälligkeiten,
  "keine_angaben" = die Seiten enthalten zu dieser Kategorie nichts Verwertbares.
- "begruendung": 1-3 Sätze, die die wichtigsten Fakten zusammenfassen.
- Formuliere 2-4 konkrete Fragen, die ein Käufer dem Management stellen würde.
- Schreibe auf Deutsch, knapp und sachlich."""


def seiten_als_text(seiten: list[str], seitennummern: list[int]) -> str:
    teile = [f"=== Seite {nr} ===\n{seiten[nr - 1]}" for nr in seitennummern]
    return "\n\n".join(teile)


def normalisieren(text: str) -> str:
    # Leerzeichen, Zeilenumbrüche und Silbentrennung angleichen, damit der Zitatvergleich fair ist
    # Unsichtbare Steuerzeichen und weiche Trennstriche aus der PDF-Umwandlung entfernen
    text = re.sub(r"[\x00-\x08\x0b-\x1f\u00ad]", "", text)
    # Ligaturen wie „ﬁ“ in normale Buchstaben zerlegen (NFKC)
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"-[ \t]*\n\s*", "", text).lower()
    return re.sub(r"\s+", " ", text).strip()


def zitat_pruefen(seiten: list[str], seite: int, zitat: str) -> bool:
    """True, wenn das Zitat wörtlich auf der angegebenen Seite steht."""
    if not 1 <= seite <= len(seiten) or not zitat.strip():
        return False
    return normalisieren(zitat) in normalisieren(seiten[seite - 1])


def ki_anfrage(client, system: str, nutzer_text: str, schema: dict, zaehler: kosten.Zaehler) -> dict | None:
    """Schickt eine Anfrage an Claude und gibt die Antwort als Python-Dictionary zurück.
    Gibt None zurück, falls die KI die Anfrage ablehnt."""
    antwort = client.beta.messages.create(
        model=MODELL,
        max_tokens=16000,
        system=system,
        messages=[{"role": "user", "content": nutzer_text}],
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": schema}},
        # Falls Claude eine Anfrage ablehnt, springt automatisch ein anderes Modell ein
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    zaehler.hinzufuegen(antwort.usage.input_tokens, antwort.usage.output_tokens)

    if antwort.stop_reason == "refusal":
        return None
    text = next(block.text for block in antwort.content if block.type == "text")
    return json.loads(text)


def antwort_schema(bereich: str) -> dict:
    """Schema für einen Prüfbereich: mit Regelwerk ohne eigene Ampel, dafür mit Fakten."""
    from bausteine import regeln
    if bereich not in regeln.FAKTEN:
        return ANTWORT_SCHEMA
    eigenschaften = {k: v for k, v in ANTWORT_SCHEMA["properties"].items() if k != "ampel"}
    eigenschaften["fakten"] = regeln.fakten_schema(bereich)
    return {"type": "object", "properties": eigenschaften, "required": list(eigenschaften),
            "additionalProperties": False}


def anfrage_kategorie(seiten: list[str], seitennummern: list[int], kategorie: dict, firma: str,
                      bereich: str | None = None) -> str:
    """Baut den Text, den die KI für eine Kategorie bekommt (für API und Export/Import-Modus gleich)."""
    from bausteine import regeln
    pruefpunkte = "\n".join(f"- {p}" for p in kategorie["pruefpunkte"])
    fakten = f"{regeln.fakten_anleitung(bereich)}\n\n" if bereich in regeln.FAKTEN else ""
    return (
        f"Unternehmen: {firma}\n"
        f"Kategorie: {kategorie['name']}\n\n"
        f"Prüfpunkte:\n{pruefpunkte}\n\n"
        f"{fakten}"
        f"Relevante Seiten aus dem Geschäftsbericht:\n\n"
        f"{seiten_als_text(seiten, seitennummern)}"
    )


def antwort_verarbeiten(ergebnis: dict | None, seiten: list[str]) -> dict:
    """Prüft die Zitate einer KI-Antwort (egal ob von der API oder aus dem Export/Import-Modus)."""
    if ergebnis is None:
        return {"ampel": "keine_angaben", "begruendung": "Die KI hat die Analyse abgelehnt.",
                "funde": [], "fragen_management": []}
    # Eigene Kontrolle: Steht das Zitat wirklich auf der angegebenen Seite?
    for fund in ergebnis["funde"]:
        fund["zitat_geprueft"] = zitat_pruefen(seiten, fund["seite"], fund["zitat"])
    return ergebnis


def ampeln_anwenden(ergebnisse: dict, seiten: list[str], qoe: dict | None = None) -> None:
    """Setzt für alle Prüfbereiche mit Fakten die Ampel nach dem Regelwerk (nach der QoE-Rechnung aufrufen)."""
    from bausteine import regeln
    for bereich, erg in ergebnisse.items():
        if "fakten" in erg:
            erg.update(regeln.ampel_berechnen(bereich, erg["fakten"], seiten, qoe))


def kategorie_pruefen(client, seiten: list[str], seitennummern: list[int],
                      kategorie: dict, firma: str, zaehler: kosten.Zaehler, bereich: str | None = None) -> dict:
    """API-Weg: Anfrage bauen, an Claude schicken, Antwort prüfen."""
    nutzer_text = anfrage_kategorie(seiten, seitennummern, kategorie, firma, bereich)
    ergebnis = ki_anfrage(client, SYSTEM_PROMPT, nutzer_text, antwort_schema(bereich), zaehler)
    return antwort_verarbeiten(ergebnis, seiten)
