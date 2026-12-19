# Anfrage: bilanzqualitaet

## Rolle und Regeln

Du bist Analyst in einem Financial-Due-Diligence-Team und machst ein
Red-Flag-Screening auf Basis eines öffentlichen Geschäftsberichts (Outside-in, ohne Datenraum).

Regeln:
- Stütze jede Aussage auf die mitgeschickten Seiten. Nichts ergänzen, was dort nicht steht.
- "zitat" muss ein wörtlicher, kurzer Ausschnitt (max. 1-2 Sätze) von genau der angegebenen Seite sein.
- Ampel: "rot" = wesentliches Risiko mit möglicher Kaufpreis- oder Vertragsrelevanz,
  "gelb" = beobachten bzw. im Datenraum vertiefen, "gruen" = keine Auffälligkeiten,
  "keine_angaben" = die Seiten enthalten zu dieser Kategorie nichts Verwertbares.
- Formuliere 2-4 konkrete Fragen, die ein Käufer dem Management stellen würde.
- Schreibe auf Deutsch, knapp und sachlich.

## Antwortformat

Antworte ausschließlich mit JSON nach diesem Schema und speichere es als `antworten/bilanzqualitaet.json`:

```json
{
  "type": "object",
  "properties": {
    "ampel": {
      "type": "string",
      "enum": [
        "rot",
        "gelb",
        "gruen",
        "keine_angaben"
      ]
    },
    "begruendung": {
      "type": "string"
    },
    "funde": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "beschreibung": {
            "type": "string"
          },
          "seite": {
            "type": "integer"
          },
          "zitat": {
            "type": "string"
          },
          "schwere": {
            "type": "string",
            "enum": [
              "hoch",
              "mittel",
              "niedrig"
            ]
          }
        },
        "required": [
          "beschreibung",
          "seite",
          "zitat",
          "schwere"
        ],
        "additionalProperties": false
      }
    },
    "fragen_management": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "ampel",
    "begruendung",
    "funde",
    "fragen_management"
  ],
  "additionalProperties": false
}
```

## Aufgabe

Unternehmen: Leoni AG
Kategorie: Bilanzqualität und Sondereffekte

Prüfpunkte:
- Gab es hohe Wertminderungen auf Goodwill oder andere Vermögenswerte?
- Wie groß ist der Abstand zwischen berichtetem und bereinigtem Ergebnis, und welche Sondereffekte werden herausgerechnet?
- Gibt es auffällige Geschäfte mit nahestehenden Personen oder einen Wechsel des Abschlussprüfers?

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



