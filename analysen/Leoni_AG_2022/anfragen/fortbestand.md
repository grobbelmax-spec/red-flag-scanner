# Anfrage: fortbestand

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

Antworte ausschließlich mit JSON nach diesem Schema und speichere es als `antworten/fortbestand.json`:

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
Kategorie: Fortbestand (Going Concern)

Prüfpunkte:
- Gibt es einen Hinweis des Abschlussprüfers auf eine wesentliche Unsicherheit zur Unternehmensfortführung?
- Nennt der Risikobericht bestandsgefährdende Risiken?
- Ist die Finanzierung der nächsten 12 bis 24 Monate gesichert?

Relevante Seiten aus dem Geschäftsbericht:

=== Seite 17 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Bericht des Aufsichtsrats
Deloitte führte erstmalig die Abschlussprüfung für das Geschäftsjahr 2019 durch. Als für die Prüfung verantwortlicher Wirtschaftsprüfer unterzeichnet seit dem Abschluss 2019 Sebastian Kiesewetter. Deloitte hatte, bevor sie der Hauptversammlung durch den 
Aufsichtsrat als Abschlussprüfer vorgeschlagen wurde, gegenüber dem Aufsichtsratsvorsitzenden und dem Prüfungsausschuss 
bestätigt, dass keine Umstände bestehen, die ihre Unabhängigkeit 
als Abschlussprüfer beeinträchtigen oder Zweifel an ihrer Unabhängigkeit begründen könnten. Dabei hat Deloitte auch erklärt, in 
welchem Umfang im vorausgegangenen Geschäftsjahr Leistungen 
außerhalb der Abschlussprüfung für das Unternehmen erbracht 
wurden oder für das folgende Jahr vertraglich vereinbart sind. 
Der Jahresabschluss und der zusammengefasste Lagebericht der 
LEONI AG wurden nach den deutschen handelsrechtlichen Vorschriften aufgestellt. Für die Erstellung des Konzernabschlusses 
kamen die International Financial Reporting Standards (IFRS), 
wie sie in der Europäischen Union anzuwenden sind, sowie die 
ergänzend nach § 315e Abs. 1 des HGB anzuwendenden handelsrechtlichen Vorschriften zum Einsatz. Die Abschlussprüfung 
erfolgte in Übereinstimmung mit § 317 HGB unter Beachtung der 
vom Institut der Wirtschaftsprüfer festgestellten deutschen 
Grundsätze ordnungsmäßiger Abschlussprüfung. Die Prüfer 
bestätigten, dass der zusammengefasste Lagebericht die Situation der LEONI AG und des Konzerns sowie die Chancen und Risiken der künftigen Entwicklung in zutreffender Weise beschreibt. 
Die Prüfung des Risikofrüherkennungssystems im Rahmen der 
Abschlussprüfung ergab, dass der Vorstand die nach § 91 Abs. 
2 AktG geforderten Maßnahmen, insbesondere zur Einrichtung 
eines Überwachungssystems, in geeigneter Weise getroffen hat 
und dass das Überwachungssystem geeignet ist, Entwicklungen, 
die den Fortbestand der Gesellschaft gefährden, frühzeitig zu 
erkennen.
Allen Aufsichtsratsmitgliedern lagen der Jahres- und der Konzernabschluss der LEONI AG und der zusammengefasste Lagebericht 
(einschließlich der nichtfinanziellen Konzernerklärung) und die 
Berichte des Abschlussprüfers rechtzeitig vor. Der Prüfungsausschuss nahm in seiner Sitzung am 6. Juni 2023 eine Vorprüfung 
dieser Unterlagen vor und erstattete dem Aufsichtsrat darüber in 
der ordentlichen Aufsichtsratssitzung vom 12. Juni 2023 Bericht. 
Anschließend diskutierten wir die Abschlüsse und Berichte ausführlich. An beiden Sitzungen nahmen die Vertreter des Abschlussprüfers teil, informierten über das Ergebnis ihrer Prüfungen 
und standen für Fragen zur Verfügung. Vorgestellt wurden insbesondere die Ergebnisse bezüglich der besonders wichtigen 
Prüfungssachverhalte (Key Audit Matters) für die LEONI AG und 
den Konzern für das Geschäftsjahr 2022. Die Key Audit Matters 
für die Prüfung des Konzernabschlusses waren i) die Bewertung 
der Geschäfts- oder Firmenwerte, der Sonstigen immateriellen 
Vermögenswerte und der Sachanlagen sowie ii) der Ansatz und 
die Bewertung der Drohverlustrückstellungen aus belastenden 
Kundenverträgen und für die Prüfung des Jahresabschlusses die 
Bewertung der Anteile an verbundenen Unternehmen, der Ausleihungen an verbundene Unternehmen sowie der Forderungen 
gegen verbundene Unternehmen sowie Markenrechte. Zudem 
wurden die bestandsgefährdenden Risiken und die vom Vorstand 
vorgenommene Einschätzung zur Fähigkeit der LEONI AG bzw. des 
Konzerns zur Fortführung der Unternehmenstätigkeit erörtert. Aus 
der Prüfung haben sich keine Einwendungen ergeben.
Nach dem abschließenden Ergebnis der Prüfung des Jahres- bzw. 
Konzernabschlusses und des zusammengefassten Lageberichts 
der LEONI AG durch den Prüfungsausschuss und den Aufsichtsrat 
ergaben sich keine Einwendungen. 
Der Empfehlung aus dem Prüfungsausschuss folgend stimmte der 
Aufsichtsrat den Ergebnissen der Abschlussprüfung zu. Den vom 
Vorstand aufgestellten Jahresabschluss der LEONI AG und den 
Konzernabschluss für das Jahr 2022 hat der Aufsichtsrat gebilligt. 
Damit ist der Jahresabschluss der LEONI AG festgestellt. 
Im Rahmen seiner Prüfung hat der Aufsichtsrat auch die nichtfinanzielle Konzernerklärung, die gemäß § 315b und § 315c HGB zu 
erstellen war, geprüft und ist zu dem Ergebnis gekommen, dass 
diese den bestehenden Anforderungen genügt und keine Einwendungen zu erheben sind. Eine externe Überprüfung hatte zuvor 
bestätigt, dass keine Sachverhalte bekannt geworden sind, die die 
Prüfer zur Auffassung gelangen lassen, dass die nichtfinanzielle 
Konzernerklärung nicht in allen wesentlichen Belangen in Übereinstimmung mit § 315c HGB aufgestellt worden ist.
Auch wurde der Vergütungsbericht nach § 162 AktG durch den 
Abschlussprüfer geprüft und es wurden ebenfalls keine Einwendungen erhoben. Der Aufsichtsrat hat sich ein Urteil über die 
Ordnungs- und Zweckmäßigkeit des Vergütungsberichts gebildet 
und hat dem Vergütungsbericht zugestimmt. 
Zum Ende des Geschäftsjahres hielt die L1-Beteiligungs GmbH 
(direkt und indirekt) ca. 20% des Grundkapitals der LEONI AG. 
Aus diesem Grund wird für das Geschäftsjahr 2022 durch den 



