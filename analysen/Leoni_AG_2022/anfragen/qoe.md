# Anfrage: qoe

## Rolle und Regeln

Du bist Analyst in einem Financial-Due-Diligence-Team und bereitest eine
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
- Rechne NICHT selbst, das macht das Programm.

## Antwortformat

Antworte ausschließlich mit JSON nach diesem Schema und speichere es als `antworten/qoe.json`:

```json
{
  "type": "object",
  "properties": {
    "einheit": {
      "type": "string",
      "description": "z. B. 'Mio. EUR'"
    },
    "ebitda_gefunden": {
      "type": "boolean"
    },
    "ebitda_berichtet": {
      "type": "number"
    },
    "ebitda_seite": {
      "type": "integer"
    },
    "ebitda_zitat": {
      "type": "string"
    },
    "anpassungen": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "bezeichnung": {
            "type": "string"
          },
          "betrag": {
            "type": "number",
            "description": "positiv = wird zum EBITDA addiert (Aufwand herausgerechnet), negativ = wird abgezogen (Ertrag herausgerechnet)"
          },
          "einschaetzung": {
            "type": "string",
            "enum": [
              "nachvollziehbar",
              "fraglich"
            ]
          },
          "kommentar": {
            "type": "string"
          },
          "seite": {
            "type": "integer"
          },
          "zitat": {
            "type": "string"
          }
        },
        "required": [
          "bezeichnung",
          "betrag",
          "einschaetzung",
          "kommentar",
          "seite",
          "zitat"
        ],
        "additionalProperties": false
      }
    },
    "net_debt_posten": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "bezeichnung": {
            "type": "string"
          },
          "betrag": {
            "type": "number",
            "description": "immer positiv angeben"
          },
          "art": {
            "type": "string",
            "enum": [
              "finanzschulden",
              "schuldenaehnlich",
              "liquiditaet"
            ]
          },
          "seite": {
            "type": "integer"
          },
          "zitat": {
            "type": "string"
          }
        },
        "required": [
          "bezeichnung",
          "betrag",
          "art",
          "seite",
          "zitat"
        ],
        "additionalProperties": false
      }
    }
  },
  "required": [
    "einheit",
    "ebitda_gefunden",
    "ebitda_berichtet",
    "ebitda_seite",
    "ebitda_zitat",
    "anpassungen",
    "net_debt_posten"
  ],
  "additionalProperties": false
}
```

## Aufgabe

Unternehmen: Leoni AG

Relevante Seiten aus dem Geschäftsbericht:

=== Seite 47 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Grundlagen des Konzerns
§§ 289f und 315d HGB, die auf der Internetseite der Gesellschaft
( www.leoni.com/de/investor-relations/corporate-governance/) 
öffentlich zugänglich ist.
1.8. Steuerung des operativen Geschäfts
Die wesentlichen finanziellen Leistungsindikatoren für den 
LEONI-Konzern bildeten im Berichtsjahr der Umsatz, das EBIT 
vor Sondereffekten1
 und der Free Cashflow. Die Steuerung der 
beiden Divisionen erfolgte über den Umsatz und das EBIT vor 
Sondereffekten. Beim EBIT vor Sondereffekten wurde das Ergebnis um außergewöhnliche Einmaleffekte bereinigt, um eine leichtere Vergleichbarkeit zwischen den Perioden und eine bessere 
Interpretation der operativen Ertragskraft zu ermöglichen. Die 
Sondereffekte beinhalten Effekte aus der Refinanzierung des 
Konzerns, aus Restrukturierungsmaßnahmen, aus M&A-Transaktionen sowie Sonderkosten im Zusammenhang mit dem Krieg 
in der Ukraine. Effekte aus der Refinanzierung betreffen die 
im Zuge der anstehenden Refinanzierung anfallenden Kosten 
inkl. im Zusammenhang mit der Refinanzierung stehende Wertminderungen, Berater-, Banken- und Anwaltskosten, außer Kosten, 
die den Zinsaufwendungen zugerechnet werden. Restrukturierungsmaßnahmen enthalten unter anderem damit einhergehende 
außerplanmäßige Wertberichtigungen von Vermögenswerten 
sowie die Bildung/Auflösung von Restrukturierungsrückstellungen, 
soweit sie im Zusammenhang mit einem Restrukturierungsprogramm oder Standortschließungen stehen. M&A-Transaktionen 
umfassen Effekte aus der Vorbereitung sowie der Durchführung 
von Erwerben und Verkäufen ganzer Geschäftseinheiten. Sonderkosten im Zusammenhang mit dem Krieg in der Ukraine beinhalten 
insbesondere daraus resultierende Wertberichtigungen. Konkrete 
Informationen zur Entwicklung dieser Steuerungskennzahlen im 
abgelaufenen Geschäftsjahr enthält das Kapitel   Geschäftsverlauf im Überblick und Vergleich mit der Prognose. In den 
nachfolgenden Kapiteln zusätzlich aufgeführte Kennzahlen und 
Leistungsindikatoren dienen dem besseren Verständnis und 
der weiteren Erläuterung des Geschäftsverlaufs sowie der Vermögens-, Finanz- und Ertragslage.
um volatilen Abrufen künftig noch flexibler zu begegnen und unsere
Prozesse weitergehend zu automatisieren. Für die synchronisierte
Weiterentwicklung der Themen Automatisierung und zonale Architektur wurde 2022 das Innovation Industrialization Center an unserem zentralen Bordnetz-Standort Kitzingen eröffnet. Details dazu 
enthält der   Segmentbericht / Bericht aus den Unternehmensbereichen. Unsere Organisationsstrukturen wurden auf Basis der 
im Programm NextGenWSD festgelegten, stringent funktionalen 
Ausrichtung weiter optimiert. Im Bereich Nachhaltigkeit wurde das 
Programm ReWire gestartet, das die Klimaneutralität unseres Unternehmens bis zum Jahr 2045 zum Ziel hat. Details dazu enthält 
die   Nichtfinanzielle Erklärung.
Weitere Informationen über die Fortschritte, die wir 2022 bei der 
Umsetzung unserer Strategie erreicht haben, enthalten die Kapitel  
Wichtige Ereignisse, Segmentbericht / Bericht aus den Unternehmensbereichen, Beschaffung sowie Forschung & Entwicklung.
1.7. Unternehmensführung
(Angaben nach §§ 289f und 315d HGB) 
Die Unternehmensführung von LEONI orientiert sich an den Grundsätzen des Deutschen Corporate Governance Kodex. Verantwortlich für die Unternehmensführung ist der Vorstand. Seine Arbeit 
wird durch den Aufsichtsrat überwacht. Der Vorstand legt die 
Konzernstrategie fest und erarbeitet gemeinsam mit den Verantwortlichen der Unternehmensbereiche bzw. der einzelnen Geschäftsfelder geeignete Maßnahmen zu ihrer Umsetzung. Weitere Informationen enthält die Erklärung zur Unternehmensführung nach 1 Für 2021 wurde das EBIT vor Sondereffekten gemäß der ab 2022 gültigen Definition berechnet.



=== Seite 56 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Wirtschaftsbericht
eingesetzt. Per 31. Dezember 2022 waren an Factoring-Unternehmen im Rahmen geschlossener Reverse-Factoring-Vereinbarungen Verbindlichkeiten aus Lieferungen und Leistungen in 
Höhe von 112 Mio. € (Vorjahr: 142 Mio. €) übertragen. Aufgrund der 
Vorbereitung des geplanten BG AM-Verkaufs war das ReverseFactoring-Volumen niedriger als im Vorjahr.
Free Cashflow des LEONI-Konzerns inklusive Veräußerungseffekt 
bei 126 Mio. €
Der Cashflow aus der laufenden Geschäftstätigkeit des LEONIKonzerns reduzierte sich 2022 auf 63 Mio. € (Vorjahr: 150 Mio. €).
Ursächlich dafür war das deutlich verschlechterte EBIT vor Sondereffekten. Gegenläufig wirkten positive Effekte aus Verbesserungen beim Working Capital. Hier sind insbesondere ein höheres Volumen beim Factoring, ein geringerer Bestandsaufbau bei 
den Vorräten und – trotz geringerem Volumen beim Reverse Factoring – höhere Verbindlichkeiten zu nennen.
Aus Investitionstätigkeit ergab sich in der Berichtsperiode ein 
Cashflow von 63 Mio. € (Vorjahr: -162 Mio. €). Dabei ist zunächst 
zu berücksichtigen, dass die Auszahlungen für Investitionen in 
Sachanlagen und immaterielle Vermögenswerte von 175 Mio. € 
im Vorjahr auf nun 233 Mio. € gestiegen sind. Als Grund sind hier 
im Wesentlichen Ausgaben für Duplizierung von Produktionskapazitäten wegen des Ukraine-Kriegs in der Wiring Systems
Division zur Sicherstellung der Lieferfähigkeit zu nennen. Diese 
Auszahlungen wurden jedoch von Nettozuflüssen aus der Veräußerung von WCS-Teilbereichen, insbesondere der BG IN, in Höhe von 281 Mio. € (Vorjahr: 9 Mio. €) überkompensiert. In Summe 
führte dies zu einem positiven Cashflow aus Investitionstätigkeit. 
Der Free Cashflow verbesserte sich daher von -12 Mio. € auf
126 Mio. €. Ohne Veräußerungseffekte belief sich der Free Cashflow auf -155 Mio. € (Vorjahr: -21 Mio. €).
Der Cashflow aus Finanzierungstätigkeit lag bei -87 Mio. € (Vorjahr: 
-16 Mio. €). Den Zuflüssen aus der Aufnahme von Finanzschulden
in Höhe von 188 Mio. € (Vorjahr: 113 Mio. €) standen Abflüsse aus 
Tilgungen von Finanzschulden in Höhe von 205 Mio. € (Vorjahr:
63 Mio. €) sowie Zinszahlungen von 72 Mio. € (Vorjahr: 67 Mio. €) 
gegenüber. Eine Dividende wurde nicht ausgeschüttet.
Unter Berücksichtigung wechselkursbedingter Veränderungen 
stieg der Finanzmittelbestand des LEONI-Konzerns per Ende 2022 
auf 211 Mio. € (Vorjahr: 172 Mio. €).
Free Cashflow Mio. €
2022
2021
126
-12
Konzernkapitalflussrechnung (Kurzfassung) / Berechnung des Free Cashflow Mio. €
2022 2021
Cashflow aus der laufenden Geschäftstätigkeit 63 150
Cashflow aus der Investitionstätigkeit 63 -162
Free Cashflow 126 -12
Cashflow aus der Finanzierungstätigkeit -87 -16
Veränderung des Finanzmittelbestandes 1 39 -19
Finanzmittelbestand zum 31. Dezember 2 211 172
1 Inklusive wechselkursbedingter Veränderung
2 Inklusive in „Zur Veräußerung gehaltene Vermögenswerte“ enthaltener Finanzmittel
(Vorjahr: 172 Mio. €) und 157 Mio. € freie Kreditlinien (Vorjahr:
240 Mio. €). Zum Bilanzstichtag waren bereits Avale in Höhe von
48 Mio. € (Vorjahr: 54 Mio. €) abgezogen.
Die Nettofinanzverschuldung1 belief sich am 31. Dezember 2022 auf 
1.387 Mio. € gegenüber 1.540 Mio. € am Vorjahresstichtag.
Berechnung der Nettofinanzschulden Mio. €
2022 2021 Veränderung
Zahlungsmittel und -äquivalente 211 165 +46
Kurzfristige Finanzschulden -1.159 -580 -579
Langfristige Finanzschulden -436 -1.019 +583
Nettofinanzschulden -1.385 -1.434 +49
Zahlungsmittel und -äquivalente in „Zur Veräußerung gehaltene Vermögenswerte“ enthalten 0 7 -7
Finanzschulden in „Zur Veräußerung gehaltene
Verbindlichkeiten“ enthalten -3 -113 +110
Nettofinanzschulden inklusive in „Zur Veräußerung gehaltene Vermögenswerte / Verbindlichkeiten“ enthaltener Positionen
-1.387 -1.540 +153
Ende 2022 waren Forderungen aus Lieferungen und Leistungen in 
Höhe von 354 Mio. € (Vorjahr: 371 Mio. €) durch echtes Factoring 
gemindert. Von den kurzfristigen finanziellen Verbindlichkeiten 
entfielen 20 Mio. € (Vorjahr: 41 Mio. €) auf den Eingang von Forderungen, die im Rahmen von echtem Factoring verkauft waren. 
Der Rückgang des Factoringvolumens ist im Wesentlichen auf 
den Verkauf von Teilbereichen der WCS zurückzuführen. Bei den 
verbleibenden Einheiten hat sich das Factoring-Volumen erhöht. 
Zur Lieferantenfinanzierung im Zusammenhang mit der Kupferbeschaffung werden zudem Reverse-Factoring-Transaktionen
1 Inklusive in „Zur Veräußerung gehaltene Vermögenswerte/Verbindlichkeiten“ enthaltener Positionen



