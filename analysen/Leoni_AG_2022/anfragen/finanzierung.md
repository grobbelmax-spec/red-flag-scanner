# Anfrage: finanzierung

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

Antworte ausschließlich mit JSON nach diesem Schema und speichere es als `antworten/finanzierung.json`:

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
Kategorie: Finanzierung und Covenants

Prüfpunkte:
- Gibt es Kreditbedingungen (Covenants), die knapp eingehalten, gebrochen oder per Waiver ausgesetzt wurden?
- Werden in den nächsten 24 Monaten große Finanzierungen fällig, deren Refinanzierung unklar ist?
- Ist die Verschuldung (z. B. Nettoverschuldung/EBITDA) hoch oder stark gestiegen?

Relevante Seiten aus dem Geschäftsbericht:

=== Seite 55 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Wirtschaftsbericht
Refinanzierungskonzept
Anfang Dezember 2022 wurden alle Kreditverträge (RCF I, II, III sowie
Schuldscheindarlehen), deren Fälligkeiten zwischen 31. Dezember
2022 und 31. Dezember 2025 lagen, einheitlich auf den 31. Dezember 2025 prolongiert. Die bereits unterzeichneten Verträge standen unter der aufschiebenden Bedingung der vereinbarten Veräußerung der Business Group Automotive Cable Solutions (BG AM) 
und der damit verbundenen Rückführung der Finanzverbindlichkeiten der LEONI-Gruppe im Volumen von 442 Mio. €. Kurz vor dem 
geplanten Abschluss des Verkaufs der BG AM verweigerte der 
Käufer am 13. Dezember 2022 überraschend das Closing. Infolge 
der Nichterfüllung des Kaufvertrags durch den Käufer konnte die 
bereits vertraglich fixierte und vollständig dokumentierte Prolongation der Kreditverträge nicht umgesetzt werden. Die Konsortialbanken haben in diesem Zusammenhang die zum 31. Dezember 
2022 sowie 5. Juni 2023 fälligen Kreditlinien vorübergehend bis 
ursprünglich Mitte 2023 prolongiert (zuletzt prolongiert bis
31. August 2023). LEONI nahm daher umgehend Gespräche über 
geeignete Anpassungen des Refinanzierungskonzepts auf. 
Ende März 2023 vereinbarten sämtliche Konsortialgeber, wesentliche Schuldscheingläubiger und Stefan Pierer als strategischer 
Investor unter Beteiligung der LEONI AG einen Restrukturierungsplan unter Anwendung des Unternehmensstabilisierungs- und 
restrukturierungsgesetzes (StaRUG). Die Umsetzung des Restrukturierungsplans steht unter dem Vorbehalt der fusionskontrollrechtlichen Freigabe, weiterer üblicher Vorbehalte (z. B.
die Eintragungen der Kapitalmaßnahmen ins Handelsregister) 
sowie der allgemeinen Rechtsrisiken im Zusammenhang mit dem 
eingeleiteten StaRUG-Verfahren. Am 31. Mai 2023 fand der Erörterungs- und Abstimmungstermin statt. In diesem Zusammenhang 
wurde dem Restrukturierungsplan mit der erforderlichen Mehrheit von jeweils mind. 75 Prozent innerhalb von zwei der insgesamt 
drei Gruppen von Planbetroffenen zugestimmt. Für Details sowie 
Erläuterungen zu bestehenden Unsicherheiten im Zusammenhang 
mit der Umsetzung des Restrukturierungsplans wird auf den
Risiko- und Chancenbericht verwiesen.
Finanzielle Situation und Nettofinanzschulden
Der LEONI-Konzern verfügte Ende 2022 über Kreditzusagen in Höhe 
von insgesamt 1.228 Mio. € (Vorjahr: 1.332 Mio. €). Die Kreditlinien 
verringerten sich im Wesentlichen durch den Verkauf der BG IN 
sowie durch eine Tilgung des RCF III. Bei den bestehenden Kreditzusagen handelt es sich im Wesentlichen um eine Betriebsmittelkreditlinie von 324 Mio. € (RCF III) und fest zugesagte bilaterale 
Kreditlinien von 150 Mio. € (RCF II), sowie ein syndiziertes Darlehen 
von 750 Mio. € (RCF I), deren Laufzeit jeweils bis ursprünglich Mitte 
2023 verlängert wurde (zuletzt prolongiert bis 31. August 2023). 
Bis zur Rückzahlung von RCF II und RCF III hat sich LEONI verpflichtet, keine Dividende auszuschütten. Des Weiteren bestehen 
verschiedene, in den Jahren 2023 bis 2028 fällige Schuldscheindarlehen mit einem Gesamtvolumen von 343 Mio. €. Informationen 
hinsichtlich Risiken im Zusammenhang mit der Refinanzierung und 
Liquidität sowie zu weiteren Verhaltenspflichten (sog. Undertakings und Covenants) enthält der Abschnitt Liquiditäts- und 
Finanzierungsrisiken im   Risiko- und Chancenbericht.
Die frei verfügbare Liquidität1  des LEONI-Konzerns lag Ende 2022 
bei 368 Mio. € (Vorjahr: 412 Mio. €), davon 211 Mio. € Barmittel
Finanzierungsbedarf eine wichtige Ergänzung zu anderen Instrumenten der Liquiditätssteuerung dar.
Maßnahmen zur weiteren Stabilisierung der Finanzlage
2022 hat LEONI verschiedene Maßnahmen zur Stabilisierung 
der Finanzlage ergriffen. Im Wesentlichen umfasste das, wie im 
ursprünglichen Restrukturierungskonzept vorgesehen, die planmäßige Veräußerung von Teilbereichen der Wire & Cable Solutions 
Division, wodurch dem Konzern insgesamt mehr als 300 Mio. € 
liquide Mittel zugeflossen sind. Davon entfiel der überwiegende 
Anteil auf den Verkauf wesentlicher Bestandteile des in der Business Group Industrial Solutions (BG IN) gebündelten Industriegeschäfts. Damit wurden Teile der fest zugesagten bilateralen 
Kreditlinien (Revolving Credit Facility/ RCF II) in Höhe von 81 Mio. € 
zurückbezahlt. Die Veräußerung der Fiber Optics-Gesellschaften 
führte zu einem positiven Cashflow, der es ermöglicht hat, die 
bestehende Betriebsmittelkreditlinie (RCF III) um 6 Mio. € und den 
RCF II um 3 Mio. US$ zurückzuführen. Zudem wurden im Berichtsjahr 
fällig gewordene Schuldscheindarlehen i. H. v. 54 Mio. € zurückgeführt.
Neben diesen bereits abgeschlossenen Transaktionen wurde 
im Mai ein Kaufvertrag für die Automobilkabelsparte (BG AM) 
geschlossen. Der Vollzug des Kaufvertrags wurde jedoch durch 
den Käufer überraschend verweigert, trotz des nach unserer Auffassung Vorliegens aller vertraglich vereinbarten Bedingungen. 
Rechtliche Schritte wurden von LEONI geprüft und ein Rechtsverfahren eingeleitet. Die Konsequenzen für die Umsetzung der 
geplanten Refinanzierung sind unter dem nachfolgenden Punkt 
Refinanzierungskonzept näher beschrieben. 1 Inklusive in „Zur Veräußerung gehaltene Vermögenswerte/Verbindlichkeiten“ enthaltener Positionen