=== Seite 89 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
6.1. Risikopolitik
Als international ausgerichtetes und tätiges Unternehmen sieht
sich LEONI mit Risiken und Chancen konfrontiert. Durch die systematische Herangehensweise, die sich am sogenannten ThreeLines-of-Defense-Modell (mit den Governance Funktionen Risikomanagement, Internes Kontrollsystem und Compliance Management auf der zweiten Line-of-Defense (Governance) und der 
Überwachungsfunktion Interne Revision auf der dritten Line-ofDefense) orientiert, werden Risiken und Chancen frühzeitig transparent gemacht. Risiken und Chancen sind als mögliche künftige 
Entwicklungen oder Ereignisse, die zu einer negativen bzw. positiven Abweichung von Prognosen bzw. Zielen des Konzerns führen 
können, definiert. Unser Ziel ist es, Risiken stets nur dann bewusst 
einzugehen, wenn damit verbundene Chancen gleichzeitig einen 
angemessenen Beitrag zum Unternehmenswert leisten können. 
6.2. Risikomanagement-System
LEONI verfügt über ein mehrstufiges Risikomanagement-System, 
das durch weitere unterstützende Kontrollsysteme komplettiert 
wird. Die zentrale Überwachung und Koordinierung des Risikomanagement-Prozesses nimmt die Abteilung Risikomanagement 
und Internes Kontrollsystem wahr, die auch die Gesamtrisikolage 
des Konzerns ermittelt und beschreibt. Das RisikomanagementSystem von LEONI basiert auf dem Integrated Framework, das 
vom Committee of Sponsoring Organizations of the Treadway 
Commission (COSO) entwickelt wurde. Die Abteilung Risikomanagement und Internes Kontrollsystem ist in die Konzernfunktion Ethics, Risk & Compliance eingegliedert, die zu Beginn 
des Berichtsjahrs direkt an den Finanzvorstand der LEONI AG 
berichtete; ab dem 1. Februar 2022 ist die Funktion Ethics, Risk & 
Compliance dem Resort des Personalvorstands zugeordnet und 
berichtet direkt an die Personalvorständin der LEONI AG. Darüber 
hinaus sind die dezentralen Business Partner Risk & Opportunity, 
das Controlling und die operativ tätigen Führungskräfte aller relevanten Unternehmensteile sowie das WSD Central Projekt Audit in 
das System eingebunden. Im Geschäftsjahr wurden die Aktivitäten 
zur Verbesserung der Effektivität und Effizienz der Governance, 
Risk und Compliance im Unternehmen erfolgreich vorangetrieben. 
Zu den Verbesserungen zählt unter anderem die regelmäßige Analyse der Risikotragfähigkeit, die erweiterte konzernweite Identifikation von bestandsgefährdenden Entwicklungen sowie deren 
Zusammenwirken mit anderen Risiken und die konsequente Nachverfolgung der notwendigen Maßnahmen zur Sicherung des Fortbestands des Unternehmens. Die Beurteilung, ob eine Bestandsgefährdung hinsichtlich der Vermögens-, Finanz- und Ertragslage 
vorliegt, setzt die Bestimmung der unternehmensweiten Risikotragfähigkeit im Verhältnis zur Gesamtrisikoposition voraus. Mit 
Hilfe einer Risikoaggregation wird die Gesamtrisikoposition von 
LEONI unter Berücksichtigung der relativen Bedeutung von Nettoeinzelrisiken bestimmt. Hierzu findet die Methodik der Monte-Carlo 
Simulation Anwendung. Dabei werden Kombinationseffekte von 
Risiken berücksichtigt, um eine Bestandsgefährdung zu beurteilen. 
Die Parameter für die Risikotragfähigkeits-Analyse sind das PlanEigenkapital sowie die geplante freie Liquidität des Konzerns zum 
jeweiligen Bilanzstichtag des Betrachtungszeitraums von drei Jahren. Die Ergebnisse der Risikotragfähigkeits-Analyse werden regelmäßig durch den Vorstand überwacht. Die Ergebnisse der Risikotragfähigkeits-Analyse haben keinen Anlass für Anpassungen der 
angewandten Parameter gegeben oder zu nicht gegebener Tragfähigkeit geführt. 
Das Risikomanagement ist in die bestehenden Planungs-, Controlling- und Informationssysteme eingebunden und umfasst 
weltweit alle Gesellschaften der LEONI-Gruppe, wobei die Division 
WCS ein selbständiges und dem Risikomanagement der LEONI AG 
zuarbeitendes Risikomanagement-System aufgebaut hat. Neben 
dem Risikofrüherkennungs-System, das sich aus den gesetzlichen Vorgaben ergibt, betreibt das Unternehmen damit ein 
Überwachungssystem für Risiken, das wesentliche Informationen 
aus sämtlichen Managementsystemen zu Chancen und Risiken 
gleichermaßen auswertet und transparent macht. Das Risikofrüherkennungs-System ist Teil des Risikomanagement-Systems. 
6. Risiko- und 
Chancenbericht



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



