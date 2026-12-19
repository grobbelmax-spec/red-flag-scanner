"""
Schritt 4: Bericht schreiben
----------------------------
Erstellt einen Onepager (Markdown) pro Unternehmen und hängt die Ampeln
an eine Sammeltabelle (CSV) an, die man in Excel öffnen und vergleichen kann.
"""

import csv
import os

AMPEL_SYMBOL = {"rot": "🔴", "gelb": "🟡", "gruen": "🟢", "keine_angaben": "⚪"}
PRUEF_HINWEIS = " ⚠️ *Zitat nicht wörtlich auf der Seite gefunden, bitte prüfen*"


def _zahl(wert: float) -> str:
    # 1234.5 -> "1.234,5" (deutsches Format)
    return f"{wert:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _qoe_abschnitt(q: dict) -> list[str]:
    e = q["einheit"]
    z = ["", "## Quality of Earnings light", ""]
    if not q["ebitda_gefunden"]:
        z.append("Kein Konzern-EBITDA im Bericht gefunden.")
    else:
        hinweis = "" if q["ebitda_zitat_geprueft"] else PRUEF_HINWEIS
        z += [f"EBITDA laut Bericht: **{_zahl(q['ebitda_berichtet'])} {e}** (S. {q['ebitda_seite']}){hinweis}", "",
              "| Bereinigung | Betrag | Einschätzung | Seite |", "|---|---:|---|---|"]
        for a in q["anpassungen"]:
            hinweis = "" if a["zitat_geprueft"] else " ⚠️"
            z.append(f"| {a['bezeichnung']} | {_zahl(a['betrag'])} | {a['einschaetzung']}: {a['kommentar']} | {a['seite']}{hinweis} |")
        z += ["", f"- Bereinigt (alle genannten Bereinigungen): **{_zahl(q['ebitda_bereinigt'])} {e}**",
              f"- Konservativ (nur nachvollziehbare Bereinigungen): **{_zahl(q['ebitda_konservativ'])} {e}**"]

    z += ["", "| Net-Debt-Posten | Art | Betrag | Seite |", "|---|---|---:|---|"]
    for p in q["net_debt_posten"]:
        hinweis = "" if p["zitat_geprueft"] else " ⚠️"
        z.append(f"| {p['bezeichnung']} | {p['art']} | {_zahl(p['betrag'])} | {p['seite']}{hinweis} |")
    z += ["", f"- Net Debt eng (Finanzschulden − Liquidität): **{_zahl(q['net_debt_eng'])} {e}**",
          f"- Net Debt weit (inkl. Leasing, Pensionen u. Ä.): **{_zahl(q['net_debt_weit'])} {e}**"]
    if q["leverage_weit"] is not None:
        z.append(f"- Verschuldungsgrad (Net Debt weit / EBITDA konservativ): **{q['leverage_weit']:.1f}x**".replace(".", ","))
    z += ["", "*Die KI hat nur Zahlen mit Beleg gesucht; alle Summen rechnet das Programm. ⚠️ = Beleg prüfen.*"]
    return z


def onepager_schreiben(pfad: str, firma: str, jahr: str, ergebnisse: dict, katalog: dict,
                       modus: str, qoe: dict | None = None) -> None:
    zeilen = [f"# Red-Flag-Screening: {firma} ({jahr})", ""]
    if modus == "demo":
        zeilen += ["> **DEMO ohne KI:** Ampeln beruhen nur auf Stichwort-Treffern, nicht auf einer Bewertung.", ""]
    zeilen += ["Outside-in-Screening auf Basis des Geschäftsberichts, "
               "ersetzt keine Due Diligence.", "", "## Überblick", "",
               "| Kategorie | Ampel | Kurzbegründung |", "|---|---|---|"]
    for schluessel, erg in ergebnisse.items():
        name = katalog[schluessel]["name"]
        begruendung = erg["begruendung"].replace("|", "/")   # "|" würde die Tabelle zerschießen
        zeilen.append(f"| {name} | {AMPEL_SYMBOL[erg['ampel']]} | {begruendung} |")

    for schluessel, erg in ergebnisse.items():
        zeilen += ["", f"## {katalog[schluessel]['name']}", ""]
        if "ausloeser" in erg:   # Ampel aus dem Regelwerk: welche Regel hat gegriffen?
            regeln_text = "; ".join(f"{AMPEL_SYMBOL[s]} {t}" for s, t in erg["ausloeser"]) or "keine Regel ausgelöst"
            zeilen += [f"*Ampel nach Regelwerk:* {regeln_text}", ""]
            for name, fakt in erg.get("fakten", {}).items():   # belegte Fakten mit Zitat zeigen
                if fakt["wert"] not in (False, None) and fakt.get("zitat_geprueft"):
                    wert = "ja" if fakt["wert"] is True else _zahl(fakt["wert"])
                    anmerkung = f" ({fakt['anmerkung']})" if fakt["anmerkung"] else ""
                    zeilen.append(f"- *{name.replace('_', ' ')}:* {wert}{anmerkung}, S. {fakt['seite']}: "
                                  f"„{fakt['zitat']}“")
            if any(f["wert"] not in (False, None) for f in erg.get("fakten", {}).values()):
                zeilen.append("")
            if erg.get("unbelegte_fakten"):
                zeilen += [f"*Nicht gewertet, weil das Zitat nicht bestätigt wurde:* "
                           f"{', '.join(erg['unbelegte_fakten'])} ⚠️", ""]
        if not erg["funde"]:
            zeilen.append("Keine Funde.")
        for fund in erg["funde"]:
            pruefvermerk = "" if fund.get("zitat_geprueft") else PRUEF_HINWEIS
            zeilen.append(f"- **[{fund['schwere']}]** {fund['beschreibung']} (S. {fund['seite']}): "
                          f"„{fund['zitat']}“{pruefvermerk}")
        if erg["fragen_management"]:
            zeilen += ["", "**Fragen an das Management:**"]
            zeilen += [f"- {frage}" for frage in erg["fragen_management"]]

    if qoe is not None:
        zeilen += _qoe_abschnitt(qoe)

    with open(pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(zeilen) + "\n")


def tabelle_ergaenzen(pfad: str, firma: str, jahr: str, ergebnisse: dict, modus: str) -> None:
    """Hängt die Ergebnisse an die Sammeltabelle an. Ein erneuter Lauf derselben
    Firma/Jahr/Modus-Kombination ersetzt die alten Zeilen."""
    kopf = ["Firma", "Jahr", "Modus", "Kategorie", "Ampel", "Anzahl Funde", "davon hoch"]
    zeilen = []
    if os.path.exists(pfad):
        with open(pfad, newline="", encoding="utf-8") as datei:
            zeilen = [z for z in csv.DictReader(datei, delimiter=";")
                      if not (z["Firma"] == firma and z["Jahr"] == str(jahr) and z["Modus"] == modus)]
    for schluessel, erg in ergebnisse.items():
        hoch = sum(1 for f in erg["funde"] if f["schwere"] == "hoch")
        zeilen.append({"Firma": firma, "Jahr": jahr, "Modus": modus, "Kategorie": schluessel,
                       "Ampel": erg["ampel"], "Anzahl Funde": len(erg["funde"]), "davon hoch": hoch})
    with open(pfad, "w", newline="", encoding="utf-8") as datei:
        writer = csv.DictWriter(datei, fieldnames=kopf, delimiter=";")   # Semikolon für deutsches Excel
        writer.writeheader()
        writer.writerows(zeilen)