=== Seite 51 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Wirtschaftsbericht
3.2. Geschäftsverlauf im Überblick und Vergleich 
mit der Prognose
LEONI erzielte im Geschäftsjahr 2022 einen gegenüber Vorjahr annähernd stabilen Konzernumsatz von 5,1 Mrd. €. Trotz der schwierigen Rahmenbedingungen, die von volatilen Kundenabrufen wegen 
Lieferkettenstörungen insbesondere durch die Halbleiterknappheit 
und Produktionsstörungen in der Ukraine geprägt waren, konnten 
wir das Geschäftsvolumen sowohl im Segment Bordnetz-Systeme 
als auch im Bereich Automobilkabel – dem wesentlichen verbliebenen Teil der Wire & Cable Solutions Division – ausweiten. Dem stand 
der Wegfall des Umsatzes der im Januar 2022 veräußerten Industriekabel-Aktivitäten (BG IN) und der im Geschäftsjahr 2021 veräußerten LEONI Schweiz AG gegenüber.
Im Ergebnis machten sich neben dem nur noch anteilig enthaltenen 
Ergebnisbeitrag der BG IN vor allem gestiegene Rohmaterial- und 
Logistikkosten, die Lohninflation sowie Effizienzverluste bemerkbar, die im Wesentlichen aus der hohen Volatilität der Kundenabrufe resultierten. Die sich daraus ergebenden Mehrkosten konnten 
noch nicht vollständig an unsere Kunden weitergegeben werden. 
Hinzu kamen Drohverlustrückstellungen aufgrund der voraussichtlich weiter steigenden Faktorkosten (Rohmaterial, Logistik, Personal) sowie zu erwartenden Volumenrückgängen und negativen 
Wechselkurseffekten, deren Kompensation weiterhin mit unseren 
Kunden verhandelt wird. Die Entlastung aus der Weitergabe der 
Kosten an den Kunden wirkt sich zeitversetzt auf das Ergebnis aus. 
Des Weiteren konnte die anvisierte Refinanzierung nicht wie geplant umgesetzt werden, nachdem der Vollzug des Verkaufs der 
Business Group Automotive Cable Solutions im Dezember 2022 
seitens des Käufers überraschend verweigert wurde. Die zum Bewertungsstichtag unsichere Finanzierungssituation führte unter 
anderem zu einer eingeschränkten Vergabefähigkeit für neue Aufträge seitens der Kunden sowie weiteren operativen Risiken im 
Hinblick auf die Durchführung von Restrukturierungsmaßnahmen, 
mit entsprechenden Auswirkungen auf die mittel- bis langfristigen Geschäftsaussichten. Damit sich diese geänderten Rahmenbedingungen und die erhöhten Unsicherheitsfaktoren in der für 
die Durchführung des Werthaltigkeitstests verwendeten Planung 
widerspiegeln, wurde die vom Aufsichtsrat genehmigte Mittelfristplanung um ergänzende Planungsannahmen aus dem in Anlehnung 
an IDW S6 erstellten Sanierungsgutachten des externen Sanierungsgutachters ergänzt. Die Werthaltigkeitsprüfung auf Basis der 
Wertverhältnisse vor Refinanzierung, das heißt unter Berücksichtigung der Risiken einer eingeschränkten Vergabefähigkeit für neue 
Kundenaufträge sowie weiterer operativer Risiken auf Grund der 
unsicheren Finanzierungssituation, erforderte zum 31. Dezember 
2022 Wertminderungen in Höhe von 603 Mio. €. Diese enthalten im 
Konzernabschluss die vollständige Wertminderung auf Geschäftsoder Firmenwerte in Höhe von 69 Mio. €, die sich in der Gewinnund Verlustrechnung in den sonstigen betrieblichen Aufwendungen niederschlugen. Des Weiteren sind darin Wertminderungen auf 
Sachanlagevermögen in Höhe von 512 Mio. € und auf immaterielle 
Vermögenswerte in Höhe von 23 Mio. € enthalten. In der Gewinnund Verlustrechnung wirkten sich davon 527 Mio. € in den Umsatzkosten und 8 Mio. € in den Verwaltungskosten aus. Die genannten 
Wertminderungen werden im EBIT vor Sondereffekten bereinigt.
In Summe nahm das Ergebnis vor Zinsen und Steuern (EBIT) vor 
Sondereffekten auf 18 Mio. € (Vorjahr: 130 Mio. €) ab. Davon entLEONI-Standorten dupliziert. Dabei übernahmen die Kunden der jeweiligen Projekte die Investitionskosten für die Duplizierung sowie 
dadurch notwendige Anpassungen der Stückpreise. Im Zusammenhang mit dem Krieg zwischen Russland und der Ukraine fielen 2022 
Sonderkosten in Höhe von 18 Mio. € an, um die das EBIT vor Sondereffekten bereinigt ist. Neben diesen direkt erfassbaren Belastungen etwa durch Wertberichtigungen verursacht die Produktion 
unter Kriegsbedingungen auch Effizienzverluste. Diese werden nicht 
bereinigt und sind somit im EBIT vor Sondereffekten enthalten.
ValuePlus
Anfang 2022 haben wir mit der Umsetzung des Performance- und 
Strategieprogramms ValuePlus begonnen, das auf dem 2021 erfolgreich abgeschlossenen Programm VALUE 21 aufbaut. Im Rahmen von 
ValuePlus soll das Geschäftsmodell beider Divisionen der LEONI AG 
geschärft werden. Ziel ist es, die Marktchancen der Automobil- und 
Nutzfahrzeugindustrie künftig noch besser zu nutzen und in profitables, cashflow-starkes Geschäft zu überführen. Im Berichtsjahr 
war nur die Division WSD im Fokus von ValuePlus. Es konnten sowohl 
bei der zukunftsorientierten Ausrichtung des WSD-Geschäftsmodells im Kontext z. B. neuer Fahrzeugarchitekturen, Automatisierungstechnologien und Nachhaltigkeitsaspekten als auch bei der 
Performance-Optimierung Fortschritte erzielt werden. Durch den 
strukturierten Ansatz zur Abwehr und Weitergabe von Mehrkosten 
kompensierten wir 2022 einen wesentlichen Teil der inflationsbedingten Steigerung des Materialaufwands. Darüber hinaus wirkte 
die kontinuierliche Performance-Optimierung Mehrkosten in der 
Produktion – z. B. durch Volatilität und Lohninflation – entgegen. 
Negative Effekte des globalen Marktumfeldes ließen sich so deutlich dämpfen, wenn auch nicht vollständig kompensieren.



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