=== Seite 102 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
rüber hinaus können Handelshemmnisse oder erhöhte Zollkosten 
die Produktionskosten steigern und folglich die Wettbewerbsfähigkeit der Produkte von LEONI beeinträchtigen sowie das operative Ergebnis negativ beeinflussen.
Als globaler Zulieferer der Automobil- und Industriebranche ist 
LEONI erheblichen Risiken ausgesetzt, die mit der Entwicklung der 
Weltwirtschaft und den Rahmenbedingungen eines freien Handels 
zusammenhängen. Aus diesem Grund analysieren wir laufend die 
gesetzlichen Rahmenbedingungen und die sich daraus ergebenden 
Chancen und Risiken für LEONI.
Risiken von Corporate Governance-Verstößen – Grundsätzlich 
besteht das Risiko, dass Organe und/oder Mitarbeiter*innen gegen 
Gesetze, interne Richtlinien oder von LEONI anerkannte Standards 
guter Unternehmensführung verstoßen. 
Risiken und Chancen aus Nachhaltigkeitsentwicklungen – Das 
Thema Nachhaltigkeit nimmt eine führende Stellung für LEONI ein. 
Um wettbewerbsfähig zu bleiben, müssen wir in zunehmendem 
Maße Nachhaltigkeitsstandards erfüllen, wie auch die damit verbundenen gesetzlichen sowie kundenspezifischen Anforderungen 
mit Blick auf Arbeitnehmerbelange, Umweltbelange und die Achtung der Menschenrechte entlang der Wertschöpfungskette.
Klimabezogene Risiken können auch Auswirkungen auf die Werthaltigkeit der Vermögenswerte des Konzerns haben. Dazu gehören insbesondere Naturkatastrophen und in deren Folge z. B. Beschädigungen von Produktionsanlagen und -material. Diesen Risiken begegnet 
LEONI durch den Abschluss von entsprechenden Versicherungen.
Weitere Informationen zur Nachhaltigkeitsentwicklung enthält das 
Kapitel   Nichtfinanzielle Konzernerklärung.
Beurteilung der Chancen- und Risikosituation durch den Vorstand
Wie oben beschrieben bestehen bestandsgefährdende Liquiditäts- und Finanzierungsrisiken. Demnach können negative Planabweichungen insbesondere durch weitere unvorhergesehene 
Entwicklungen im Zusammenhang mit der Bewältigung der 
wirtschaftlichen Auswirkungen aus dem Ukraine-Krieg, der 
sich abmildernden Folgen von Covid-19, der Halbleiterkrise, der 
gestiegenen Rohstoff-, Energie-, Transport- und Personalkosten sowie der eingeschränkten Vergabefähigkeit bei den 
OEMs aufgrund einer zeitlich verzögerten Umsetzung des 
Restrukturierungsplans zu einem Liquiditätsrisiko für die Fähigkeit 
von LEONI zur Fortführung der Unternehmenstätigkeit führen.
Daneben hat die LEONI AG mit der Umsetzung des 
Restrukturierungsplans unter Anwendung des Unternehmensstabilisierungs- und restrukturierungsgesetzes (StaRUG) bereits 
begonnen. Bis zur Umsetzung des neuen Finanzierungskonzepts 
einschließlich der Verlängerung der Fälligkeiten der RCF-Kreditlinien 
und der Schuldscheindarlehen bis Ende 2026, der Entschuldung der 
LEONI und der Kapitalherabsetzung mit anschließender Kapitalerhöhung von 150 Mio. € inklusive der Prozessabsicherung für 
das StaRUG-Verfahren sowie der kartellrechtlichen Anmeldung 
besteht ein bestandsgefährdendes Finanzierungsrisiko und ein 
damit einhergehendes bestandsgefährdendes Liquiditätsrisiko für 
die Fähigkeit von LEONI zur Fortführung der Unternehmenstätigkeit gemäß § 322 Abs. 2 Satz 3 HGB.
Das nächstwesentliche Risiko für den Konzern besteht nach 
wie vor im Ausfall der Lieferkette zum Kunden aufgrund von IT-/
Cyberrisiken. Nach Ansicht des Vorstands hat sich die Risikolage 
allgemein und für den LEONI-Konzern im Bereich der IT-/Cyberrisiken weiter erhöht. Die nächstwesentliche Chance liegt in der 
Umsetzung des Strategie- und Performanceprogramms ValuePlus, 
das an das 2021 erfolgreich abgeschlossene Programm VALUE 21 
anknüpft. In der Umsetzung von ValuePlus werden sowohl die neue 
Organisationsstruktur der WSD als auch die Auswirkungen veränderter externer Rahmenbedingungen wie der Halbleiterkrise, 
des Kriegs in der Ukraine und der Covid-19-Pandemie berücksichtigt. Der Performance-Teil aus VALUE 21 wurde als kontinuierlicher Verbesserungsprozess in den Betrieb überführt. Die Handlungsfelder von ValuePlus umfassen über den Performance-Teil 
hinaus unter anderem die Bereiche Einkauf und Produktion, die 
Themen Technologie-Entwicklung, Portfolio-Optimierung, Nachhaltigkeit sowie Personal und Organisation.
Zusammenfassend schätzt der Vorstand die Erfolgsaussichten 
der Umsetzung des Restrukturierungsplans sowie der sonstigen im Sanierungsplan enthaltenen mitigierenden Maßnahmen 
als überwiegend wahrscheinlich ein. Daher sieht der Vorstand die 
Fortführung der Unternehmenstätigkeit mit überwiegender Wahrscheinlichkeit als gegeben an.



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



