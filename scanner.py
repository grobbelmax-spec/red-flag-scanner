"""
Red-Flag-Scanner – Startpunkt
=============================
Aufruf im Terminal (im Ordner red-flag-scanner):

  Kostenlos, zeigt nur Vorfilter und geschätzte Kosten:
    python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --ohne-ki

  Kostenlos, kompletter Durchlauf mit Stichwort-Baseline statt KI:
    python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --demo

  Export/Import-Modus (kein API-Konto nötig, Bewertung durch Claude im Chat):
    python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe --export
    ... Claude legt die Antworten in arbeit/Beispiel_AG_2025/antworten/ ab ...
    python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe --import

  Echte Analyse über die API (kostet Geld), optional mit Quality of Earnings light:
    python3 scanner.py berichte/Beispiel_AG_2025.pdf --firma "Beispiel AG" --jahr 2025 --qoe
"""

import argparse
import os

import yaml

from bausteine import abo_modus, demo, kosten
from bausteine.bericht import onepager_schreiben, tabelle_ergaenzen
from bausteine.folien import folien_schreiben
from bausteine.ki_analyse import seiten_als_text
from bausteine.pdf_lesen import seiten_lesen
from bausteine.vorfilter import relevante_seiten


def main():
    parser = argparse.ArgumentParser(description="Prüft einen Geschäftsbericht auf Due-Diligence-Red-Flags.")
    parser.add_argument("pdf", help="Pfad zum Geschäftsbericht (PDF)")
    parser.add_argument("--firma", required=True, help="Name des Unternehmens")
    parser.add_argument("--jahr", required=True, help="Geschäftsjahr des Berichts")
    parser.add_argument("--katalog", default="pruefkatalog.yaml", help="Welcher Prüfkatalog verwendet wird")
    modus = parser.add_mutually_exclusive_group()
    modus.add_argument("--ohne-ki", action="store_true", help="Nur Vorfilter und Kostenschätzung")
    modus.add_argument("--demo", action="store_true", help="Kompletter Durchlauf mit Stichwort-Baseline, ohne KI")
    modus.add_argument("--export", action="store_true", help="Export/Import-Modus: Anfragen für Claude im Chat schreiben")
    modus.add_argument("--import", dest="importieren", action="store_true",
                       help="Export/Import-Modus: Antworten von Claude einlesen und Bericht erstellen")
    parser.add_argument("--qoe", action="store_true", help="Zusätzlich Quality of Earnings light (nicht im Demo-Modus)")
    parser.add_argument("--ja", action="store_true", help="Kostenabfrage überspringen")
    args = parser.parse_args()

    # Prüfkatalog laden
    with open(args.katalog, encoding="utf-8") as datei:
        katalog = yaml.safe_load(datei)["kategorien"]

    # Schritt 1: PDF lesen
    seiten = seiten_lesen(args.pdf)
    leer = sum(1 for s in seiten if not s.strip())
    print(f"{len(seiten)} Seiten gelesen ({leer} ohne Text, z. B. Bilder).")

    # Schritt 2: Vorfilter je Kategorie
    auswahl = {schluessel: relevante_seiten(seiten, kat["suchbegriffe"]) for schluessel, kat in katalog.items()}
    for schluessel, seitennummern in auswahl.items():
        print(f"  {katalog[schluessel]['name']}: Seiten {seitennummern or '–'}")

    # Export/Import-Modus, Teil 1: Anfragen schreiben und fertig
    if args.export:
        from bausteine import ki_analyse, qoe
        ordner = abo_modus.arbeitsordner(args.firma, args.jahr)
        anfragen = {s: (ki_analyse.SYSTEM_PROMPT,
                        ki_analyse.anfrage_kategorie(seiten, nrn, katalog[s], args.firma, s),
                        ki_analyse.antwort_schema(s))
                    for s, nrn in auswahl.items() if nrn}
        if args.qoe:
            text = qoe.anfrage_qoe(seiten, args.firma)
            if text:
                anfragen["qoe"] = (qoe.SYSTEM_PROMPT, text, qoe.SCHEMA)
        abo_modus.exportieren(ordner, anfragen)
        print(f"\n{len(anfragen)} Anfragen geschrieben nach {ordner}/anfragen/")
        print(f"Antworten als JSON nach {ordner}/antworten/ legen, dann mit --import weitermachen.")
        return

    # Kostenschätzung für einen Lauf über die API (im Export/Import-Modus irrelevant)
    if not args.importieren:
        anfragen = [seiten_als_text(seiten, nrn) for nrn in auswahl.values() if nrn]
        if args.qoe:
            from bausteine.qoe import qoe_seiten
            anfragen.append(seiten_als_text(seiten, qoe_seiten(seiten)))
        ein, aus, dollar = kosten.schaetzen(anfragen)
        print(f"\nGeschätzte Kosten eines API-Laufs: ca. {kosten.betrag(dollar)} "
              f"({len(anfragen)} Anfragen, ~{kosten.tausender(ein)} Eingabe- und ~{kosten.tausender(aus)} Ausgabe-Tokens)")

    if args.ohne_ki:
        return

    os.makedirs("ergebnisse", exist_ok=True)
    qoe_ergebnis = None

    if args.importieren:
        # Export/Import-Modus, Teil 2: Antworten einlesen, prüfen, weiter wie beim API-Weg
        from bausteine import ki_analyse, qoe
        modus_name = "ki"
        ordner = abo_modus.arbeitsordner(args.firma, args.jahr)
        ergebnisse = {}
        fehlend = []
        for schluessel, seitennummern in auswahl.items():
            antwort = abo_modus.einlesen(ordner, schluessel, ki_analyse.antwort_schema(schluessel))
            if not seitennummern:
                antwort = {"ampel": "keine_angaben", "begruendung": "Keine passenden Seiten gefunden.",
                           "funde": [], "fragen_management": []}
            elif antwort is None:
                fehlend.append(schluessel)
                continue
            ergebnisse[schluessel] = ki_analyse.antwort_verarbeiten(antwort, seiten)
        if fehlend:
            print(f"Es fehlen Antworten für: {', '.join(fehlend)}. Abbruch.")
            return
        if args.qoe:
            daten = abo_modus.einlesen(ordner, "qoe", qoe.SCHEMA)
            qoe_ergebnis = qoe.berechnen(daten, seiten) if daten else None
            if daten is None:
                print("Hinweis: keine QoE-Antwort gefunden, Abschnitt wird ausgelassen.")
        ki_analyse.ampeln_anwenden(ergebnisse, seiten, qoe_ergebnis)
    elif args.demo:
        # Schritt 3 (Demo): Stichwort-Baseline statt KI
        modus_name = "demo"
        ergebnisse = {s: demo.kategorie_baseline(seiten, nrn, katalog[s]) for s, nrn in auswahl.items()}
        if args.qoe:
            print("Hinweis: Quality of Earnings light braucht die KI und wird im Demo-Modus übersprungen.")
    else:
        if not args.ja and input("Echten KI-Lauf starten? (j/n) ").strip().lower() != "j":
            print("Abgebrochen.")
            return
        # Schritt 3: KI-Analyse (erst hier wird anthropic gebraucht)
        import anthropic
        from bausteine.ki_analyse import kategorie_pruefen
        from bausteine.qoe import qoe_analysieren

        modus_name = "ki"
        client = anthropic.Anthropic()
        zaehler = kosten.Zaehler()
        ergebnisse = {}
        for schluessel, seitennummern in auswahl.items():
            if not seitennummern:
                ergebnisse[schluessel] = {"ampel": "keine_angaben", "begruendung": "Keine passenden Seiten gefunden.",
                                          "funde": [], "fragen_management": []}
                continue
            print(f"Analysiere: {katalog[schluessel]['name']} ...")
            ergebnisse[schluessel] = kategorie_pruefen(client, seiten, seitennummern, katalog[schluessel],
                                                       args.firma, zaehler, schluessel)
        if args.qoe:
            print("Analysiere: Quality of Earnings light ...")
            qoe_ergebnis = qoe_analysieren(client, seiten, args.firma, zaehler)
        from bausteine.ki_analyse import ampeln_anwenden
        ampeln_anwenden(ergebnisse, seiten, qoe_ergebnis)
        print(f"Tatsächliche Kosten: {kosten.betrag(zaehler.kosten())} "
              f"({kosten.tausender(zaehler.eingabe)} Eingabe-, {kosten.tausender(zaehler.ausgabe)} Ausgabe-Tokens)")

    # Schritt 4: Bericht schreiben
    endung = "_DEMO" if modus_name == "demo" else ""
    dateiname = f"ergebnisse/{args.firma.replace(' ', '_')}_{args.jahr}{endung}.md"
    onepager_schreiben(dateiname, args.firma, args.jahr, ergebnisse, katalog, modus_name, qoe_ergebnis)
    tabelle_ergaenzen("ergebnisse/uebersicht.csv", args.firma, args.jahr, ergebnisse, modus_name)
    foliendatei = dateiname.replace(".md", ".pptx")
    folien_schreiben(foliendatei, args.firma, args.jahr, ergebnisse, katalog, modus_name, qoe_ergebnis)
    print(f"Fertig: {dateiname}, {foliendatei} und ergebnisse/uebersicht.csv")


if __name__ == "__main__":
    try:
        main()
    except ValueError as fehler:   # z. B. eine Antwort im Export/Import-Modus im falschen Format
        print(f"Fehler: {fehler}")