=== Seite 98 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
schuldet und 150 Mio. € neues Eigenkapital sichert, beinhaltet eine 
Herabsetzung des Grundkapitals der LEONI AG auf 0 € und damit 
das Ausscheiden der bisherigen Aktionär*innen.
Der Restrukturierungsplan wird die LEONI AG und den Konzern 
wesentlich entschulden und mit frischer Liquidität ausstatten.
Es umfasst die folgenden wesentlichen Eckpunkte:
• Ausgewählte Konsortialdarlehensgeber und die beitretenden 
Schuldscheindarlehensgläubiger der LEONI AG sind bereit,
rd. 50 Prozent ihrer betroffenen Forderungen an eine von
Herrn Stefan Pierer neu zu gründende Gesellschaft gegen
Ausreichung eines Wertaufholungsinstruments zu übertragen. 
Das durch die von Herrn Stefan Pierer neu gegründete Gesellschaft einzuräumende Wertaufholungsinstrument entspricht 
einer wirtschaftlichen Beteiligung an der LEONI AG von
45 Prozent. Der Restrukturierungsplan sieht vor, dass die
verbleibenden Schuldscheindarlehensgläubiger entweder ebenfalls der Lösung beitreten und 50 Prozent ihrer Forderungen auf 
die neu gegründete Gesellschaft übertragen oder auf einen 
entsprechenden Forderungsbetrag verzichten. Der Gesamtbetrag der zu übertragenden oder zu verzichtenden Forderungen beläuft sich damit auf 708 Mio. €.
• Das Grundkapital der LEONI AG wird im Zuge einer vereinfachten 
Kapitalherabsetzung durch Zusammenlegung aller Aktien auf 
null Euro reduziert. Dadurch kommt es zum erfolgsneutralen Verlustausgleich innerhalb des Eigenkapitals ohne Auswirkungen auf 
die Gesamtergebnisrechnung. Damit endet die Börsennotierung 
der Aktien der LEONI AG.
• Im Wege einer Barkapitalerhöhung mit Ausgabe von 50.000.000 
auf den Namen lautende neuen Stückaktien mit anteiligem 
Betrag am Grundkapital in Höhe von 1,00 € wird durch die von 
Herrn Stefan Pierer neu gegründete Gesellschaft ein Betrag von 
150 Mio. € (einschließlich 100 Mio. € Baragio) an die LEONI AG 
geleistet. Zusätzlich werden durch die neu zu gründende Gesellschaft die zuvor erworbenen Forderungen in Höhe von 708 Mio. €
als Sachagio in Form eines Erlasses in die Gesellschaft eingebracht. Soweit diese Forderungen werthaltig sind, werden sie 
in der Kapitalrücklage erfasst, während der nicht werthaltige 
Teil erfolgswirksam das Eigenkapital stärkt. Im Zuge dieser 
Kapitalerhöhung, zu der ausschließlich die von Herrn Stefan
Pierer neu gegründete Gesellschaft zugelassen werden soll, 
wird diese Gesellschaft neue Alleingesellschafterin.
• Auf dieser Basis sind die Finanzierungspartner bereit, die verbleibenden Darlehen und Schuldscheine in Höhe von rd. 0,7 Mrd. €
bis Ende 2026 zu neuen kommerziellen Bedingungen inkl. Sicherheiten zu prolongieren und so die Durchfinanzierung für die kommenden Jahre sicherzustellen. 
Als Folge der Umsetzung der Kapitalmaßnahmen wird die LEONI 
AG neue Liquidität aus der Kapitalerhöhung in Höhe von 150 Mio. € 
erhalten und von Finanzverbindlichkeiten in Höhe eines Gesamtbetrages von 708 Mio. € entlastet. Der Vorstand geht davon aus, 
dass durch die genannten Kapitalmaßnahmen die bilanzielle Überschuldung der LEONI AG beseitigt wird. Ein Teil der finanzierenden 
Banken gewährt für die Umsetzung des Konzepts eine Brückenfinanzierung in Höhe von bis zu 60 Mio. €, die aus den durch die 
Barkapitalerhöhung zufließenden Mitteln zurückzuzahlen ist.
Die LEONI AG hat mit der Umsetzung des Restrukturierungsplans unter Anwendung des Unternehmensstabilisierungs- und 
restrukturierungsgesetzes (StaRUG) bereits begonnen und am
31. März 2023 beim Amtsgericht Nürnberg – Restrukturierungsgericht – das Restrukturierungsvorhaben angezeigt. Die Vorlage des Restrukturierungsplan erfolgte am 8. Mai 2023. Darauf aufbauend fand am 31. Mai 2023 der Erörterungs- und 
Abstimmungstermin statt. In diesem Zusammenhang wurde dem 
Restrukturierungsplan mit der erforderlichen Mehrheit von jeweils 
mind. 75 Prozent innerhalb von zwei der insgesamt drei Gruppen
von Planbetroffenen zugestimmt. Aus diesem Grund sieht der 
Vorstand gute und deutlich überwiegend wahrscheinliche Aussichten, dass auf Antrag der Gesellschaft die gerichtliche 
Bestätigung des Restrukturierungsplans (§§ 60ff. StaRUG) und 
mangels hinreichender Erfolgsaussichten von etwaigen Rechtsmitteln (§§ 64, 66 StaRUG) auch der Eintritt der Rechtskraft des 
Restrukturierungsplans erfolgen wird. Im Übrigen liegen nach 
Kenntnis der Gesellschaft keine Anhaltspunkte vor, wonach in 
der Folge nicht auch alle weiteren Schritte zur Umsetzung der 
Restrukturierungstransaktion vollzogen werden können.
Gleichwohl steht die Umsetzung des Restrukturierungsplans im 
Wege des StaRUG-Verfahrens unter dem Vorbehalt der fusionskontrollrechtlichen Freigabe, weiterer üblicher Vorbehalte (z. B. 
die Eintragungen der Kapitalmaßnahmen ins Handelsregister), der 
rechtskräftigen Bestätigung des Restrukturierungsplans, dem 
Vorliegen der Volldokumentation der erforderlichen Vertragswerke sowie dem Vollzug der Barkapitalerhöhung. Darüber hinaus 
bestehen Anfechtungsrisiken aus dem rechtskräftig bestätigten 
Restrukturierungsplan und den Rechtshandlungen, die im Vollzug 
des Restrukturierungsplans erfolgen.