=== Seite 139 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Grundlagen
auf die Produktion und die Lieferkette eindämmen. Die Prognose ist abhängig von einer erfolgreichen Umsetzung des vereinbarten finanziellen Restrukturierungsplans. Für weitere Informationen hierzu wird auf  Textziffer 36 verw iesen. Die vom Vorstand 
und Aufsichtsrat verabschiedete Budget- und Mittelfristplanung 
2023 bis 2027 beinhaltet aktuelle konservativere Einschätzungen 
zum Versorgungsumfeld in der Automobilindustrie und die daraus 
abgeleitete Prognose für die Marktentwicklung. 
Zusammenfassend schätzt der Vorstand die Erfolgsaussichten 
der Umsetzung des Restrukturierungsplans unter Berücksichtigung der Ergebnisse des Erörterungs- und Abstimmungstermins 
am 31. Mai 2023 als überwiegend wahrscheinlich ein. Trotz des 
bestandsgefährdenden Finanzierungs- und Liquiditätsrisikos 
schätzt der Vorstand aufgrund der eingeleiteten und geplanten 
Maßnahmen, die Fortführung der Unternehmenstätigkeit mit überwiegender Wahrscheinlichkeit als gegeben ein.
Bei der Aktualisierung der im Rahmen der Erstellung des Konzernabschlusses getroffenen abschlussrelevanten Schätzungen und 
Ermessensentscheidungen wurden verfügbare Informationen
über die voraussichtliche wirtschaftliche Entwicklung sowie 
länderspezifische staatliche Maßnahmen auf dem seinerzeit
vorhandenen Wissensstand berücksichtigt.
Die wichtigsten zukunftsbezogenen Annahmen sowie sonstige 
am Stichtag wesentliche Quellen von Schätzungsunsicherheiten, 
aufgrund derer ein Risiko besteht, dass innerhalb des nächsten 
Geschäftsjahres wesentliche Anpassungen der Buchwerte von 
Vermögenswerten und Schulden erforderlich sein werden, werden 
nachstehend erläutert.
Die Überprüfung der Werthaltigkeit von Geschäfts- oder Firmenwerten, immateriellen Vermögenswerten und von langfristigen 
Vermögenswerten basiert auf der Berechnung des erzielbaren 
Betrags, der der höhere Wert aus dem Nutzungswert und dem beizulegenden Zeitwert abzüglich Veräußerungskosten ist. Zur Schätzung des Nutzungswerts muss der Konzern die voraussichtlichen 
künftigen Cashflows aus den zahlungsmittelgene-rierenden Einheiten, denen die langfristigen Vermögenswerte oder Geschäftsoder Firmenwerte zugeordnet sind, schätzen und darüber hinaus 
einen angemessenen Zinssatz wählen, um den Barwert dieser 
Cashflows zu ermitteln („Discounted-Cashflow-Methode“). Bei 
der Überprüfung der Werthaltigkeit wird grundsätzlich der erzielbare Betrag der jeweiligen zahlungsmittelgenerierenden Einheit auf 
Basis des beizulegenden Zeitwerts abzüglich Veräußerungskosten 
herangezogen und gemäß IFRS 13 mit Parametern der Stufe drei 
ermittelt. Die Cashflows werden aus der Unternehmensplanung 
der nächsten fünf Geschäftsjahre abgeleitet. Die Unternehmensplanung wird unter Berücksichtigung von Zielvorgaben bottom-up 
erstellt, d.h. die Planzahlen werden für jede Kundengruppe oder 
Business Group bzw. Tochtergesellschaft detailliert erstellt und zu 
den Segmenten und zum Gesamtkonzern verdichtet. Wesentliche 
Planungsannahmen basieren auf den von den Automobilherstellern 
kommunizierten erwarteten Stückzahlen. Die Unternehmensplanung berücksichtigt die auf Erfahrungswerten beruhenden 
Preisvereinbarungen und erwartete Effizienzsteigerungen sowie 
eine auf Basis der strategischen Ausrichtung abgeleitete Umsatzund Kostenentwicklung. Der erzielbare Betrag ist stark abhängig 
von den prognostizierten Abnahmemengen und von dem im 
Rahmen der Discounted-Cashflow-Methode verwendeten Diskontierungssatz. Die prognostizierten Abnahmemengen, der Diskontierungssatz ebenso wie die Prognose der künftigen Kosten, 
Die dem Abschluss zugrunde liegenden Schätzungen und Ermessensentscheidungen beruhen auf der Annahme, dass es zu keinen 
wesentlichen Auswirkungen infolge möglicher Produktionsunterbrechungen durch den Krieg in der Ukraine sowie der beschriebenen 
Unwägbarkeiten der sich abmildernden Folgen von Covid-19 kommen 
wird. Eine wesentliche Beeinträchtigung der Produktion in den ukrainischen Werken durch eine Eskalation des Krieges würde sich trotz 
der Duplizierungsmaßnahmen negativ auf die Finanz-, Vermögensund Ertragslage auswirken. Somit bleibt der Krieg in der Ukraine ein 
besonderer Unsicherheitsfaktor, obwohl bereits Maßnahmen zur 
Risikominimierung eingeleitet wurden. Für die mittelfristige Perspektive wird erwartet, dass nach einem Erreichen des Vorkrisenniveaus 
im Jahr 2024 eine weitere sukzessive Markterholung eintreten wird, 
die insbesondere durch ein Wachstum im Bereich Elektromobilität 
getrieben wird. Bereits für das Jahr 2023 erwartet der Vorstand auf 
Basis der aktuellen Unternehmensplanung einen Umsatzanstieg bei 
dem sich sowohl ein höheres Volumen als auch höhere Preise aufgrund der Weitergabe von Kostensteigerungen bemerkbar machen. 
Grundsätzlich geht der Vorstand davon aus, dass sich der LEONIKonzern 2023 in einem Umfeld stabilerer und leicht höherer Nachfrage bewegen wird, wobei das Abrufverhalten der Kunden jedoch 
weiterhin volatiler ist als vor dem Beginn der Lieferkettenprobleme 
insbesondere bei Halbleitern. Es wird davon ausgegangen, dass die 
Auswirkungen der Halbleiterknappheit voraussichtlich auch über 
das Jahr 2023 hinaus Einfluss auf die Abrufe unserer Kunden haben 
werden. Zudem würde sich eine wesentliche Beeinträchtigung der 
Produktion in den ukrainischen Werken durch eine Eskalation des 
Kriegs ergeben, die sich trotz der Duplizierungsmaßnahmen negativ auf die Prognose-Kennzahlen auswirken könnte. Der Vorstand 
hat entsprechende Maßnahmen umgesetzt, die die Auswirkungen 
der sich abmildernden Folgen von Covid-19 und des Ukraine-Kriegs 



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