=== Seite 63 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Wirtschaftsbericht
LEONI AG – Nettoverschuldung (HGB) Mio. €
2022 2021
Finanzschulden 1.227 1.200
abzüglich liquider Mittel 24 31
Nettofinanzschulden 1.203 1.169
Die Verbindlichkeiten gegenüber verbundenen Unternehmen sind 
insgesamt um 493 Mio. € gestiegen. Dies lag an erhöhten Verbindlichkeiten gegenüber verbundenen Unternehmen aus der Ergebnisabführung in Höhe von 449 Mio. € und dem Kauf der Dachmarken 
in Höhe von 183 Mio.€.
In den sonstigen Verbindlichkeiten sind Steuerverbindlichkeiten 
in Höhe von 9 Mio. € (Vorjahr: 4 Mio. €) sowie Verbindlichkeiten 
gegenüber externen Factoring-Partnern in Höhe von 17 Mio. € 
(Vorjahr: 17 Mio. €) enthalten.
aufgrund Kursschwankungen des USD und CNY. Die Personalrückstellungen in Höhe von 6 Mio. € beinhalten im Wesentlichen 
Aufwendungen für variable Vergütungen für Führungskräfte, Tantieme Vorstand, rückständigen Urlaub, Jubiläums- und Altersteilzeitverpflichtungen. Der Rückgang der variablen Vergütung ist 
zum einen auf eine schwächere wirtschaftliche Entwicklung der 
LEONI-Gruppe und zum anderen auf die auslaufenden Aktivitäten 
im Rahmen des WCS Carve-out zurückzuführen. Die im Vorjahr 
ausgewiesene Rückstellung für eine drohende Inanspruchnahme 
aus der Bürgschaft beinhaltete Verpflichtungen der LEONI AG als 
Guarantor aus direkt an das verbundene Unternehmen gewährte 
Betriebsmittelkredite (RCF II) in Höhe von 14 Mio. € infolge eines 
Schließungsbeschlusses. Durch den Verkauf des verbundenen 
Unternehmens 2022 wurde die LEONI AG von der Verpflichtung 
entbunden, somit konnte die gebildete Rückstellung aufgelöst 
werden. Die Verbindlichkeiten gegenüber Kreditinstituten sind im 
Vergleich zum Vorjahr um 27 Mio. € gestiegen. Im Wesentlichen ist 
hier die Ziehung der im Jahr 2020 abgeschlossenen Betriebsmittelkredite in Höhe von 91 Mio. € (RCF III) und die Tilgung der Schuldscheindarlehen in Höhe von 54 Mio. € zu nennen.
Es ergeben sich Nettofinanzschulden in Höhe von 1.203 Mio. € 
(Vorjahr: 1.169 Mio. €). Der Anstieg ist im Wesentlichen auf die 
Erhöhung der Verbindlichkeiten gegenüber Kreditinstituten und 
den Rückgang der liquiden Mittel zurückzuführen. 



=== Seite 66 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
 Segmentbericht / Bericht aus den Unternehmensbereichen
der Prognose, in der ein deutlich niedrigerer Umsatz sowie ein 
deutlicher Rücklauf des EBIT vor Sondereffekten erwartet wurde. 
Umsatz aufgrund Verkauf BG IN deutlich reduziert
Der Außenumsatz des Unternehmensbereichs Wire & Cable Solutions verringerte sich 2022 gegenüber dem Vorjahr um 24 Prozent 
auf 1.464 Mio. €. Ursächlich dafür war im Wesentlichen der Verkauf 
des in der BG IN gebündelten Industriegeschäfts zu Beginn des 
Jahres. Dem standen positive Effekte aus der Kupferpreisentwicklung und Währungsumrechnung gegenüber.
Der anteilige Umsatzwegfall der BG IN machte sich in allen Regionen bemerkbar: Im volumenmäßig wichtigsten EMEA-Raum verringerte sich der Umsatz um 31 Prozent auf 731 Mio. €, in Amerika 
um 14 Prozent auf 387 Mio. € und in Asien um 19 Prozent auf
346 Mio. €. 
Umsatzentwicklung Wire & Cable Solutions
in Mio. € in %
Umsatz 2021 1.928
Organische Veränderung -5 -0,3
Effekte aus Konsolidierungskreisveränderungen -616 -31,9
Währungsumrechnungseffekt 63 3,3
Kupferpreiseffekt 93 4,8
Umsatz 2022 1.464 -24,1
Ergebnis vor Sondereffekten bei 36 Mio. €
Das EBIT vor Sondereffekten der WCS nahm 2022 um 74 Prozent 
auf 36 Mio. € ab. Der Rückgang ergab sich vor allem aus dem 
anteiligen Entfall des Ergebnisbeitrags der verkauften Einheiten 
(49 Mio. €). Hinzu kamen erheblich gestiegene Rohmaterial- und 
Logistikkosten sowie die Lohninflation, die nur zum Teil an die Kunden weitergegeben werden konnten.
Es waren negative Sondereffekte von insgesamt 19 Mio. € zu 
verzeichnen, darunter Effekte aus der Refinanzierung, die im 
Wesentlichen Wertminderungen auf Sachanlagevermögen und 
immaterielle Vermögenswerte in Höhe von 185 Mio. € betrafen. Für 
die Details zum wirtschaftlichen Hintergrund der Wertminderungen 
wird auf Kapitel Geschäftsverlauf im Überblick und Vergleich 
mit der Prognose verwiesen. Dem standen positive Sondereffekte 
aus Mergers & Acquisitions gegenüber. Sie resultierten im Wesentlichen aus der Veräußerung der BG IN (126 Mio. €) sowie aus dem 
internen Verkauf der Dachmarken an die Konzernmuttergesellschaft (53 Mio. €), der auf Konzernebene konsolidiert wird. Das 
berichtete EBIT reduzierte sich um 86 Prozent auf 17 Mio. €.
EBIT Wire & Cable Solutions vor Sondereffekten Mio. €
2022 2021
EBIT vor Sondereffekten 36 140
Mergers & Acquisitions 162 6
Restrukturierung 8 -17
Refinanzierung -190 -3
EBIT 17 125
Investitionen bei 73 Mio. €
Die Investitionen in Sachanlagen und immaterielle Vermögenswerte der Wire & Cable Solutions Division beliefen sich 2022 auf
73 Mio. € (Vorjahr: 80 Mio. €). Davon resultierten 11 Mio. € (Vorjahr: 
14 Mio. €) aus dem Zugang von Nutzungsrechten, im Wesentlichen 
im Zusammenhang mit dem Abschluss neuer Leasingverträge sowie 
der Neubewertung von bereits in Vorperioden abgeschlossenen 
einbarte Verkauf wesentlicher Bestandteile des in der BG IN 
gebündelten Industriegeschäfts an die BizLink Holding Inc. wurde 
am 20. Januar 2022 abgeschlossen. Zudem haben wir im April 
die im Dezember 2021 verabredete Veräußerung der LEONI Fiber 
Optics Gesellschaften und der j-plasma GmbH im Rahmen eines 
Management-Buy-outs an die Weinert Industries AG finalisiert.
Der geplante Verkauf der Business Group Automotive Cable Solutions konnte im Berichtsjahr wider Erwarten nicht abgeschlossen 
werden. Am 23. Mai 2022 hatte die LEONI AG eine entsprechende 
Vereinbarung mit der Stark Corporation Public Company Limited 
unterzeichnet. Sämtliche Bedingungen für den Vollzug des Kaufvertrags wurden nach Auffassung von LEONI fristgerecht erfüllt. 
Im Dezember 2022, kurz vor der geplanten Vertragsunterzeichnung, verlangte der Käufer unerwartet sehr weitreichende Vertragsänderungen, lehnte trotz Kompromissbereitschaft seitens 
LEONI eine Einigung ab und vollzog das Closing nicht. Damit ist die 
BG AM weiterhin Teil des LEONI-Konzerns. Ein erneuter Verkauf wird 
gegenwärtig nicht weiterverfolgt.
Geschäftsverlauf 2022
Kennzahlen Wire & Cable Solutions Mio. €
2022 2021  Veränderung 
Konzernaußenumsatz 1.464 1.928 -24 %
EBIT vor Sondereffekten 1 36 140 -74 %
1 Definition Steuerung des operativen Geschäfts
Umsatz und Ergebnis der Wire & Cable Solutions Division nahmen 
2022 im Vergleich zum Vorjahr durch den Verkauf wesentlicher 
Geschäftsbereiche deutlich ab. Damit entsprach die Entwicklung 