=== Seite 121 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Grundlagen
wesentlichen Schuldscheingläubigern und Herrn Pierer auf einen 
Restrukturierungsplan unter Anwendung des Unternehmensstabilisierungs- und restrukturierungsgesetzes (StaRUG) einigen. 
Für Details zum Restrukturierungsplan verweisen wir auf den 
Nachtragsbericht in der Textziffer 36. Die LEONI AG hat mit der 
Umsetzung des Restrukturierungsplans unter Anwendung des 
Unternehmensstabilisierungs- und restrukturierungsgesetzes 
bereits begonnen und am 31. März 2023 beim Amtsgericht Nürnberg – Restrukturierungsgericht – das Restrukturierungsvorhaben 
angezeigt. Die Vorlage des Restrukturierungsplans erfolgte am 8. 
Mai 2023. Darauf aufbauend fand am 31. Mai 2023 der Erörterungsund Abstimmungstermin statt. In diesem Zusammenhang wurde 
dem Restrukturierungsplan mit der erforderlichen Mehrheit von 
jeweils mindestens 75 Prozent innerhalb von zwei der insgesamt 
drei Gruppen von Planbetroffenen zugestimmt. Aus diesem Grund 
sieht der Vorstand gute und deutlich überwiegend wahrscheinliche Aussichten, dass auf Antrag der Gesellschaft die gerichtliche Bestätigung des Restrukturierungsplans (§§ 60ff. StaRUG) 
und mangels hinreichender Erfolgsaussichten von etwaigen 
Rechtsmitteln (§§ 64, 66 StaRUG) auch der Eintritt der Rechtskraft des Restrukturierungsplans erfolgen wird. Im Übrigen liegen 
nach Kenntnis der Gesellschaft keine Anhaltspunkte vor, wonach 
in der Folge nicht auch alle weiteren Schritte zur Umsetzung der 
Restrukturierungstransaktion vollzogen werden können.
Gleichwohl steht die Umsetzung des Restrukturierungsplans im 
Wege des StaRUG-Verfahrens unter dem Vorbehalt der fusionskontrollrechtlichen Freigabe, weiterer üblicher Vorbehalte (z. B. 
die Eintragung der Kapitalmaßnahmen ins Handelsregister), der 
rechtskräftigen Bestätigung des Restrukturierungsplans, dem 
Vorliegen der Volldokumentation der erforderlichen Vertragswerke sowie dem Vollzug der Barkapitalerhöhung. Darüber hinaus 
bestehen Anfechtungsrisiken aus dem rechtskräftig bestätigten 
Restrukturierungsplan und den Rechtshandlungen, die im Vollzug 
des Restrukturierungsplans erfolgen.
Bis zur Umsetzung des neuen Finanzierungskonzepts einschließlich der Verlängerung der Fälligkeiten der RCF-Kreditlinien und der 
Schuldscheindarlehen bis Ende 2026, der Entschuldung der LEONI 
und der Kapitalherabsetzung mit anschließender Kapitalerhöhung 
von 150 Mio. € inklusive der Prozessabsicherung für das StaRUGVerfahren sowie der kartellrechtlichen Anmeldung besteht ein 
bestandsgefährdendes Finanzierungsrisiko und ein damit einhergehendes weiteres bestandsgefährdendes Liquiditätsrisiko für die 
Fähigkeit von LEONI zur Fortführung der Unternehmenstätigkeit 
gemäß § 322 Abs. 2 Satz 3 HGB. 
Zusammenfassend schätzt der Vorstand die Erfolgsaussichten 
der Umsetzung des Restrukturierungsplans sowie der sonstigen im Sanierungsplan enthaltenen mitigierenden Maßnahmen 
als überwiegend wahrscheinlich ein. Daher sieht der Vorstand die 
Fortführung der Unternehmenstätigkeit mit überwiegender Wahrscheinlichkeit als gegeben an.
Der vorliegende Konzernabschluss zum 31. Dezember 2022 wurde 
vom Vorstand am 5. Juni 2022 zur Vorlage an den Aufsichtsrat 
freigegeben. Der Konzernabschluss wird im Unternehmensregister 
veröffentlicht.
Positive Effekte auf die Liquidität ergeben sich auch aus dem 
2022 gestarteten Strategie- und Performance-Programm ValuePlus, das an das 2021 erfolgreich abgeschlossene Programm 
VALUE 21 anknüpft und sowohl die neue Organisationsstruktur als 
auch die Auswirkungen veränderter externer Rahmenbedingungen 
wie der Halbleiterkrise, des Kriegs in der Ukraine und der sich 
abmildernden Folgen von Covid-19 berücksichtigt. Ein wesentlicher Teil von ValuePlus ist ein kontinuierliches, auf VALUE 21 aufbauendes Programm zur Performancesteigerung, dessen Erfolge 
fortlaufend gemessen werden. 2022 wurden entsprechende 
Maßnahmen zur Effizienzverbesserung und Kompensation marktbedingter Materialpreisinflation sowie Abrufvolatilität umgesetzt, 
die sowohl zur Profitabilität als auch zur Liquiditätssituation positiv beigetragen haben.
Unter Berücksichtigung der aktuellen Entwicklungen und seiner Einschätzungen bzgl. der möglichen Auswirkungen und der 
in Umsetzung befindlichen Maßnahmen, geht der Vorstand derzeit davon aus, dass mit überwiegender Wahrscheinlichkeit keine 
Liquiditätslücken auftreten werden.
Aufgrund des gescheiterten Vollzugs des Verkaufs der Business 
Group Automotive Cable Solutions und des Endes der Laufzeit 
wesentlicher Kredite Mitte 2023 bestand die Notwendigkeit, die 
bereits geplante Refinanzierung mit einer Laufzeit bis 2025 neu 
zu konzipieren. Die Konsortialbanken hatten sich kurzfristig bereit 
erklärt, die zum 31. Dezember 2022 fälligen Kreditlinien vorübergehend bis ursprünglich Mitte 2023 zu prolongieren (zuletzt prolongiert bis 31. August 2023). Wie in der Ad-Hoc-Mitteilung vom 3. 
April 2023 berichtet, konnte sich LEONI mit den Konsortialbanken, 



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