=== Seite 59 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Wirtschaftsbericht
3.7. Die LEONI AG (HGB)
Der Einzelabschluss der LEONI AG wird nach den Vorschriften des 
Handelsgesetzbuches und des Aktiengesetzes aufgestellt.
Die LEONI AG agiert als Konzernholding mit dem Fokus auf Finanzierungs- sowie Governance- und Kapitalmarktaufgaben. Andere 
Funktionen wurden auf die Divisionen übertragen. Die Struktur der 
beiden Divisionen orientiert sich an den jeweiligen Kundengruppen 
bzw. Märkten und ist in Business Groups und Business Units unterteilt. Dabei hält die LEONI AG die Beteiligungen an den operativen 
Einheiten der Wire & Cable Solutions (WCS) und der Wiring Systems 
Division (WSD) sowie an der LEONI Industry Holding GmbH. 
Aufgrund ihrer Funktion als Holding-Gesellschaft wird die 
Geschäftslage und Entwicklung der LEONI AG durch die Ergebnisbeiträge der Teilkonzerne Wire & Cable Solutions und Wiring Systems bestimmt. Deshalb wird kein bedeutsamer finanzieller 
Leistungsindikator für die LEONI AG definiert. Die Geschäftsentwicklung der LEONI AG unterliegt im Wesentlichen den gleichen 
Risiken und Chancen wie die des LEONI-Konzerns ( Risiko- und 
Chancenbericht). Risiken für die LEONI AG resultieren weiterhin 
im Wesentlichen aus der Werthaltigkeit von Finanzanlagen und 
Finanzinstrumenten. Die Entwicklung des Konzerns hat durch die 
bestehenden Ergebnisabführungsverträge einen erheblichen Einfluss auf die Ertragslage der LEONI AG. 
Die anvisierte Refinanzierung konnte nicht wie geplant umgesetzt 
werden, nachdem der Vollzug des Verkaufs der Business Group 
Automotive Cable Solutions im Dezember 2022 seitens des Käufers überraschend verweigert wurde. Die zum Bewertungsstichtag unsichere Finanzierungssituation führte unter anderem zu 
einer eingeschränkten Vergabefähigkeit für neue Aufträge seitens der Kunden sowie weiteren operativen Risiken im Hinblick 
auf die Durchführung von Restrukturierungsmaßnahmen, mit 
entsprechenden Auswirkungen auf die mittel- bis langfristigen 
Geschäftsaussichten. Damit sich diese geänderten Rahmenbedingungen und die erhöhten Unsicherheitsfaktoren in der für 
die Durchführung des Werthaltigkeitstests verwendeten Planung widerspiegeln, wurde die vom Aufsichtsrat genehmigte 
Mittelfristplanung um ergänzende Planungsannahmen aus dem 
in Anlehnung an IDW S6 erstellten Sanierungsgutachten des 
externen Sanierungsgutachters ergänzt. Die Werthaltigkeitsprüfung auf Basis der Wertverhältnisse vor Refinanzierung, das 
heißt unter Berücksichtigung der Risiken einer eingeschränkten 
Vergabefähigkeit für neue Kundenaufträge sowie weiterer operativer Risiken auf Grund der unsicheren Finanzierungssituation, 
erforderte zum 31. Dezember 2022 Wertminderungen auf Finanzanlagen, immaterielle Vermögenswerte sowie Forderungen gegen 
verbundene Unternehmen. Ende März 2023 vereinbarten sämtliche 
Konsortialgeber, wesentliche Schuldscheingläubiger und Stefan 
Pierer als strategischer Investor unter Beteiligung der LEONI AG 
einen Restrukturierungsplan, welcher das Unternehmen wesentlich entschulden und mit frischer Liquidität ausstatten soll. Für 
Details sowie Erläuterungen zu bestehenden Unsicherheiten im 
Zusammenhang mit der Umsetzung des Restrukturierungsplans 
wird auf den Risiko- und Chancenbericht verwiesen.
Der Vorstand plante für das Geschäftsjahr 2022 unter Berücksichtigung von Ergebnisübernahmen mit einem im Vergleich zum 
umfassendes Refinanzierungskonzept ausverhandelt und unterschrieben; dieses konnte aber nicht umgesetzt werden, da der 
Verkauf der BG AM – ein zentrales Element des Konzepts – wegen 
der Weigerung des Käufers, den Kaufvertrag zu vollziehen, scheiterte. Zum Jahresende 2022 fällig werdende Kreditlinien wurden 
zunächst bis ursprünglich Mitte 2023 verlängert (zuletzt prolongiert bis 31. August 2023). 
Ende März 2023 vereinbarten sämtliche Konsortialgeber, wesentliche Schuldscheingläubiger und Stefan Pierer als strategischer Investor unter Beteiligung der LEONI AG einen Restrukturierungsplan 
unter Anwendung des Unternehmensstabilisierungs- und restrukturierungsgesetzes (StaRUG). Die Umsetzung des Restrukturierungsplans steht unter dem Vorbehalt der fusionskontrollrechtlichen Freigabe, weiterer üblicher Vorbehalte (z. B. die Eintragungen 
der Kapitalmaßnahmen ins Handelsregister) sowie der allgemeinen 
Rechtsrisiken im Zusammenhang mit dem eingeleiteten StaRUGVerfahren. Am 31. Mai 2023 fand der Erörterungs- und Abstimmungstermin statt. In diesem Zusammenhang wurde dem Restrukturierungsplan mit der erforderlichen Mehrheit von jeweils mind.
75 Prozent innerhalb von zwei der insgesamt drei Gruppen von 
Planbetroffenen zugestimmt. Für Details sowie Erläuterungen zu 
bestehenden Unsicherheiten im Zusammenhang mit der Umsetzung des Restrukturierungsplans wird auf den Risiko- und Chancenbericht verwiesen.



