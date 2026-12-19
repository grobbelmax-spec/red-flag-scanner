"""
Export/Import-Modus: KI-Schritt ohne API
------------------------------
Statt Claude über die API aufzurufen (Abrechnung pro Nutzung), kann die Bewertung
auch in einer Chat-Oberfläche erfolgen:

  1. scanner.py --export   schreibt pro Kategorie eine Anfrage-Datei (Anweisung,
                           Antwortformat, ausgewählte Seiten) nach arbeit/<Firma>_<Jahr>/anfragen/
  2. Das Sprachmodell im Chat liest jede Anfrage und legt die Antwort als JSON-Datei nach
                           arbeit/<Firma>_<Jahr>/antworten/<kategorie>.json
  3. scanner.py --import   liest die Antworten ein, prüft Format und Zitate,
                           rechnet QoE und schreibt Onepager und Tabelle.

Ab Schritt 3 ist alles genau wie beim API-Weg.
"""

import json
import os


def arbeitsordner(firma: str, jahr: str) -> str:
    return os.path.join("arbeit", f"{firma.replace(' ', '_')}_{jahr}")


def exportieren(ordner: str, anfragen: dict) -> None:
    """anfragen: {name: (system_prompt, nutzer_text, schema)}"""
    os.makedirs(os.path.join(ordner, "anfragen"), exist_ok=True)
    os.makedirs(os.path.join(ordner, "antworten"), exist_ok=True)
    for name, (system, text, schema) in anfragen.items():
        inhalt = (f"# Anfrage: {name}\n\n## Rolle und Regeln\n\n{system}\n\n"
                  f"## Antwortformat\n\nAntworte ausschließlich mit JSON nach diesem Schema und speichere es als "
                  f"`antworten/{name}.json`:\n\n```json\n{json.dumps(schema, ensure_ascii=False, indent=2)}\n```\n\n"
                  f"## Aufgabe\n\n{text}\n")
        with open(os.path.join(ordner, "anfragen", f"{name}.md"), "w", encoding="utf-8") as datei:
            datei.write(inhalt)


def _pruefen(wert, schema: dict, pfad: str, fehler: list[str]) -> None:
    """Kleiner Formatprüfer: Typen, Pflichtfelder, erlaubte Werte, keine Zusatzfelder."""
    typ = schema.get("type")
    if isinstance(typ, list):   # z. B. ["number", "null"]: einer der Typen muss passen
        if wert is None and "null" in typ:
            return
        typ = next((t for t in typ if t != "null"), None)
    passt = {"object": dict, "array": list, "string": str, "boolean": bool}.get(typ)
    if typ == "integer":
        ok = isinstance(wert, int) and not isinstance(wert, bool)
    elif typ == "number":
        ok = isinstance(wert, (int, float)) and not isinstance(wert, bool)
    else:
        ok = passt is None or isinstance(wert, passt)
    if not ok:
        fehler.append(f"{pfad}: erwartet {typ}")
        return
    if "enum" in schema and wert not in schema["enum"]:
        fehler.append(f"{pfad}: '{wert}' nicht erlaubt ({', '.join(schema['enum'])})")
    if typ == "object":
        for feld in schema.get("required", []):
            if feld not in wert:
                fehler.append(f"{pfad}.{feld}: fehlt")
        for feld, inhalt in wert.items():
            if feld in schema.get("properties", {}):
                _pruefen(inhalt, schema["properties"][feld], f"{pfad}.{feld}", fehler)
            elif schema.get("additionalProperties") is False:
                fehler.append(f"{pfad}.{feld}: unbekanntes Feld")
    if typ == "array":
        for i, element in enumerate(wert):
            _pruefen(element, schema["items"], f"{pfad}[{i}]", fehler)


def einlesen(ordner: str, name: str, schema: dict) -> dict | None:
    """Liest eine Antwort ein. None, wenn es keine gibt. Fehler im Format brechen ab."""
    pfad = os.path.join(ordner, "antworten", f"{name}.json")
    if not os.path.exists(pfad):
        return None
    with open(pfad, encoding="utf-8") as datei:
        daten = json.load(datei)
    fehler: list[str] = []
    _pruefen(daten, schema, name, fehler)
    if fehler:
        raise ValueError(f"Antwort {pfad} passt nicht zum Format:\n  " + "\n  ".join(fehler))
    return daten