=== Seite 129 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Grundlagen
zugrunde liegenden Zinssatz. Da der dem Leasingverhältnis zugrunde liegende Zinssatz nicht bestimmt werden kann, verwendet 
LEONI den Grenzfremdkapitalzinssatz, entsprechend der Laufzeit 
des zugrunde liegenden Leasingverhältnisses, so wie im Standard 
vorgeschrieben. 
In die Bewertung der Leasingverbindlichkeit werden folgende Zahlungen einbezogen:
• feste Leasingzahlungen (inklusive faktisch feste Zahlungen), 
abzüglich zu erhaltende Anreizzahlungen
• variable Leasingzahlungen, die auf einem Index oder Zinssatz 
basieren, anfänglich mit dem Index oder Zinssatz zum Zeitpunkt 
des Beginns des Leasingverhältnisses bemessen
• erwartete Zahlungen durch den Leasingnehmer aufgrund von 
Restwertgarantien
• Ausübungspreise von Kaufoptionen, wenn der Leasingnehmer 
hinreichend sicher ist, diese auszuüben
• Strafzahlungen für die vorzeitige Beendigung von Leasingverhältnissen, sofern der Laufzeit des Leasingverhältnisses entsprechend die Ausübung des Kündigungsrechts zugrunde liegt.
Variable Leasingzahlungen, die nicht von einem Index oder Zinssatz 
abhängen, werden nicht in die Bewertung der Leasingverbindlichkeit und des Nutzungsrechts einbezogen. Diese Zahlungen werden 
in der Periode, in der das auslösende Ereignis oder die auslösende 
Bedin-gung eintritt, als Aufwand erfasst und unter den sonstigen 
betrieblichen Aufwendungen in der Gewinn- und Verlustrechnung 
erfasst.
Die Folgebewertung der Leasingverbindlichkeiten erfolgt durch 
eine Erhöhung des Buchwerts, um dem Zinsaufwand für die 
Leasingverbindlichkeit Rechnung zu tragen (unter Verwendung 
der Effektivzinsmethode), und durch eine Verringerung des Buchwerts, um den geleisteten Leasingzahlungen Rechnung zu tragen. 
Die Leasingverbindlichkeiten sind innerhalb der Finanzschulden 
erfasst.
Der Konzern nimmt für die folgenden Fälle eine Neubewertung der 
Leasingverbindlichkeiten und eine entsprechende Anpassung der 
korrespondierenden Nutzungsrechte vor:
• Die Laufzeit des Leasingverhältnisses hat sich geändert oder es 
gibt ein wesentliches Ereignis oder eine wesentliche Änderung 
der Umstände, die zu einer Änderung der Beurteilung hinsichtlich der Ausübung einer Kaufoption führt. In diesem Fall wird 
die Leasingverbindlichkeit durch Abzinsung der angepassten 
Leasingzahlungen mit einem aktualisierten Zinssatz neu 
bewertet. Das Nutzungsrecht wird dabei um den aus der Neubewertung der Leasingverbindlichkeit resultierenden Betrag 
berichtigt, maximal bis auf einen Buchwert von Null. Darüber 
hinausgehende Anpassungen sind erfolgswirksam zu erfassen.
• Die Leasingzahlungen ändern sich aufgrund von Index- oder 
Zinssatzänderungen oder durch eine Änderung der erwarteten 
zu leistenden Zahlung aufgrund einer Restwertgarantie. In diesen Fällen wird die Leasingverbindlichkeit durch Abzinsung der 
angepassten Leasingzahlungen mit einem unveränderten Diskontierungszins neu bewertet (es sei denn, die Änderung der 
Leasingzahlungen ist auf eine Änderung eines variablen ZinsNutzungsrechte beziehen sich hauptsächlich auf Grundstücke, 
grundstücksgleiche Rechte und Bauten, Maschinen, Betriebsund Geschäftsausstattung und werden planmäßig linear über 
den kürzeren der beiden Zeiträume aus Laufzeit und erwarteter 
Nutzungsdauer der Leasingverhältnisse wie folgt abgeschrieben:
Grundstücke, grundstücksgleiche Rechte und Bauten 1 – 50 Jahre
Maschinen, Betriebs- und Geschäftsausstattung 1 – 15 Jahre
Dies gilt auch für die Fälle, bei denen ein Leasingverhältnis das 
Eigentum an dem Leasingobjekt überträgt oder der Konzern die 
Ausübung einer im Rahmen des Leasingverhältnisses vereinbarten 
Kaufoption als hinreichend sicher einstuft und der Ausübungspreis damit entsprechend bereits in den Kosten des Nutzungsrechts berücksichtigt ist. Geht das Eigentum an dem zugrunde 
liegenden Vermögenswert über oder ist es hinreichend sicher, 
dass eine Kaufoption ausgeübt wird, so ist das entsprechende 
Nutzungsrecht über die Nutzungsdauer des zugrunde liegenden 
Vermögenswerts abzuschreiben. 
LEONI wendet IAS 36 an, um zu bestimmen, ob ein Nutzungsrecht
wertgemindert ist, und erfasst den festgestellten Wertminderungsaufwand entsprechend.
Die Nutzungsrechte sind in der Konzernbilanz unter dem Sachanlagevermögen und dort in den betreffenden Positionen ausgewiesen.
Die Leasingverbindlichkeit wird erstmalig zum Barwert der Leasingzahlungen bewertet, diskontiert mit dem dem Leasingverhältnis



=== Seite 131 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Grundlagen
Synergieeffekten aus dem Unternehmenszusammenschluss profitieren sollen. Dies gilt unabhängig davon, ob andere Vermögenswerte oder Schulden des erworbenen Unternehmens diesen 
zahlungsmittelgenerierenden Einheiten zugeordnet werden. Die 
Geschäfts- oder Firmenwerte werden auf Ebene der zahlungsmittelgenerierenden Einheiten, denen sie zugeordnet wurden, 
getestet, indem der Buchwert der zahlungsmittelgenerierenden 
Einheit bzw. Einheiten mit ihrem erzielbaren Betrag („recoverable 
amount“) verglichen wird. Übersteigt der Buchwert den erzielbaren 
Betrag, liegt eine Wertminderung vor und es ist auf den erzielbaren Betrag abzuschreiben. Der erzielbare Betrag entspricht 
dem höheren der beiden Beträge aus beizulegendem Zeitwert 
abzüglich Veräußerungskosten („fair value less cost to sell“) und 
Nutzungswert („value in use“). Der Nutzungswert einer zahlungsmittelgenerierenden Einheit ist definiert als der Barwert der 
erwarteten Cashflows, die dem Unternehmen aus der zahlungsmittelgenerierenden Einheit zufließen werden. Zur Ermittlung des 
Nutzungswerts werden die erwarteten zukünftigen Cashflows 
unter Zugrundelegung eines Abzinsungssatzes vor Steuern, der 
die aktuellen Markterwartungen hinsichtlich des Zinseffekts und 
der spezifischen Risiken der zahlungsmittelgenerierenden Einheit widerspiegelt, auf ihren Barwert abgezinst. Zur Ermittlung 
des beizulegenden Zeitwerts abzüglich der Veräußerungskosten 
wird ein angemessenes Bewertungsmodell angewandt. Dieses 
stützt sich auf Bewertungsmultiplikatoren, Discounted-Cashflow-Bewertungsmodelle, Börsenkurse oder andere zur Verfügung 
stehende Indikatoren für den beizulegenden Zeitwert. Dabei 
beinhalten die wichtigsten Annahmen, auf denen die Ermittlung 
des beizulegenden Zeitwerts abzüglich Veräußerungskosten und 
des Nutzungswerts basiert, die langfristige Wachstumsrate, das 
durchschnittliche Umsatzwachstum und die durchschnittliche 
Marge im Detailplanungszeitraum, sowie die gewichteten durchschnittliche Kapitalkosten („Weighted Average Cost of Capital“, 
WACC). Die Abzinsungssätze werden auf Basis eines risikofreien 
Zinssatzes und einer Marktrisikoprämie ermittelt. Sie spiegeln die 
gegenwärtige Marktbeurteilung der spezifischen Risiken jeder 
einzelnen zahlungsmittelgenerierenden Einheit wider. Die zugrunde 
liegenden Schätzungen sowie die zugehörige Methodik können 
einen erheblichen Einfluss auf die jeweiligen Werte und letztlich 
auf die Höhe einer möglichen Wertminderung der Geschäfts- oder 
Firmenwerte haben.
Eine spätere Zuschreibung für einen in vergangenen Geschäftsjahren oder Zwischenberichtsperioden erfassten Wertminderungsaufwand des Geschäfts- oder Firmenwerts ist nicht zulässig.
Detaillierte Erläuterungen zu den Wertminderungsüberprüfungen 
des Geschäftsjahres sind in der Textziffer 18 enthalten. 
Wertminderungen von immateriellen Vermögenswerten und
Sachanlagen
An jedem Bilanzstichtag wird eine Einschätzung vorgenommen,
ob Anhaltspunkte dafür vorliegen, dass langfristige Vermögenswerte wertgemindert sein könnten. Liegen entsprechende 
Anhaltspunkte vor, wird der erzielbare Betrag („recoverable 
amount“) des Vermögenswerts bestimmt und seinem Buchwert 
gegenübergestellt. Die Systematik und die Auswirkungen dieser 
Überprüfung sind analog zum Test des Geschäfts- oder Firmenwerts (siehe vorstehende Ausführungen zum Geschäfts- oder 
Firmenwert).
dauer weiterhin gerechtfertigt ist. Ist dies nicht der Fall, wird die 
Änderung der Einschätzung von einer unbegrenzten zur begrenzten 
Nutzungsdauer prospektiv vorgenommen.
Immaterielle Vermögenswerte werden ausgebucht, wenn sie 
abgehen oder wenn kein weiterer wirtschaftlicher Nutzen von ihrer 
Nutzung oder ihrem Abgang zu erwarten ist.
Geschäfts- oder Firmenwerte
Geschäfts- oder Firmenwerte („Goodwill“) aus einem Unternehmenszusammenschluss werden bei erstmaligem Ansatz zu 
Anschaffungskosten bewertet, die sich als Überschuss der übertragenen Gegenleistung über die identifizierbaren Vermögenswerte und übernommenen Schulden bemessen. Nach dem 
erstmaligen Ansatz werden Geschäfts- oder Firmenwerte zu 
Anschaffungskosten abzüglich kumulierter Wertminderungsaufwendungen bewertet.
Geschäfts- oder Firmenwerte werden nicht planmäßig abgeschrieben, sondern mindestens einmal jährlich entsprechend den 
Regelungen des IAS 36 auf ihre Werthaltigkeit überprüft. Der Konzern nimmt die jährliche Überprüfung der Geschäfts- oder Firmenwerte auf Werthaltigkeit zum 31. Dezember vor. Eine Überprüfung 
findet auch dann statt, wenn Ereignisse oder Umstände darauf 
hindeuten, dass der Wert gemindert sein könnte. Für Zwecke des 
Werthaltigkeitstests wird ein im Rahmen eines Unternehmenszusammenschlusses erworbener Geschäfts- oder Firmenwert 
ab dem Erwerbszeitpunkt den zahlungsmittelgenerierenden Einheiten oder Gruppen von zahlungsmittelgenerierenden Einheiten 
(„cash-generating units“) des Konzerns zugeordnet, die von den 



=== Seite 134 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Grundlagen
ausgehen, wenn interne oder externe Informationen darauf hindeuten, dass es unwahrscheinlich ist, dass der Konzern die ausstehenden vertraglichen Beträge vollständig erhält, bevor alle 
von ihm gehaltenen Kreditbesicherungen berücksichtigt werden. Ein finanzieller Vermögenswert wird ausgebucht, wenn keine 
begründete Erwartung besteht, dass die vertraglichen Cashflows 
realisiert werden.
Für Bankguthaben sowie für sonstige den Wertminderungsvorschriften unterliegende finanzielle Vermögenswerte ist das allgemeine Wertminderungsmodell des IFRS 9 anzuwenden. Der Konzern verfolgt daher die Kreditwürdigkeit der Geschäftspartner, 
um eine signifikante Erhöhung des Ausfallrisikos zu erkennen. 
Bei Ersterfassung werden diese Finanzinstrumente der Stufe 1 
zugeordnet. Der erwartete Verlust entspricht dem Wert, der aus 
möglichen Ausfallereignissen innerhalb der nächsten zwölf Monate 
nach dem Bilanzstichtag entstehen kann. Der identifizierte mögliche Wertminderungsaufwand war jedoch unwesentlich.
Finanzielle Verbindlichkeiten
Finanzielle Verbindlichkeiten werden nach IFRS 9 in die folgenden 
Kategorien eingeteilt:
• Finanzielle Verbindlichkeiten erfolgswirksam zum beizulegenden 
Zeitwert (FVTPL)
Finanzielle Verbindlichkeiten, die unter diese Kategorie fallen, 
werden auch in den Folgeperioden zum beizulegenden Zeitwert 
angesetzt und die daraus resultierenden Gewinne und Verluste 
ergebniswirksam erfasst.
Diese Kategorie umfasst zu Handelszwecken gehaltene finanzielle Verbindlichkeiten sowie Verbindlichkeiten, die beim erstmaligen Ansatz als erfolgswirksam zum beizulegenden Zeitwert 
zu bewertende Verbindlichkeiten designiert wurden. Finanzielle 
Verbindlichkeiten werden als zu Handelszwecken gehalten 
klassifiziert, wenn sie für Zwecke der Veräußerung in der nahen 
Zukunft erworben werden. Derivate, einschließlich getrennt 
erfasster eingebetteter Derivate, werden ebenfalls als zu 
Handelszwecken gehalten eingestuft, mit Ausnahme solcher 
Derivate, die als Sicherungsinstrument designiert wurden und 
als solche effektiv sind.
Im Geschäftsjahr 2022 waren wie im Vorjahr keine originären 
finanziellen Verbindlichkeiten als zu Handelszwecken gehalten 
klassifiziert und es wurde nicht von der Möglichkeit Gebrauch 
gemacht, finanzielle Verbindlichkeiten bei ihrem erstmaligen 
Ansatz als erfolgswirksam zum beizulegenden Zeitwert zu 
bewertende Verbindlichkeiten zu designieren.
• Finanzielle Verbindlichkeiten zu fortgeführten Anschaffungskosten (AC)
Alle finanziellen Verbindlichkeiten, die nicht in die oben genannte 
Kategorie fallen und keine derivativen Finanzinstrumente sind, 
werden zu fortgeführten Anschaffungskosten unter Anwendung 
der Effektivzinsmethode bewertet. Bei kurzfristigen Verbindlichkeiten entspricht den fortgeführten Anschaffungskosten 
der Rückzahlungs- oder Erfüllungsbetrag. Gewinne und Verluste 
werden erfolgswirksam erfasst, wenn die Schulden ausgebucht 
werden sowie im Rahmen von Amortisationen.
Risikovorsorge auf der Basis der Gesamtlaufzeit („Expected
Credit Loss“). Die erwarteten Verluste werden anhand einer Wertminderungsmatrix ermittelt, indem die wesentlichen Forderungsarten nach deren Risikoeinstufungen gruppiert werden. Die 
Risikoeinstufungen stehen für die Fähigkeit der Kunden, die fälligen Beträge vertragsmäßig zu begleichen. Die Zuordnungen zu 
den Ausfallrisikoklassen erfolgen im Wesentlichen auf Basis von 
externen Ratings der wesentlichen Kunden unter Berücksichtigung 
von zukunftsbezogenen Schätzungen. Die Aktualisierung der 
Daten zum externen Rating bzw. der Ausfallwahrscheinlichkeiten 
erfolgt vierteljährlich bzw. jährlich zum Stichtag. Zudem fließt in 
die Berechnung der Wertminderung eine pauschale RecoveryRate, also eine Rate, zu der bereits abgeschriebene Forderungen 
doch noch einzutreiben sind, in Höhe von 20 Prozent ein. Basierend 
auf dieser Vorgehensweise erfolgt für diese Finanzinstrumente 
keine Unterscheidung zwischen der Zuordnung in Stufe 1 und 
Stufe 2 des Wertminderungsmodells nach IFRS 9. Die Risiken der 
restlichen Kunden wurden anhand eines pauschalen Ansatzes 
zur Ermittlung der Risikoeinstufung einbezogen. Zur Berechnung 
der erwarteten Verluste wird die Ausfallwahrscheinlichkeit entsprechend der Ausfallrisikoklassen zugrunde gelegt, die in einer 
Bandbreite von „geringes Risiko“ bis „ausgefallene Forderungen“ 
kategorisiert sind.
Liegen objektive Hinweise auf eine Wertminderung vor, werden 
Finanzinstrumente in die Stufe 3 des Wertminderungsmodells nach 
IFRS 9 transferiert. Dabei geht der Konzern bei einem finanziellen 
Vermögenswert von einem Ausfall aus, wenn vertragliche Zahlungen erheblich überfällig sind. Außerdem kann er in bestimmten 
Fällen bei einem finanziellen Vermögenswert von einem Ausfall 



=== Seite 135 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Grundlagen
gesicherten Risiko resultieren, in der Gewinn- und Verlustrechnung 
unter den Finanzaufwendungen bzw. Finanzerträgen erfasst.
Warentermingeschäfte, die durch einen Ausgleich in bar erfüllt 
werden, sind als Derivat bilanziert. Die Marktwertänderung des 
Derivats wird erfolgswirksam in den Umsatzkosten erfasst.
Verträge, die für Zwecke des Empfangs oder der Lieferung nicht 
finanzieller Posten gemäß dem erwarteten Einkaufs-, Verkaufsoder Nutzungsbedarf des Konzerns abgeschlossen und in diesem 
Sinne gehalten werden (Eigenverbrauchverträge), werden nicht als 
derivatives Finanzinstrument, sondern als schwebende Geschäfte 
bilanziert.
Enthalten hybride Verträge eingebettete Derivate mit einer finanziellen oder nichtfinanziellen Verbindlichkeit als Basisvertrag, werden die Derivate getrennt vom Basisvertrag bilanziert, wenn die 
wirtschaftlichen Merkmale und Risiken des eingebetteten Derivats 
nicht eng mit den wirtschaftlichen Merkmalen und Risiken des 
Basisvertrags verbunden sind, ein eigenständiges Instrument mit 
den gleichen Bedingungen wie das eingebettete Derivat die Definition eines Derivats erfüllen würde und der hybride Vertrag nicht 
erfolgswirksam zum beizulegenden Zeitwert bewertet wird. Die 
Überprüfung, ob ein Vertrag ein eingebettetes Derivat enthält, das 
getrennt vom Basisvertrag zu bilanzieren ist, wird zu dem Zeitpunkt 
vorgenommen, zu dem das Unternehmen Vertragspartei geworden 
ist. Eine Neubeurteilung wird nur dann vorgenommen, wenn es zu 
erheblichen Änderungen der Vertragsbedingungen kommt, aus 
denen eine signifikante Änderung der Zahlungsströme resultiert.
Rückstellungen für Pensionen und ähnliche Verpflichtungen
Pensionsrückstellungen für leistungsorientierte Pensionspläne 
werden aufgrund versicherungsmathematischer Gutachten 
nach dem Anwartschaftsbarwertverfahren („Projected-UnitCredit-Method“) gemäß IAS 19 ermittelt. Änderungen aus den 
versicherungsmathematischen Annahmen oder Unterschiede 
zwischen der tatsächlichen Entwicklung und den ursprünglichen 
Annahmen sowie Vermögensgewinne oder -verluste, die sich als 
Differenz zwischen dem im Nettozinsaufwand berücksichtigten 
und tatsächlichen Ertrag aus dem Vermögen des Pensionsfonds 
bzw. dem Planvermögen („plan assets“) ergeben (versicherungsmathematische Gewinne oder Verluste), werden im sonstigen 
Ergebnis erfasst. Nachzuverrechnender Dienstzeitaufwand wird 
zum Zeitpunkt der Planänderung ergebniswirksam erfasst.
Die als Vermögenswert oder Schuld aus einem leistungsorientieten Plan zu erfassende Nettoverpflichtung umfasst den Barwert 
der leistungsorientierten Zusagen abzüglich des beizulegenden 
Zeitwerts des zur unmittelbaren Erfüllung von Verpflichtungen 
vorhandenen Planvermögens. Der Wert eines Vermögenswerts 
beschränkt sich auf den Barwert eines etwaigen wirtschaftlichen 
Nutzens in Form von Rückerstattungen aus dem Plan oder in Form 
der Minderung künftiger Beitragszahlungen an den Plan.
Die Aufwendungen aus der Aufzinsung der Nettoverpflichtung 
werden unter den Finanzaufwendungen ausgewiesen.
Derivative Finanzinstrumente und Sicherungsgeschäfte
Im LEONI-Konzern abgeschlossene derivative Finanzinstrumente 
werden zu ihrem Marktwert am Abschlussstichtag bilanziert. 
Abhängig von der Fälligkeit werden Derivate mit positivem Marktwert als kurz- oder langfristige sonstige finanzielle Vermögenswerte und Derivate mit negativem Marktwert als kurz- oder langfristige sonstige finanzielle Verbindlichkeiten ausgewiesen. Aus 
der Marktwertänderung resultierende Gewinne oder Verluste werden grundsätzlich ergebniswirksam behandelt. Soweit Derivate, 
die zur Sicherung zukünftiger Zahlungsströme aus schwebenden 
Geschäften oder geplanten Transaktionen abgeschlossen werden 
(„Cashflow Hedges“), den Anforderungen des Rechnungslegungsstandards hinsichtlich des Hedge-Accountings genügen, werden
die Wertänderungen dieser Derivate bis zur Realisierung des 
Ergebnisses aus den abgesicherten Grundgeschäften im sonstigen Ergebnis bzw. direkt im Eigenkapital gesondert verbucht. Diejenigen Teile der Marktwertänderungen der Derivate, die hinsichtlich des abgesicherten Risikos als ineffektiv angesehen werden, 
werden unmittelbar in der Gewinn- und Verlustrechnung ergebniswirksam verbucht. In der Folgezeit werden die im sonstigen 
Ergebnis erfassten Beträge zeitgleich mit der Ergebnisauswirkung 
der gesicherten Transaktion in der Gewinn- und Verlustrechnung 
erfasst. 
Werden Zinsderivate („Fair Value Hedges“) zur Absicherung des 
beizulegenden Zeitwerts eines zu fortgeführten Anschaffungskosten bewerteten Grundgeschäfts abgeschlossen, wird auch das 
Sicherungsinstrument mit dem beizulegenden Zeitwert bewertet 
und sowohl die Marktwertänderungen des Sicherungsderivats als 
auch des abgesicherten Grundgeschäfts, soweit sie aus dem 



=== Seite 146 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
5 | Segmentberichterstattung
Zum Zwecke der Unternehmenssteuerung ist der Konzern nach 
Produkten und Dienstleistungen in Geschäftseinheiten organisiert. 
Die Abgrenzung der Segmente wurde entsprechend der internen 
Organisations- und Berichtsstruktur vorgenommen. Der Konzern 
verfügt über zwei berichtspflichtige Segmente:
Wire & Cable Solutions
Die Wire & Cable Solutions ist ein europaweit führender Hersteller von Fahrzeugleitungen. Das Produktspektrum beinhaltet im 
Wesentlichen Standard-, Spezial- und Ladekabel für die Automobilindustrie sowie Drähte und Litzen. 
Wiring Systems
Die Entwicklung, Fertigung und der Vertrieb von Kabelsätzen, kompletten Bordnetz-Systemen sowie dazugehörigen Komponenten 
und Steckverbindungen für die internationale Automobil- und 
Zulieferindustrie bilden das Hauptgeschäft des Unternehmensbereichs Wiring Systems.
Das EBIT vor Sondereffekten1
 wird vom Management überwacht, 
um Entscheidungen über die Verteilung der Ressourcen zu fällen 
und um die Ertragskraft der Einheiten zu bestimmen. Es stellt eine 
Bereinigung des EBIT um außergewöhnliche Einmaleffekte dar. Für 
eine genaue Definition der Sondereffekte verweisen wir auf den 
Lagebericht ( 1.8. Steuerung des operativen Geschäfts). Das 
EBIT vor Sondereffekten wird in Übereinstimmung mit den Bilanzierungs- und Bewertungsgrundsätzen des Konzernabschlusses 
ermittelt. Es enthält auch das Ergebnis aus der Equity-Bewertung 
von Gemeinschaftsunternehmen und assoziierten Unternehmen.
Verkäufe und Erlöse zwischen den Segmenten werden weitgehend 
zu Preisen berechnet, wie sie auch mit Konzernfremden vereinbart 
würden.
Konzernanhang
Erläuterungen
1 Die Kennzahl stellt die Bereinigung des EBIT um außergewöhnliche Einmaleffekte dar, um eine bessere Vergleichbarkeit zwischen den Perioden und Interpretation der operativen Ertragskraft zu ermöglichen. Als Sondereffekte werden ab dem Geschäftsjahr 2022 Effekte aus der 
Refinanzierung des Konzerns (inkl. Wertminderungen), aus Restrukturierungsmaßnahmen, aus M&A-Transaktionen sowie Sonderkosten im
Zusammenhang mit dem Ukraine-Krieg klassifiziert. Für 2021 wurde das EBIT vor Sondereffekten gemäß der ab 2022 gültigen Definition berechnet.



=== Seite 147 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Die Segmentinformationen stellen sich für die Geschäftsjahre 2022 und 2021 wie folgt dar:
Wire & Cable Solutions Wiring Systems Division Überleitung LEONI-Konzern
T€ 2022 2021 2022 2021 2022 2021 2022 2021
Umsatzerlöse, brutto 1.726.331 2.177.948 3.629.506 3.191.235 -262.475 -250.259 5.093.363 5.118.923
./. Konzerninnenumsätze 262.024 249.704 451 555 -262.475 -250.259
Konzernaußenumsatz 1.464.307 1.928.244 3.629.056 3.190.680 5.093.363 5.118.923
davon Inland 260.700 465.541 1.217.200 921.071 – – 1.477.900 1.386.612
davon Ausland 1.203.607 1.462.703 2.411.856 2.269.609 – – 3.615.463 3.732.312
Auslandsanteil in % 82,2 75,9 66,5 71,1 71,0 72,9
EBIT 16.898 124.943 -428.440 -33.289 -127.904 -511 -539.446 91.143
in % vom Konzernaußenumsatz 1,2 6,5 -11,8 -1,0 -10,6 1,8
EBIT vor Sondereffekten 36.227 139.633 -21.824 -9.528 3.811 -511 18.214 129.594
in % vom Konzernaußenumsatz 2,5 7,2 -0,6 -0,3 0,4 2,5
Finanzergebnis und sonstiges Beteiligungsergebnis -71.352 -70.502
Ergebnis vor Steuern -610.798 20.641
Steuern vom Einkommen und Ertrag -6.115 -68.500
Konzernjahresfehlbetrag -604.683 -47.859
Ergebnis aus der Equity-Bewertung 113 -408 31.593 39.630 – – 31.705 39.223
Abschreibungen 38.041 46.775 150.750 148.109 6.473 9.384 195.264 204.268
EBITDA 54.939 171.718 -277.690 114.820 -121.431 8.873 -344.182 295.411
Bilanzsumme 2.323.398 2.381.568 2.079.159 2.384.414 -1.740.922 -1.316.872 2.661.635 3.449.110
Investitionen in Sachanlagevermögen und immaterielle Vermögenswerte 73.179 79.822 190.482 149.069 2.162 2.272 265.822 231.163
Akquisitionen / Investitionen in Finanzanlagen – 1.566 1.354 38 – – 1.354 1.603
Mitarbeiter*innen im Durchschnitt 4.075 7.684 92.077 93.574 214 213 96.365 101.471
In der Überleitung werden konzerninterne Geschäftsvorfälle zwischen den Segmenten sowie die Werte der LEONI AG ausgewiesen. 
Im Geschäftsjahr sind in den konzerninternen Geschäftsvorfällen 
die Erlöse von insgesamt 130 Mio. € im Zusammenhang mit dem 
Transfer der Dachmarke an die Konzernmutter beinhaltet. Hiervon 
entfallen 89 Mio. € auf die Wiring Systems Division und 41 Mio. € 
auf die Wire & Cable Solutions Division. 



=== Seite 151 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
in Höhe von 139.390 T€ (Vorjahr: 67.889 T€) handelte es sich im
Einzelnen in Höhe von 132.325 T€ (Vorjahr: 65.062 T€) um im Geschäftsjahr nicht aktivierte latente Steuern. Diese Wertberichtigungen betrafen aktive latente Steuern auf temporäre Differenzen sowie latente Steueransprüche aus Verlustvorträgen, soweit 
hinsichtlich der Nutzbarkeit dieser aktiven latenten Steuern aufgrund der Sach- und Rechtslage sowie der verfügbaren Informationen Unsicherheiten bestanden. In Höhe von 13.514 T€ (Vorjahr: 
6.801 T€) wurden aktive latente Steuern abgeschrieben, die in 
Vorperioden angesetzt worden waren. In Höhe von -4.646 T€ (Vorjahr: 3.722 T€) waren in der Veränderung der Wertberichtigungen 
ertragswirksame Auflösungen von Wertberichtigungen auf aktive 
latente Steuern enthalten. Für die Nutzung von Verlustvorträgen,
für die in Vorjahren keine Steueransprüche bilanziert waren, enthielt die Position -1.803 T€ (Vorjahr: -252 T€). 
Latente Steueransprüche sind nur in dem Maße zu bilanzieren, als 
das Unternehmen über ausreichende zu versteuernde temporäre 
Differenzen verfügt oder soweit überzeugende substanzielle Hinweise dafür vorliegen, dass ein ausreichendes zu versteuerndes 
Ergebnis zur Verfügung stehen wird, gegen das die ungenutzten 
steuerlichen Verluste vom Unternehmen verwendet werden können. Auf Basis von Annahmen und Einschätzungen des Managements über die zukünftige Geschäftsentwicklung liegen für die 
Realisierung dieser Steueransprüche überzeugende substanzielle 
Hinweise vor. Diese Einschätzung basiert auf den Erfahrungen der 
Vergangenheit und den aktuell vorliegenden Informationen und 
Prognosen. Dementsprechend wurden bei Gesellschaften, die im 
laufenden Jahr oder im Vorjahr ein negatives steuerliches Ergebnis 
erwirtschafteten und bei denen die aktiven latenten Steuern auf 
Verlustvorträge nicht durch einen Passivüberhang der latenten
Steuern gedeckt sind, aktive latente Steuern auf Verlustvorträge
in Höhe von 7.551 T€ (Vorjahr: 17.818 T€) angesetzt. In die Position
Permanente Differenzen in Höhe von -9.946 T€ (Vorjahr: -3.406 T€)
sind sowohl Effekte aus konzerninternen Beteiligungsveräußerungen zur Vorbereitung des ursprünglich geplanten Verkaufs der
BG AM als auch aus Beteiligungsveräußerungen an Dritte eingegangen. In der Position Sonstiges in Höhe von -1.034 T€ sind mit 
einem Teilbetrag von 295 T€ aufwandswirksame Änderungen ausländischer Steuersätze (Vorjahr: ertragswirksam -65 T€) erfasst. 
Die aktiven und passiven latenten Steuern ergaben sich aus 
Buchungsunterschieden (temporären Differenzen) in den folgenden Bilanzposten sowie aus steuerlichen Verlustvorträgen, exklusive der in die Bilanzposition „Zur Veräußerung gehaltene Vermögenswerte/Verbindlichkeiten“ umgegliederten Werte:
Konzern-Bilanz
Konzern-Gewinn- und
Verlustrechnung
 T€ 2022 2021 2022 2021
Vorräte 13.541 19.903 -9.915 6.680
Forderungen und sonstige Vermögenswerte 33.310 25.607 12.779 5.671
Sachanlagen 127.643 8.646 117.778 2.604
Immaterielle Vermögenswerte 54.577 148 54.429 -708
Langfristige finanzielle Vermögenswerte 4.837 4.009 827 -2.285
Steuerliche Verlustvorträge 336.574 322.609 15.618 71.579
Verbindlichkeiten und Rückstellungen 28.026 29.930 -3.183 -15.297
Pensionsrückstellungen 16.905 22.411 -2.663 -4.168
Summe 615.411 433.264
Wertberichtigung -452.383 -325.479 -128.006 -72.615
Aktive latente Steuern (vor Saldierung) 163.028 107.785
Vorräte 6.504 7.046 1.646 -472
Forderungen und sonstige Vermögenswerte 9.930 6.736 -8.828 -1.839
Sachanlagen 24.487 20.427 790 2.454
Immaterielle Vermögenswerte 6.460 10.261 4.845 -1.887
Langfristige finanzielle Vermögenswerte 15.963 24.876 8.938 -7.663
Verbindlichkeiten und Rückstellungen 18.667 12.275 -6.138 8.210
Pensionsrückstellungen 29 4 -1.815 54
Others (outside basis difference) 2.000 0 0 3.381
Passive latente Steuern (vor Saldierung) 84.040 81.624
Latenter Steuerertrag / -aufwand 57.101 -6.300
Nettobetrag der aktiven / passiven latenten 
Steuern 78.988 26.160
In Höhe von 452.383 T€ (Vorjahr: 325.479 T€) wurden keine aktiven 
latenten Steuern auf temporäre Differenzen und steuerliche Verlustvorträge angesetzt, da eine Realisierung der Steueransprüche 
in absehbarer Zeit nicht ausreichend sicher erscheint. 



=== Seite 157 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
lich der Veräußerungskosten, da Zahlungsströme aus künftigen 
Restrukturierungen, zu denen das Unternehmen nicht verpflichtet 
ist, unberücksichtigt bleiben. Vor diesem Hintergrund entsprechen 
die beizulegenden Zeitwerte abzüglich der Veräußerungskosten 
den erzielbaren Beträgen der zahlungsmittelgenerierenden Einheiten. Im abgelaufenen Geschäftsjahr wurde die Werthaltigkeit 
der zahlungsmittelgenerierenden Einheiten aus den Segmenten 
Wire & Cable Solutions und Wiring Systems auf Basis des erzielbaren Betrags überprüft.
Zahlungsmittelgenerierende Einheit (CGU)
Segment/CGU
Wertminderung
Mio. €
Erzielbarer
Betrag 
Mio. €
Ø Umsatzwachstum
%
Ø EBIT 
Marge
%
WACC
%
Wire & Cable Solution
CGU 1 172,3 261,8 4,0 2,7 11,7
CGU 2 1,1 –* –* –* –*
Wiring System
CGU 3 362,0 628,2 4,8 1,5 12,0
* Keine Angaben, da zum Jahresende Anwendungsfall des IFRS 5
Die Werthaltigkeitsprüfung auf Basis der Wertverhältnisse vor 
Refinanzierung, das heißt unter Berücksichtigung der Risiken 
einer eingeschränkten Vergabefähigkeit für neue Kundenaufträge sowie weiterer operativer Risiken auf Grund der unsicheren 
Finanzierungssituation, erforderte zum 31.12.2022 neben Wertminderungen für den Geschäfts- oder Firmenwert (siehe   Textziffer 18) weitere Wertminderungen in Höhe von 534,3 Mio. €, 
welche sich auf die CGU 1 innerhalb des Segments Wire & Cable 
Solution in Höhe von 172,3 Mio. € und auf die CGU 3 als Segment 
Wiring Systems in Höhe von 362,0 Mio. € niederschlugen. Der 
gesamte Wertminderungsbedarf betrifft immaterielle Vermögenswerte in Höhe von 22,5 Mio. € (siehe   Textziffer 16) und Sachanlagevermögen in Höhe 511,8 Mio. € (siehe   Textziffer 15). Die 
Wertminderungen für Sachanlagevermögen umfassen mit 93,5 Mio. 
€ aktivierte Nutzungsrechte aus Leasing (siehe   Textziffer 20).
Der Wertminderungsbedarf wurde, nach Abwertung der 
Geschäfts- oder Firmenwerte, grundsätzlich anteilig auf die verbleibenden langfristigen Vermögenswerte verteilt, wobei die 
einzelnen Vermögenswerte dabei nicht unter ihren erzielbaren 
Betrag abgeschrieben wurden. Im Rahmen der Umklassifizierung in 
zur Veräußerung gehaltene Vermögenswerte und Verbindlichkeiten 
in der CGU 2 innerhalb des Segments Wire & Cable Solution entstand ein Wertminderungsaufwand von 1,1 Mio. €. Für die weiteren 
Wertminderungen im Zusammenhang mit der Umklassifizierung 
zur Veräußerung gehaltener Vermögenswerte und Verbindlichkeiten verweisen wir auf Kapitel 4. Im Zusammenhang mit dem 
Krieg in der Ukraine fielen im Geschäftsjahr 2022 Wertminderungsbedarfe auf das Sachanlagevermögen in Höhe von 7,9 Mio. € und 
auf aktivierte Nutzungsrechte aus Leasing in Höhe von 0,2 Mio. € 
an. Aus den betroffenen Vermögenswerten werden keine weiteren 
Zahlungsmittelzuflüsse mehr erwartet. Im Rahmen der Schließung 
des Standorts Brake wurden zusätzlich noch weitere einzelne Vermögenswerte in Höhe von 0,5 Mio. € wertberichtigt. Insgesamt 
beliefen sich die Abwertungen von langfristigen Vermögenswerten 
auf 544,1 Mio. €, die sich in der Gewinn- und Verlustrechnung mit 
536,6 Mio. € in den Umsatzkosten und mit 7,5 Mio. € in den allgemeinen Verwaltungskosten niederschlugen. 
18 | Geschäfts- oder Firmenwerte
Die Geschäfts- oder Firmenwerte haben sich im Geschäftsjahr wie 
folgt entwickelt: 
 T€ 2022 2021
Anschaffungskosten 1. Januar 88.567 144.631
Kumulierte Wertberichtigungen 19.845 15.251
Buchwert 1. Januar 68.722 129.380
Wertberichtigung 68.722 4.330
Abgang 0 56.129
Währungsdifferenzen 0 200
Buchwert 31. Dezember 0 68.722
Anschaffungskosten 31. Dezember 83.835 88.567
Kumulierte Wertberichtigungen 31. Dezember 83.835 19.845
Buchwert 31. Dezember 0 68.722
Neben den mindestens einmal jährlich obligatorisch durchzuführenden Werthaltigkeitstests für alle Geschäfts- oder Firmenwerte werden während des Geschäftsjahres bei Vorliegen von 
Indikatoren, die auf eine Wertminderung hinweisen, zusätzliche 
Werthaltigkeitstests durchgeführt. Der mindestens einmal jährlich verpflichtend vorzunehmende Werthaltigkeitstest wurde für 
alle Geschäfts- oder Firmenwerte zum 31. Dezember 2022 durchgeführt.
Für Zwecke der Werthaltigkeitsprüfung wurden alle Geschäftsoder Firmenwerte denjenigen zahlungsmittelgenerierenden Einheiten oder Gruppen von zahlungsmittelgenerierenden Einheiten 
zugeordnet, die aus den Synergien der Unternehmenszusammenschlüsse Nutzen ziehen. 



=== Seite 160 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Die künftigen (nicht abgezinsten) Mindestmietzahlungen aus 
während der Grundmietzeit unkündbaren Verträgen sind nach 
ihrer Fälligkeit in Textziffer 29 („Risikomanagement und Finanzderivate“; Abschnitt „Liquiditätsrisiko“) dargestellt.
Die Gesellschaft hat Leasingverträge für die Anmietung von 
Grundstücken und Gebäuden mit variablen Leasingzahlungen 
abgeschlossen, die vom Volumen der Lagerbewegungen abhängig 
sind. Im Berichtsjahr betrugen die nicht in den Leasingverbindlichkeiten erfassten Aufwendungen für derartige Verträge 245 T€ 
(Vorjahr: 424 T€), die Auszahlungen hierfür betrugen 122 T€
(Vorjahr: 377 T€).
Aufgrund von Verlängerungs- und Kündigungsoptionen ergeben sich 
potentielle künftige Zahlungsmittelabflüsse in Höhe von 58.674 T€ 
(Vorjahr: 61.265 T€). Diese betreffen insbesondere Verlängerungsoptionen von bis zu 20 Jahren für Gebäude sowie Betriebs- und 
Geschäftsausstattung. Diese Optionen wurden nicht in der 
Bewertung der Leasingverbindlichkeiten berücksichtigt, da ihre 
Wahrnehmung aktuell nicht als hinreichend sicher beurteilt wurde.
Darüber hinaus bestehen nicht bilanzierte künftige Verpflichtungen aus kurzfristigen Leasingverhältnissen in Höhe von 916 T€ 
(Vorjahr: 377 T€), aus Leasingverhältnissen über geringwertige 
Vermögenswerte in Höhe von 6.907 T€ (Vorjahr: 1.924 T€), sowie 
über variable Leasingzahlungen in Höhe von 124 T€ (Vorjahr:
2.483 T€) und aus Verträgen, die bereits abgeschlossen wurden, 
jedoch erst nach dem Bilanzstichtag beginnen, in Höhe von
4.075 T€ (Vorjahr: 4.458 T€).
21 | Finanzschulden
T€ 2022 2021
Kurzfristige Finanzschulden und kurzfristiger Anteil an
langfristigen Krediten 1.159.167 579.679
Langfristige Finanzschulden 436.392 1.018.837
1.595.559 1.598.516
Die Finanzschulden umfassten Verbindlichkeiten gegenüber 
Kreditinstituten, Wechselverbindlichkeiten, Verbindlichkeiten aus 
Leasingverhältnissen sowie sonstige Darlehensverpflichtungen.
Im Berichtsjahr wurden kurzfristige Finanzschulden in Höhe von
476 T€ (Vorjahr: 89.953 T€) sowie langfristige Finanzschulden in 
Höhe von 2.066 T€ (Vorjahr: 23.534 T€) in die Bilanzposition „Zur 
Veräußerung gehaltene Verbindlichkeiten“ umgegliedert. 
Die kurzfristigen Finanzschulden und der kurzfristige Anteil an
den langfristigen Krediten beliefen sich am Bilanzstichtag auf 
1.159.167 T€ (Vorjahr: 579.679 T€). Der Anstieg der kurzfristigen 
Finanzschulden resultierte im Wesentlichen aus der Umgliederung von ursprünglich langfristigen Finanzschulden in Höhe von 
593.587 T€ (RCF I). Zudem wurden Schuldscheindarlehen aufgrund 
ihrer Fälligkeitsstruktur in Höhe von 98.079 T€ in kurzfristige Schulden umgegliedert. Gegenläufig wurden Schuldscheindarlehen in 
Höhe von 53.686 T€ aufgrund ihrer Fälligkeit zurückgeführt.
Die langfristigen Finanzschulden beliefen sich am Bilanzstichtag auf 436.392 T€ (Vorjahr: 1.018.837 T€). Die Veränderung ist im 
Wesentlichen in der oben genannten Umgliederung der ursprünglich langfristigen Finanzschulden begründet.
Zum 31. Dezember 2022 wurde der bestehende Betriebsmittelkredit RCF III mit ursprünglicher Laufzeit bis Ende 2022 in Höhe 
von 324 Mio. € und somit in voller Höhe in Anspruch genommen. 
Die Laufzeit des Kredits wurde im Dezember 2022 bis ursprünglich 
bis Mitte 2023 verlängert (zuletzt prolongiert bis 31. August 2023). 
Der Kredit wird zu 90 Prozent durch die Bundesregierung und die 
Landesregierungen von Bayern, Niedersachsen und NordrheinWestfalen im Rahmen der Corona-Hilfsmaßnahmen abgesichert 
(Bund-Länder-Großbürgschaft im Zusammenhang mit der Covid-19-
Pandemie). 
Die konzernweiten Finanzschulden blieben im Geschäftsjahr 
weitestgehend konstant. Die LEONI AG verzeichnete jedoch einen 
gestiegenen Finanzierungsbedarf, der durch die weitere Inanspruchnahme eines bestehenden Konsortialkredits (RCF I mit 
einem verfügbaren Gesamtvolumen von 750 Mio. € und Fälligkeit Ende August 2023) gedeckt wurde. Durch eine zusätzliche 
Netto-Aufnahme von 86 Mio. € im Geschäftsjahr 2022 erhöhte 
sich die Inanspruchnahme des RCF I auf nunmehr 610 Mio. €. Die 
Inanspruchnahme des bestehenden Konsortialkredits RCF II verringerte sich im Geschäftsjahr um 18 Mio. € (netto) auf insgesamt 
132 Mio. €. Der verfügbare Gesamtrahmen des RCF II betrug 150 
Mio. €. Die Laufzeit des ursprünglich Ende 2022 fälligen Kredits 
wurde im Dezember 2022 bis Ende August 2023 verlängert.
Die in Anspruch genommenen Kreditlinien des RCF I, RCF II und RCF 
III sind innerhalb der nächsten zwölf Monate nach dem Bilanzstichtag fällig. Somit wurden diese in der Bilanz zum 31. Dezember 2022 
unter den kurzfristigen Finanzschulden ausgewiesen. 



=== Seite 173 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Der Konzern steuert die Kapitalstruktur und nimmt Anpassungen 
unter Berücksichtigung des Wandels der wirtschaftlichen Rahmenbedingungen und der eigenen finanziellen Situation vor. Der Konzern befindet sich derzeit in einem Refinanzierungsprozess, der 
bereits im Jahr 2021 begonnen wurde. Im Geschäftsjahr 2022 
wurde eine neue Refinanzierungsstruktur mit den beteiligten 
Banken vereinbart, deren Umsetzung im aktuellen Geschäftsjahr 
an der Bedingung scheiterte, die BG AM zu verkaufen. Daraufhin 
wurde zu Beginn des Geschäftsjahres 2023 ein Restrukturierungsplan aufgestellt, der unter anderem durch einen Schuldenschnitt, 
eine Kapitalherabsetzung und eine anschließende Kapitalerhöhung 
die Refinanzierung des Konzerns sichern soll. Im Erörterungs- und 
Abstimmtermin im Rahmen des StaRUG-Verfahrens haben die 
Gläubigergruppen dem Restrukturierungsplan zugestimmt. Für 
weitere Details wird auf die Textziffer 36 verwiesen.
LEONI überwacht das Kapital mithilfe eines Verschuldungsgrads 
(„Gearing“), der dem Verhältnis von Nettofinanzschulden zu Eigenkapital entspricht. 
T€ 2022 2021
Finanzschulden 1.595.559 1.598.516
abzüglich liquide Mittel  -210.722 -164.635
Nettofinanzschulden 1.384.837 1.433.880
Finanzschulden in “Zur Veräußerung gehaltene Verbindlichkeiten”
enthalten 2.541 113.487
Liquide Mittel in “Zur Veräußerung gehaltene Vermögenswerte”
enthalten 0 -7.277
Nettofinanzschulden inklusive in “Zur Veräußerung gehaltene
Vermögenswerte/Verbindlichkeiten” enthaltenen Positionen 1.387.378 1.540.090
Eigenkapital -377.957 229.412
Verschuldungsgrad („Gearing“) -366% 671%
Am Ende des Geschäftsjahres 2022 betrug der Verschuldungsgrad durch das negativ ausgewiesene Eigenkapital infolge hoher 
Wertminderungen rechnerisch -366 Prozent (Vorjahr: 671 Prozent). 
Für weitere Informationen zu diesen Wertminderungen wird auf die  
Textziffern 17 und 18 verwiesen. Weitere Details zur nachhaltigen 
Verbesserung des Verschuldungsgrades im Zusammenhang mit 
dem Restrukturierungsplan sind in Textziffer 36 zu finden.
Die aktuelle Finanz- und Liquiditätslage des LEONI-Konzerns 
wird im Konzernlagebericht ( 3.4. Finanzlage) ausführlich dargestellt. Für Zwecke der Erläuterungen zur Kapitalsteuerung und 
der Refinanzierung von LEONI wird hierauf bzw. die Going Concern 
Berichterstattung in Textziffer Grundlagen verwiesen. 
Die Entwicklung der Finanzschulden ist in der nachfolgenden 
Tabelle dargestellt:
T€ kurzfristig langfristig Summe
01.01.2022 579.679 1.018.837 1.598.516
zahlungswirksame Veränderungen
Aufnahme 54.932 134.808 189.740
Tilgung -159.701 0 -159.701
zahlungsunwirksame Veränderungen
Umgliederungen 731.176 -731.176 0
Effekt aus Währungsumrechnung 1.126 0 1.126
Bewertungseffekte -6.581 -8.712 -15.293
Erfassung Leasingverbindlichkeiten -47.361 44.168 -3.193
 Umgliederung in “Zur Veräußerung 
 gehaltene Verbindlichkeiten” 5.897 -21.533 -15.636
31.12.2022 1.159.167 436.392 1.595.559
01.01.2021 50.142 1.542.873 1.593.015
zahlungswirksame Veränderungen
Aufnahme 6.881 105.999 112.880
Tilgung -4.801 -7.357 -12.158
zahlungsunwirksame Veränderungen
Umgliederungen 608.265 -608.265 0
Effekt aus Währungsumrechnung -62 4.369 4.307
Bewertungseffekte 6.858 9.180 16.038
Erfassung Leasingverbindlichkeiten 2.534 -2.250 284
 Umgliederung in “Zur Veräußerung 
 gehaltene Verbindlichkeiten” -90.140 -25.712 -115.852
31.12.2021 579.679 1.018.837 1.598.516



=== Seite 177 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
2022  T€ 
Buchwert 
31.12.2022
Cashflow 
2023
Cashflow 
2024
Cashflow 
2025 – 2027
Cashflow 
ab 2028
Originäre finanzielle Verbindlichkeiten
Verbindlichkeiten aus Lieferungen und Leistungen -820.812 -820.812
Verbindlichkeiten gegenüber Kreditinstituten -1.018.767 -1.018.421 -179
Verbindlichkeiten aus der Annahme gezogener Wechsel und der Ausstellung eigener Wechsel und sonstige Finanzschulden -72 -72
Schuldscheindarlehen -343.462 -107.225 -159.555 -74.217 -22.110
Sonstige finanzielle Verbindlichkeiten -50.345 -50.345
Leasingverbindlichkeiten -233.257 -49.189 -41.246 -79.127 -109.220
Derivative finanzielle Verbindlichkeiten
Devisenderivate ohne Hedge-Beziehung -2.036 157.804
-159.850
Devisen- und Zinsderivate in Verbindung -8.809 89.567
mit Cashflow Hedges -96.069 -518 327
2021  T€ 
Buchwert 
31.12.2021
Cashflow 
2022
Cashflow 
2023
Cashflow 
2024 – 2026
Cashflow 
ab 2027
Originäre finanzielle Verbindlichkeiten
Verbindlichkeiten aus Lieferungen und Leistungen -739.919 -739.919
Verbindlichkeiten gegenüber Kreditinstituten -949.924 -480.892 -468.852 -179
Verbindlichkeiten aus der Annahme gezogener Wechsel und der Ausstellung eigener Wechsel und sonstige Finanzschulden -72 -72
Schuldscheindarlehen -399.967 -58.794 -102.203 -230.087 -22.278
Sonstige finanzielle Verbindlichkeiten -62.070 -62.070
Leasingverbindlichkeiten -248.554 -49.189 -41.246 -79.127 -109.220
Derivative finanzielle Verbindlichkeiten
Devisenderivate ohne Hedge-Beziehung -10.647 509.988
-521.533
Devisen- und Zinsderivate in Verbindung -4.613 117.509
mit Cashflow Hedges -120.099 -904 -845
Neben den oben dargestellten finanziellen Verbindlichkeiten sind 
im Berichtsjahr in der Veräußerungsgruppe nach IFRS 5 (siehe hierzu   Textziffer 4) finanzielle Verbindlichkeiten in Höhe von 2.541 T€ 
(Vorjahr: 176.821 T€) enthalten, davon Leasingverbindlichkeiten in 
Höhe von 2.541 T€ (Vorjahr: 29.946 T€).
Einbezogen wurden alle Instrumente, die sich zum jeweiligen Bilanzstichtag im Bestand befanden und für die bereits Zahlungen vertraglich vereinbart waren. Fremdwährungsbeträge wurden jeweils 
mit dem Stichtagskassakurs umgerechnet. Die variablen Zinszahlungen aus den Finanzinstrumenten wurden unter Zugrundelegung der zuletzt vor dem jeweiligen Bilanzstichtag fixierten Zinssätze ermittelt. Kann LEONI wählen, zu welchem Zeitpunkt eine 
Rückzahlung von finanziellen Verbindlichkeiten erfolgt, wird die Verbindlichkeit dem Zeitraster zugeordnet, in dem LEONI frühestens 
zur Rückzahlung aufgefordert werden kann. Zum Zwecke der Transparenz wurden bei den Devisenderivaten sowohl die Mittelabflüsse 
als auch die Mittelzuflüsse in vorstehender Tabelle dargestellt.
Zur Absicherung von Beträgen in Währungen, die nicht frei handelbar sind, wurden „Non-Deliverable Forwards“ (NDF) abgeschlossen. 
Bei dieser Art von Fremdwährungsgeschäften erfolgt die Erfüllung 
bei Fälligkeit nicht durch die Abwicklung von Zahlungsströmen 
in den entsprechenden Währungen, sondern in Form einer Ausgleichszahlung.



=== Seite 204 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Zehnjahresübericht
nach IFRS 2022 2021 2020 2019 2018 2017 2016 2015 2014 2013
Umsatz Konzern T€ 5.093.363 5.118.923 4.133.538 4.845.712 5.101.123 4.925.297 4.431.322 4.502.940 4.103.434 3.917.886
EMEA (ohne Deutschland) % 40,6 41,1 45,4 45,9 42,4 41,5 40,8 39,9 39,0 40,6
Deutschland % 29,0 27,1 23,5 23,2 27,2 27,7 28,3 25,5 27,0 27,8
Amerika % 17,2 16,8 16,0 17,1 15,6 15,2 15,8 16,4 15,1 14,7
Asien % 13,2 15,0 15,1 13,8 14,8 15,6 15,1 18,2 18,9 16,9
Wire & Cable Solutions % 28,8 37,7 38,5 37,5 37,9 37,8 39,3 40,7 41,5 40,8
Wiring Systems % 71,2 62,3 61,5 62,5 62,1 62,2 60,7 59,3 58,5 59,2
Aufwendungen Materialaufwand T€ 3.160.375 3.004.530 2.413.448 2.866.138 2.998.025 2.880.569 2.554.381 2.675.797 2.436.320 2.354.687
Materialaufwand % vom Umsatz 62,0 58,7 58,4 59,1 58,8 58,5 57,6 59,4 59,4 60,1
Personalaufwand T€ 1.182.987 1.231.554 1.122.081 1.236.733 1.120.472 1.058.560 971.336 925.453 816.751 766.038
Personalaufwand % vom Umsatz 23,2 24,1 27,1 25,5 22,0 21,5 21,9 20,6 19,9 19,6
Abschreibungen T€ 195.264 204.268 221.739 204.550 158.590 149.524 151.094 147.029 123.392 120.992
Abschreibungen % vom Umsatz 3,8 4,0 5,4 4,2 3,1 3,0 3,4 3,3 3,0 3,1
Ergebnis EBITDA T€ -344.182 295.411 -57.917 -179.396 302.843 376.686 230.247 298.356 305.897 284.137
EBIT T€ -539.446 91.143 -279.656 -383.946 144.253 227.162 79.153 151.327 182.505 163.145
EBIT-Marge % vom Umsatz -10,6 1,8 -6,8 -7,9 2,8 4,6 1,8 3,4 4,4 4,2
EBIT vor Sondereffekten 2 T€ 18.214 129.594 – – – – – – – –
Ergebnis vor Steuern (aus fortgeführten Aktivitäten) T€ -610.798 20.641 -336.902 -418.897 120.922 202.223 54.799 125.859 150.719 131.220
Konzernüberschuss / -fehlbetrag T€ -604.683 -47.859 -330.136 -434.838 73.245 145.508 11.518 77.269 115.060 105.896
Cashflow1 Free Cashflow T€ 126.008 -11.541 -73.742 4 -307.831 -140.213 11.065 -27.494 -5.194 -37.878 36.788
Bilanz Sachanlagen, immaterielle Vermögenswerte, Goodwill T€ 814.964 1.378.285 1.567.566 1.658.705 1.422.408 1.263.505 1.167.442 1.131.546 1.040.410 940.455
Nettofinanzschulden3 T€ 1.387.377 1.540.090 1.428.545 4 1.185.571 612.676 406.236 403.574 321.565 316.200 256.990
Eigenkapital T€ -377.957 229.412 265.965 636.138 1.081.438 1.041.886 917.164 996.328 917.755 827.597
Eigenkapital % der Bilanzsumme -14,2 6,7 7,6 17,7 31,2 33,1 31,1 35,1 34,4 34,5
Eigenkapitalrendite / ROE % 160,0 -20,9 -124,1 -68,4 6,8 14,0 1,3 7,8 12,5 12,8
Mitarbeiter Mitarbeiter zum 31.12. 95.090 101.372 101.007 94.928 92.549 86.340 79.037 74.018 67.988 61.591
davon im Ausland % 96,7 95,7 95,5 94,9 94,5 94,6 94,5 94,1 93,7 93,1
Aktie Marktkapitalisierung zum 31.12. Mio. € 180,0 324,1 217,2 338,1 989,2 2.038,2 1.105,8 1.190,6 1.613,7 1.774,9
Konzernüberschuss / -fehlbetrag je Aktie € -18,52 -1,46 -10,10 -13,30 2,31 4,49 0,33 2,36 3,51 3,23
Dividende je Aktie € 0,00 0,00 0,00 0,00 0,00 1,40 0,50 1,00 1,20 1,00
Aktienkurs zum 31.12. (zur Berechnung der Dividendenrendite) € 5,51 9,92 6,65 10,35 30,28 62,39 33,85 36,45 49,40 54,33
Dividendenrendite % 0 0 0 0 0 2,2 1,5 2,7 2,4 1,8
1 Geänderte Ermittlung ab 2016/2018.
2 Die Kennzahl stellt die Bereinigung des EBIT um außergewöhnliche Einmaleffekte dar, um eine bessere Vergleichbarkeit zwischen den Perioden und Interpretation der operativen Ertragskraft zu ermöglichen. Als Sondereffekte werden Effekte aus der Refinanzierung des Konzerns (inkl. Wertminderungen), aus Restrukturierungsmaßnahmen, aus M&A-Transaktionen sowie Sonderkosten im Zusammenhang mit dem Ukraine-Krieg klassifiziert.
3 Für Geschäftsjahre 2020, 2021 und 2022 Nettofinanzschulden inklusive in „Zur Veräußerung gehaltene Vermögenswerte/ Verbindlichkeiten“ enthaltener Positionen.
4 Sachgerecht angepasst aufgrund Reklassifizierung von an Factoring-Partner verpfändeten Bankkonten in Höhe von 5.049 T€.