=== Seite 196 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Bestätigungsvermerk des unabhängigen Abschlussprüfers
• gewinnen wir ein Verständnis von dem für die Prüfung des 
Konzernabschlusses relevanten internen Kontrollsystem und den 
für die Prüfung des zusammengefassten Lageberichts relevanten Vorkehrungen und Maßnahmen, um Prüfungshandlungen zu 
planen, die unter den gegebenen Umständen angemessen sind, 
jedoch nicht mit dem Ziel, ein Prüfungsurteil zur Wirksamkeit dieser Systeme abzugeben.
• beurteilen wir die Angemessenheit der von den gesetzlichen Vertretern angewandten Rechnungslegungsmethoden sowie die 
Vertretbarkeit der von den gesetzlichen Vertretern dargestellten 
geschätzten Werte und damit zusammenhängenden Angaben.
• ziehen wir Schlussfolgerungen über die Angemessenheit des von 
den gesetzlichen Vertretern angewandten Rechnungslegungsgrundsatzes der Fortführung der Unternehmenstätigkeit sowie, 
auf der Grundlage der erlangten Prüfungsnachweise, ob eine 
wesentliche Unsicherheit im Zusammenhang mit Ereignissen 
oder Gegebenheiten besteht, die bedeutsame Zweifel an der 
Fähigkeit des Konzerns zur Fortführung der Unternehmenstätigkeit aufwerfen können. Falls wir zu dem Schluss kommen, dass 
eine wesentliche Unsicherheit besteht, sind wir verpflichtet, 
im Bestätigungsvermerk auf die dazugehörigen Angaben im 
Konzernabschluss und im zusammengefassten Lagebericht aufmerksam zu machen oder, falls diese Angaben unangemessen 
sind, unser jeweiliges Prüfungsurteil zu modifizieren. Wir ziehen unsere Schlussfolgerungen auf der Grundlage der bis zum 
Datum unseres Bestätigungsvermerks erlangten Prüfungsnachweise. Zukünftige Ereignisse oder Gegebenheiten können jedoch 
dazu führen, dass der Konzern seine Unternehmenstätigkeit 
nicht mehr fortführen kann.
• beurteilen wir Darstellung, Aufbau und Inhalt des Konzernabschlusses insgesamt einschließlich der Angaben sowie ob der 
Konzernabschluss die zugrunde liegenden Geschäftsvorfälle 
und Ereignisse so darstellt, dass der Konzernabschluss unter 
Beachtung der IFRS, wie sie in der EU anzuwenden sind, und der 
ergänzend nach § 315e Abs. 1 HGB anzuwendenden deutschen 
gesetzlichen Vorschriften ein den tatsächlichen Verhältnissen 
entsprechendes Bild der Vermögens-, Finanz- und Ertragslage 
des Konzerns vermittelt.
• holen wir ausreichende geeignete Prüfungsnachweise für 
die Rechnungslegungsinformationen der Unternehmen oder 
Geschäftstätigkeiten innerhalb des Konzerns ein, um Prüfungsurteile zum Konzernabschluss und zum zusammengefassten 
Lagebericht abzugeben. Wir sind verantwortlich für die 
Anleitung, Beaufsichtigung und Durchführung der Konzernabschlussprüfung. Wir tragen die alleinige Verantwortung für 
unsere Prüfungsurteile. 
• beurteilen wir den Einklang des zusammengefassten Lageberichts mit dem Konzernabschluss, seine Gesetzesentsprechung 
und das von ihm vermittelte Bild von der Lage des Konzerns.
• führen wir Prüfungshandlungen zu den von den gesetzlichen 
Vertretern dargestellten zukunftsorientierten Angaben im 
zusammengefassten Lagebericht durch. Auf Basis ausreichender 
geeigneter Prüfungsnachweise vollziehen wir dabei insbesondere 
die den zukunftsorientierten Angaben von den gesetzlichen Vertretern zugrunde gelegten bedeutsamen Annahmen nach und 
beurteilen die sachgerechte Ableitung der zukunftsorientierten 
Angaben aus diesen Annahmen. Ein eigenständiges Prüfungsurteil zu den zukunftsorientierten Angaben sowie zu den 
zugrunde liegenden Annahmen geben wir nicht ab. Es besteht 
ein erhebliches unvermeidbares Risiko, dass künftige Ereignisse 
wesentlich von den zukunftsorientierten Angaben abweichen.
Wir erörtern mit den für die Überwachung Verantwortlichen unter 
anderem den geplanten Umfang und die Zeitplanung der Prüfung 
sowie bedeutsame Prüfungsfeststellungen, einschließlich etwaiger 
bedeutsamer Mängel im internen Kontrollsystem, die wir während 
unserer Prüfung feststellen.
Wir geben gegenüber den für die Überwachung Verantwortlichen eine Erklärung ab, dass wir die relevanten Unabhängigkeitsanforderungen eingehalten haben, und erörtern mit ihnen 
alle Beziehungen und sonstigen Sachverhalte, von denen vernünftigerweise angenommen werden kann, dass sie sich auf 
unsere Unabhängigkeit auswirken, und, sofern einschlägig, die zur 
Beseitigung von Unabhängigkeitsgefährdungen vorgenommenen 
Handlungen oder ergriffenen Schutzmaßnahmen. 
Wir bestimmen von den Sachverhalten, die wir mit den für die 
Überwachung Verantwortlichen erörtert haben, diejenigen Sachverhalte, die in der Prüfung des Konzernabschlusses für den aktuellen Berichtszeitraum am bedeutsamsten waren und daher die 
besonders wichtigen Prüfungssachverhalte sind. Wir beschreiben 
diese Sachverhalte im Bestätigungsvermerk, es sei denn, Gesetze 
oder andere Rechtsvorschriften schließen die öffentliche Angabe 
des Sachverhalts aus.