=== Seite 99 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
Bis zur Umsetzung des neuen Finanzierungskonzepts einschließlich der Verlängerung der Fälligkeiten der RCF-Kreditlinien und der 
Schuldscheindarlehen bis Ende 2026, der Entschuldung der LEONI 
und der Kapitalherabsetzung mit anschließender Kapitalerhöhung 
von 150 Mio. € inklusive der Prozessabsicherung für das StaRUGVerfahren sowie der kartellrechtlichen Anmeldung besteht ein 
bestandsgefährdendes Finanzierungsrisiko und ein damit einhergehendes bestandsgefährdendes Liquiditätsrisiko für die Fähigkeit von LEONI zur Fortführung der Unternehmenstätigkeit gemäß 
§ 322 Abs. 2 Satz 3 HGB.
Der Vorstand hält es aufgrund seiner Prüfungen für überwiegend 
wahrscheinlich, dass unter der Berücksichtigung der überwiegenden Erfolgswahrscheinlichkeit des plangerechten Ablaufs des 
StaRUG-Prozesses sowie der weiteren im Sanierungsplan berücksichtigten mitigierenden Maßnahmen die positive Fortführungsprognose, trotz der bestandsgefährdenden Finanzierungs- und 
Liquiditätsrisiken angemessen ist. Der Vorstand kommt ebenfalls 
zu einer positiven Fortbestehungsprognose für die LEONI AG.
Darüber hinaus besteht im Zusammenhang mit den 2020 abgeschlossenen und im Dezember 2022 bis 31. August 2023 prolongierten Kreditverträgen (Bridge Agreement und Lock-Up Agreement) 
das Risiko, dass in den Vereinbarungen enthaltene Verhaltenspflichten nicht eingehalten werden und dadurch Strafzahlungen 
entstehen oder die Verträge vor Laufzeitende gekündigt werden. Die RCF Kreditverträge sowie das Bridge Agreement bzw. 
Lock-Up Agreement beinhalten bestimmte Verhaltenspflichten 
(sog. Undertakings und z. T. Financial Covenants) für die Darlehensnehmer und die verpflichteten Unternehmen. Diese Verhaltenspflichten umfassen im Wesentlichen eine Verpflichtung 
zur Einhaltung einer bestimmten Mindestliquidität auf Gruppenebene, bestimmte Informations- und Mitteilungspflichten sowie 
die regelmäßige Übermittlung von Finanzinformationen an die 
Darlehensgeber, Beschränkungen bei der Veräußerung von Vermögenswerten und Verpflichtungen zur Leistung von Pflichtsondertilgungen bei Durchführung bestimmter (Veräußerungs-) 
Maßnahmen. Zur Absicherung der Durchfinanzierung hat sich 
LEONI unter anderem verpflichtet, bis zur Rückzahlung der 
umstrukturierten Kreditlinien keine Dividende auszuschütten. Alle 
Verhaltenspflichten der RCF Verträge wurden im Berichtsjahr 
erfüllt, und auch für 2023 werden aus heutiger Sicht keine Risiken 
der Nichteinhaltung der Covenants gesehen bzw. die Einhaltung 
der Covenants durch entsprechende Maßnahmen sichergestellt.
Risiken aus Forderungsausfällen – Der Ausfall des Forderungsbestands eines großen Kunden stellt ein Risiko dar. Zur Vorsorge 
werden alle Kunden, die mit dem LEONI-Konzern Geschäfte auf 
Kreditbasis abschließen möchten, einer Bonitätsprüfung unterzogen. Die regelmäßige Analyse des Forderungsbestands und 
der Forderungsstruktur ermöglicht eine laufende Überwachung 
des Risikos. Als weiteres Instrument zur Reduzierung des Ausfallrisikos dient das Factoring, welches als True Sale Factoring für ausgewählte Kunden erfolgt. Im Übrigen haben einzelne 
Gesellschaften unter dem Aspekt der Abwägung von Risiko und 
Wirtschaftlichkeit eine Warenkreditversicherung zum Schutz 
vor Forderungsausfällen abgeschlossen. Sowohl beim Factoring 
als auch bei der Warenkreditversicherung für eigene Forderungen hat sich im Berichtsjahr gezeigt, dass die Warenkreditversicherer weiterhin vor dem Hintergrund der sich abkühlenden 
Konjunktur bedingt durch die Folgen des Ukraine-Kriegs und 
der sich abmildernden Folgen von Covid-19 und dem dadurch 
erhöhten Risiko von Unternehmensinsolvenzen und Zahlungsausfällen zurückhaltend bei der Gewährung von Kreditlinien sind. 
Dadurch steigt einerseits das Risiko, dass die Forderungen nicht 
im geplanten Umfang an die Factoring-Partner verkauft werden 
können, und andererseits das Risiko von Ausfällen von eigenen 
Kundenforderungen, die nicht versichert werden konnten. Beides könnte negative Auswirkungen auf das Konzernergebnis und 
die Liquidität haben. Wesentliche Auswirkungen daraus auf die 
Möglichkeit von LEONI, Forderungen zu verkaufen oder zu versichern, haben sich bislang nicht ergeben. 
Risiken aus Wertberichtigungen – Auf Grundlage der IFRS-Bilanzierungsregeln führt LEONI regelmäßig Asset- und Goodwill-Impairmenttests durch. Eine Erhöhung des Abzinsungsfaktors und/oder 
eine Verschlechterung der Ertragsaussichten unter anderem aufgrund von möglichen Preiserhöhungen bei Rohmaterial-, Logistikund sonstigen Kosten, insbesondere durch den Ukraine-Krieg und 
die Nachwirkungen der sich abmildernden Folgen von Covid-19 
bedingt, die nicht an den Kunden weitergegeben werden können, 
lassen das Abwertungsrisiko steigen. Im Geschäftsjahr ergaben 
die Impairmenttests einen Wertberichtigungsbedarf, der entsprechend erfasst wurde. Zudem wurden die Geschäftsplanungen 
für Projekte und Gesellschaften intensiv geprüft. Durch die 
erfassten Wertminderungen, die risikomitigierenden Maßnahmen 
sowie durch die erfolgten WCS-(Teil )Verkäufe hat sich das Risiko 
von Wertberichtigungen sowohl hinsichtlich Schadenspotenzial 
als auch bezüglich der Eintrittswahrscheinlichkeit im Risikobetrachtungszeitraum vermindert.