=== Seite 187 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Weitere Informationen
lustausgleich innerhalb des Eigenkapitals ohne Auswirkungen auf 
die Gesamtergebnisrechnung. Damit endet die Börsennotierung 
der Aktien der LEONI AG.
• Im Wege einer Barkapitalerhöhung mit Ausgabe von 50.000.000 
auf den Namen lautende neuen Stückaktien mit anteiligem 
Betrag am Grundkapital in Höhe von 1,00 € wird durch die von 
Herrn Stefan Pierer neu gegründete Gesellschaft ein Betrag von 
150 Mio. € (einschließlich 100 Mio. € Baragio) an die LEONI AG 
geleistet. Zusätzlich werden durch die neu zu gründende Gesellschaft die zuvor erworbenen Forderungen in Höhe von bis zu
708 Mio. € als Sachagio in Form eines Erlasses in die Gesellschaft eingebracht. Soweit diese Forderungen werthaltig sind, 
werden sie in der Kapitalrücklage erfasst, während der nicht 
werthaltige Teil erfolgswirksam das Eigenkapital stärkt. Im Zuge 
dieser Kapitalerhöhung, zu der ausschließlich die von Herrn
Stefan Pierer neu gegründete Gesellschaft zugelassen werden 
soll, wird diese Gesellschaft neue Alleingesellschafterin.
• Auf dieser Basis sind die Finanzierungspartner bereit, die verbleibenden Darlehen und Schuldscheine in Höhe von rd. 0,7 Mrd. €
bis Ende 2026 zu neuen kommerziellen Bedingungen inkl. Sicherheiten zu prolongieren und so die Durchfinanzierung für die kommenden Jahre sicherzustellen.
Als Folge der Umsetzung der Kapitalmaßnahmen wird die LEONI 
AG neue Liquidität aus der Kapitalerhöhung in Höhe von 150 Mio. € 
erhalten und von Finanzverbindlichkeiten in Höhe eines Gesamtbetrages von 708 Mio. € entlastet. Ein Teil der finanzierenden 
Banken gewährt für die Umsetzung des Konzepts eine Brückenfinanzierung in Höhe von bis zu 60 Mio. €, die aus den durch die 
Barkapitalerhöhung zufließenden Mitteln zurückzuzahlen ist.
Die LEONI AG hat mit der Umsetzung des Restrukturierungsplans unter Anwendung des Unternehmensstabilisierungs- und 
restrukturierungsgesetzes bereits begonnen und am 31. März 
2023 beim Amtsgericht Nürnberg – Restrukturierungsgericht 
– das Restrukturierungsvorhaben angezeigt. Die Vorlage des 
Restrukturierungsplans erfolgte am 8. Mai 2023. Darauf aufbauend 
fand am 31. Mai 2023 der Erörterungs- und Abstimmungstermin 
statt. In diesem Zusammenhang wurde dem Restrukturierungsplan mit der erforderlichen Mehrheit von jeweils mindestens 
75 Prozent innerhalb von zwei der insgesamt drei Gruppen von 
Planbetroffenen zugestimmt. Aus diesem Grund sieht der Vorstand gute und deutlich überwiegend wahrscheinliche Aussichten, dass auf Antrag der Gesellschaft die gerichtliche 
Bestätigung des Restrukturierungsplans (§§ 60ff. StaRUG) und 
mangels hinreichender Erfolgsaussichten von etwaigen Rechtsmitteln (§§ 64, 66 StaRUG) auch der Eintritt der Rechtskraft des 
Restrukturierungsplans erfolgen wird. Im Übrigen liegen nach 
Kenntnis der Gesellschaft keine Anhaltspunkte vor, wonach in 
der Folge nicht auch alle weiteren Schritte zur Umsetzung der 
Restrukturierungstransaktion vollzogen werden können.
Gleichwohl steht die Umsetzung des Restrukturierungsplans im 
Wege des StaRUG-Verfahrens unter dem Vorbehalt der fusionskontrollrechtlichen Freigabe, weiterer üblicher Vorbehalte (z. B. 
die Eintragungen der Kapitalmaßnahmen ins Handelsregister), der 
rechtskräftigen Bestätigung des Restrukturierungsplans, dem 
Vorliegen der Volldokumentation der erforderlichen Vertragswerke sowie dem Vollzug der Barkapitalerhöhung. Darüber hinaus 
bestehen Anfechtungsrisiken aus dem rechtskräftig bestätigten 
Restrukturierungsplan und den Rechtshandlungen, die im Vollzug 
des Restrukturierungsplans erfolgen (siehe Details hierzu unter
Textziffer Grundlagen).
Ebenfalls am 03. April 2023 gab der Aufsichtsrat bekannt, dass 
der aktuelle Aufsichtsratsvorsitzende der LEONI AG, Herr Klaus 
Rinnerberger, nach Erteilung der fusionskontrollrechtlichen Freigabe künftig Vorstandsvorsitzender (CEO) der LEONI AG werden 
soll. Herr Hans-Joachim Ziems (CRO) wird bis zum Amtsantritt von 
Herrn Klaus Rinnerberger die Funktion des Vorstandssprechers 
übernehmen.
Am gleichen Tag erfolgte das Closing zum Verkauf der j-fiber 
GmbH, die dem Wire & Cable Solutions Segment zugeordnet ist. 
Eine bindende Vereinbarung über den Verkauf wurde bereits im Mai 
2022 unterzeichnet. 
Am 12. April 2023 teilte die LEONI AG mit, dass die laufende Aufstellung des Jahresabschlusses 2022 ergeben hat, dass für das 
Geschäftsjahr 2022 aufgrund von erheblichen Wertminderungen 
in jedem Fall ein Verlust eingetreten ist, der das Grundkapital aufzehrt. Das Unternehmen ging von Wertminderungen im hohen 
dreistelligen Millionen-Euro-Bereich aus, die genauen Beträge 
standen zu diesem Zeitpunkt noch nicht fest. Der Vorstand der 
LEONI AG hat daher, wie bereits mit Mitteilung vom 29. März 2023 
angekündigt, gemäß seiner Verpflichtung nach § 92 Aktiengesetz kurzfristig eine außerordentliche Hauptversammlung einberufen, die am 2. Juni 2023 stattfand. In dieser hat der Vorstand 