=== Seite 112 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Ergänzende Angaben und Erläuterungen gemäß § 289A und § 315 HBG
10 Prozent des Grundkapitals entfällt; maßgeblich ist dabei das 
niedrigste bestehende Grundkapital der Gesellschaft zu den 
drei folgenden Zeitpunkten: zum 24. Mai 2022, zum Zeitpunkt 
des Wirksamwerdens dieser Ermächtigung oder zum Zeitpunkt 
der Ausübung dieser Ermächtigung. Auf diese Begrenzung ist die 
Veräußerung eigener Aktien anzurechnen, sofern sie während 
der Laufzeit dieser Ermächtigung unter Ausschluss des Bezugsrechts entsprechend § 186 Abs. 3 Satz 4 AktG erfolgt. Ferner 
sind auf diese Begrenzung diejenigen Aktien anzurechnen, die 
während der Laufzeit dieser Ermächtigung aus genehmigtem 
Kapital unter Ausschluss des Bezugsrechts gemäß § 186 Abs. 3 
S. 4 AktG ausgegeben werden.
Die Summe (i) der Aktien, die unter Schuldverschreibungen auszugeben sind, welche nach dieser Ermächtigung unter Ausschluss 
des Bezugsrechts ausgegeben werden, und (ii) der Aktien, die 
während der Laufzeit dieser Ermächtigung aus genehmigtem Kapital unter Ausschluss des Bezugsrechts ausgegeben werden, darf 
einen anteiligen Betrag des Grundkapitals von 3.266.900,00 € (dies 
entspricht zum Zeitpunkt der Ermächtigung 10 Prozent des Grundkapitals in Höhe von 32.669.000,00 €) nicht übersteigen.
Das Grundkapital der Gesellschaft wurde um bis zu 16.334.500,00 €,
eingeteilt in bis zu 16.334.500 auf den Namen lautende Aktien 
(Stückaktien), bedingt erhöht (Bedingtes Kapital 2022). Die bedingte Kapitalerhöhung wird nur insoweit durchgeführt, wie die
Inhaber von Options- und/oder Wandlungsrechten bzw. die zur
Optionsausübung oder Wandlung Verpflichteten aus Optionsoder Wandelanleihen, Genussrechten und/oder Gewinnschuldverschreibungen (bzw. Kombinationen dieser Instrumente), die von 
der Gesellschaft oder einem Konzernunternehmen der Gesellschaft im Sinne von § 18 AktG, an dem die Gesellschaft unmittelbar oder mittelbar zu mindestens 90 Prozent der Stimmen und 
des Kapitals beteiligt ist, aufgrund der von der Hauptversammlung 
vom 24. Mai 2022 beschlossenen Ermächtigung ausgegeben werden, von ihren Options- bzw. Wandlungsrechten Gebrauch machen 
oder, soweit sie zur Optionsausübung bzw. Wandlung verpflichtet 
sind, ihre Verpflichtung zur Optionsausübung bzw. Wandlung erfüllen oder soweit die Gesellschaft ihr Recht unter solchen Instrumenten wahrnimmt, ganz oder teilweise anstelle der Zahlung des 
fälligen Geldbetrags Aktien der Gesellschaft zu gewähren, jeweils 
soweit nicht andere Erfüllungsformen eingesetzt werden. Die Ausgabe der neuen Aktien erfolgt zu dem nach Maßgabe des vorstehend bezeichneten Ermächtigungsbeschlusses jeweils zu bestimmenden Options- bzw. Wandlungspreis. 
Die neuen Aktien nehmen vom Beginn des Geschäftsjahres ihrer 
Ausgabe an am Gewinn teil. Soweit gesetzlich zulässig kann der 
Vorstand abweichend hiervon mit Zustimmung des Aufsichtsrats 
festlegen, dass die neuen Aktien vom Beginn des Geschäftsjahres 
an, für das im Zeitpunkt der Ausübung des Options- bzw. Wandlungsrechts oder der Erfüllung der Options- oder Wandlungspflicht 
noch kein Beschluss der Hauptversammlung über die Verwendung 
des Bilanzgewinns gefasst worden ist, am Gewinn teilnehmen. 
Der Vorstand ist ermächtigt, mit Zustimmung des Aufsichtsrats 
die weiteren Einzelheiten der Durchführung der bedingten Kapitalerhöhung festzusetzen.
Zum 31. Dezember 2022 hatte die LEONI AG von der Möglichkeit, 
Schuldverschreibungen im Rahmen dieser Ermächtigung zu begeben, keinen Gebrauch gemacht.
Wesentliche Vereinbarungen der Gesellschaft, die unter der Bedingung eines Kontrollwechsels infolge eines Übernahmeangebots 
stehen: Im Falle eines Kontrollwechsels im Zuge eines Übernahmeangebots kann das im Jahr 2015 platzierte Schuldscheindarlehen, 
das zum 31. Dezember 2022 in Höhe von insgesamt 12 Mio. € im 
Bestand ist, gekündigt werden. Die Darlehensgeber unter den im 
Jahr 2018 platzierten Schuldscheindarlehen in Höhe von insgesamt 
331 Mio. € können im Falle eines Kontrollwechsels die Rückzahlung 
ihres jeweiligen Anteils an dem Darlehen innerhalb von zehn Tagen 
nach Mitteilung durch den Darlehensgeber geltend machen bzw. 
auf Verlangen der Gesellschaft, allerdings erst innerhalb von zehn 
Tagen nach Ablauf einer Verhandlungsfrist von bis zu 60 Tagen. 
Gemäß dem Zustimmungsantrag der Gesellschaft vom 26. Januar 2023, der eine Zustimmung der Schuldscheindarlehensgläubiger 
erfahren hat, können die zustimmenden Schuldscheindarlehensgläubiger während der Brückenphase bis ursprünglich Mitte 2023 
(zuletzt prolongiert bis 31. August 2023) keine Kündigungsrechte 
unter den 2015 bzw. 2018 platzierten Schuldscheindarlehen geltend 
machen, solange die Zustimmungserklärung nicht ihrerseits gekündigt wurde, wobei ein Kontrollwechsel keinen Kündigungsgrund 
unter der Zustimmungserklärung darstellt.
Unter dem Konsortialkreditvertrag aus dem Jahr 2018 über eine 
revolvierende Kreditfazilität in Höhe von insgesamt 750 Mio. € (zuletzt geändert durch die Brückenvereinbarung vom 30. Dezember 
2022, wonach u. a. die Endfälligkeit auf ursprünglich Mitte 2023 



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



=== Seite 181 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Zinsrisiken
In Abhängigkeit von der erwarteten Zinsentwicklung setzt der 
LEONI-Konzern Instrumente zur Absicherung des Zinsänderungsrisikos („Cashflow Hedge“) ein.
Das Ausmaß des Zinsrisikos des LEONI-Konzerns aus Kreditaufnahmen ergibt sich sowohl aus variabel verzinslichen Schuldscheindarlehen als auch aus festverzinslichen Schuldscheindarlehen.
Für die im November 2018 aufgenommenen variabel verzinslichen 
Schuldscheindarlehen in Höhe von insgesamt 182.000 T€ wurden 
ebenso in gleicher Höhe und mit gleicher Laufzeit Zinsswaps zur 
Absicherung des Zinsänderungsrisikos abgeschlossen. Aus diesen 
Zinsswaps erhält die LEONI AG eine variable Verzinsung in Höhe des 
6-Monats-EURIBORs und zahlt einen festen Betrag. Die Zinsswaps 
sichern die zukünftigen Zinszahlungen der variablen Schuldscheindarlehen ab und weisen eine Restlaufzeit von höchstens fünf Jahren und zehn Monaten auf.
Zwischen den Grund- und Sicherungsgeschäften besteht eine 
wirtschaftliche Beziehung, da die Konditionen der Zinsswaps denjenigen der variabel verzinslichen Darlehen entsprechen. Dies gilt 
für den Nominalbetrag, die Laufzeit, die Zahlungs- und die Zinsanpassungstermine. Das zugrundeliegende Risiko der Zinsswaps ist 
mit dem der abgesicherten Risikokomponenten identisch. Daher 
wurde für die Sicherungsbeziehung ein Absicherungsverhältnis von 
1:1 festgelegt. 
Die Nominalvolumina und die durchschnittlichen Sicherungskurse dieser Zinsswaps, welche die Voraussetzungen des Hedge 
Accountings erfüllten, stellten sich im Detail am Bilanzstichtag für 
die Zinssicherungskontrakte (Passiva) wie folgt dar:
T€
Nominalwert
Durchschnittlicher
Sicherungskurs auf Basis 
des aktuellen Fixing in % 
Restlaufzeit
bis 2 Jahre
Restlauflaufzeit
2 Jahre bis 6 Jahre
Restlauflaufzeit
6 Jahre bis 10 Jahre Summe
Zinsswap
2022 2021 2022 2021 2022 2021 2022 2021 2022 2021
174.000 87.000 8.000 95.000 0 0 182.000 182.000 0,5161 0,5161
Die Sicherungsinstrumente, die LEONI in Sicherungsbeziehungen 
designiert hat, hatten folgende Auswirkungen auf die Bilanz:
T€ Nominalwert Buchwert 
Wertänderung
zur Ermittlung
 der Ineffektivität
Zinsswap
2022 2021 2022 2021 2022 2021
182.000 182.000 7.644 -1.866 9.227 1.607
Die gesicherten Grundgeschäfte hatten folgende Auswirkungen
auf die Bilanz:
T€
Wertänderung zur Ermittlung der IneffektivitätCashflow Hedge
Rücklage 
2022 2021 2022 2021
Absicherung der variablen Verzinsung 
des Schuldscheindarlehens 9.227 1.607 7.482 -1.745
Die Sicherungsbeziehungen hatten folgende Auswirkungen auf die 
GuV und das sonstige Ergebnis (OCI):
T€ Im OCI erfasster Gewinn oder Verlust aus Hedging
2022 2021
Absicherung der variablen Verzinsung 
des Schuldscheindarlehens 9.227 1.607 
Die Erhöhung des Marktwerts von insgesamt 9.227 T€ (Vorjahr: 
Erhöhung 1.607 T€) wurde im OCI erfasst. Es ergaben sich weder 
Unwirksamkeiten noch Umgliederungen in die GuV. 



=== Seite 191 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Bestätigungsvermerk des unabhängigen Abschlussprüfers
handelsrechtlichen und berufsrechtlichen Vorschriften und haben 
unsere sonstigen deutschen Berufspflichten in Übereinstimmung 
mit diesen Anforderungen erfüllt. Darüber hinaus erklären wir 
gemäß Artikel 10 Abs. 2 Buchst. f) EU-APrVO, dass wir keine verbotenen Nichtprüfungsleistungen nach Artikel 5 Abs. 1 EU‑APrVO 
erbracht haben. Wir sind der Auffassung, dass die von uns 
erlangten Prüfungsnachweise ausreichend und geeignet sind, um 
als Grundlage für unsere Prüfungsurteile zum Konzernabschluss 
und zum zusammengefassten Lagebericht zu dienen.
Wesentliche Unsicherheit im Zusammenhang mit der Fortführung 
der Unternehmenstätigkeit
Wir weisen auf die Darstellungen im Abschnitt „Grundlagen“ des 
Konzernanhangs sowie im zusammengefassten Lagebericht im 
Kapitel 3.4 „Finanzlage“, Unterkapitel „Maßnahmen zur weiteren 
Stabilisierung der Finanzlage“ und Unterkapitel „Refinanzierungskonzept“, in der Risikoberichterstattung im Kapitel 6.6 „Chancenund Risikolage“, im Unterkapitel „Liquiditäts- und Finanzierungsrisiken“ sowie im Unterkapitel „Beurteilung der Chancen- und 
Risikosituation durch den Vorstand“, hin. In diesen Abschnitten 
beschreiben und erläutern die gesetzlichen Vertreter die den 
Bestand der LEONI AG gefährdenden Risiken, insbesondere das 
noch nicht abgeschlossene Sanierungs- und Refinanzierungskonzept sowie darüber hinaus die Unsicherheiten der zukünftigen 
Geschäfts- und Liquiditätsentwicklung. Zur Sicherstellung 
von Finanzierung und Liquidität ist vor allem die zeitgerechte 
Umsetzung des mit den Konsortialdarlehensgebern, der Mehrheit der Schuldscheindarlehensgläubiger und dem strategischen Investor im März 2023 vereinbarten Sanierungs- und 
Refinanzierungskonzepts im Rahmen des noch laufenden StaRUGVerfahrens notwendig. Die Zustimmung zum Restrukturierungsplan 
wurde im Rahmen des Erörterungs- und Abstimmungstermins am 
31. Mai 2023 durch die Gläubigergruppen erteilt. Die gesetzlichen 
Vertreter gehen davon aus, dass die Umsetzung des Sanierungsund Refinanzierungskonzepts trotz weiterer Voraussetzungen, 
wie fusionskontrollrechtlichen Freigaben, und allgemeiner Rechtsrisiken aus dem StaRUG-Verfahren mit überwiegender Wahrscheinlichkeit gelingen wird. Weitere Unsicherheiten resultieren 
aus schwer vorhersehbaren Risiken in Zusammenhang mit der 
gesamtwirtschaftlichen Entwicklung, unter anderem als Folge 
des Ukraine-Kriegs und der Halbleiterkrise. Im seitens der gesetzlichen Vertreter als unwahrscheinlich eingeschätzten Fall, dass 
sich die im Sanierungsgutachten enthaltenen Maßnahmen nicht 
umsetzen lassen bzw. mehrere Risiken gleichzeitig eintreten, wäre 
der Konzern nicht in der Lage, im gewöhnlichen Geschäftsverlauf seine Vermögenswerte zu realisieren sowie seine Schulden zu 
begleichen. Wie im zusammengefassten Lagebericht dargelegt, 
zeigen diese Ereignisse und Gegebenheiten, dass wesentliche 
Unsicherheiten bestehen, die bedeutsame Zweifel an der Fähigkeit 
des Unternehmens zur Fortführung der Unternehmenstätigkeit 
aufwerfen können und die bestandsgefährdende Risiken im Sinne 
des § 322 Abs. 2 Satz 3 HGB darstellen. 
Gemäß Artikel 10 Abs. 2 Buchst. c) Punkt ii) EU-APrVO fassen wir 
unsere prüferische Reaktion in Bezug auf diese Risiken wie folgt 
zusammen: Im Rahmen unserer Prüfung haben wir uns damit auseinandergesetzt, ob die Aufstellung des Konzernabschlusses 
unter der Prämisse der Fortführung der Unternehmenstätigkeit 
und die Darstellung der Bestandsgefährdung im Konzernabschluss 
sowie die diesbezüglichen Angaben, Darstellungen, Erläuterungen, 
Analysen und Beurteilungen im zusammengefassten Lagebericht 
angemessen sind. Unter Hinzuziehung unserer Spezialisten aus 
dem Bereich Insolvenzrecht haben wir die Stellungnahmen der 
Rechtsberater der LEONI AG im Hinblick auf die Erfolgsaussichten 
der Umsetzung des Sanierungs- und Refinanzierungskonzepts 
gewürdigt. In diesem Zusammenhang haben wir auch das von 
einem externen Sachverständigen der gesetzlichen Vertreter in 
Anlehnung an IDW S 6 erstellten Sanierungsgutachtens aus Mai 
2023 gewürdigt. Darüber hinaus haben wir eine Plausibilitätsbeurteilung der Mehrjahresplanung der gesetzlichen Vertreter vorgenommen und geprüft, ob die getroffenen Annahmen plausibel 
und die geplanten Maßnahmen durchführbar sind. Unter Hinzuziehung unserer Spezialisten aus dem Bereich Valuation haben 
wir die in der Mehrjahresplanung angesetzten Umsatzerlöse mit 
allgemeinen und branchenspezifischen Markterwartungen plausibilisiert. Die Mehrjahresplanung der gesetzlichen Vertreter 
sowie die Maßnahmen und die Umsetzung des Sanierungs- und 
Refinanzierungskonzepts haben wir regelmäßig mit den gesetzlichen Vertretern, dem Aufsichtsrat, den Rechtsberatern und mit 
dem externen Sachverständigen, der das Sanierungsgutachten 
in Anlehnung an IDW S 6 erstellt hat, erörtert. Schließlich haben 
wir die Vollständigkeit und Richtigkeit der Angaben im Konzernabschluss und im zusammengefassten Lagebericht im Zusammenhang mit den bestandsgefährdenden Risiken im Sinne des § 322 
Abs. 2 Satz 3 HGB geprüft.
Unsere Prüfungsurteile zum Konzernabschluss und zum zusammengefassten Lagebericht sind bezüglich dieser Sachverhalte nicht 
modifiziert.


