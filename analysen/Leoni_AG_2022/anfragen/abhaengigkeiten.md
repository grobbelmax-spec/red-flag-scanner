# Anfrage: abhaengigkeiten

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

Antworte ausschließlich mit JSON nach diesem Schema und speichere es als `antworten/abhaengigkeiten.json`:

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
Kategorie: Abhängigkeiten (Kunden, Lieferanten, Personen)

Prüfpunkte:
- Entfällt ein großer Umsatzanteil (z. B. über 10 %) auf einzelne Kunden?
- Gibt es Abhängigkeiten von einzelnen Lieferanten oder Rohstoffen?
- Werden Risiken durch Schlüsselpersonen genannt?

Relevante Seiten aus dem Geschäftsbericht:

=== Seite 18 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Bericht des Aufsichtsrats
Vorstand der LEONI AG erstmals gemäß § 312 AktG ein Bericht 
über die Beziehungen zu verbundenen Unternehmen (Abhängigkeitsbericht) erstellt, der dem Aufsichtsrat vorgelegt wurde. Der 
Abhängigkeitsbericht wurde vom Abschlussprüfer geprüft. Über 
das Ergebnis seiner Prüfung hat der Abschlussprüfer gemäß § 313 
Abs. 2 AktG schriftlich einen Bericht zu erstatten. Da nach dem 
abschließenden Ergebnis seiner Prüfung keine Einwendungen zu 
erheben waren, erteilte der Abschlussprüfer den Vermerk gemäß
§ 313 Abs. 3 AktG. Der Abhängigkeitsbericht und der Prüfungsbericht des Abschlussprüfers lagen dem Prüfungsausschuss 
und dem Aufsichtsrat vor und wurden von diesen geprüft. Die 
Überprüfung führte zu keinen Beanstandungen. Nach dem 
abschließenden Ergebnis der Vorprüfung durch den Prüfungsausschuss und unserer eigenen Prüfung hat der Aufsichtsrat 
keine Einwendungen gegen die Erklärung des Vorstands über die 
Beziehungen zu verbundenen Unternehmen nach § 312 Abs. 3 S. 1 
AktG. Dem Ergebnis der Prüfung des Abhängigkeitsberichts durch 
den Abschlussprüfer wird zugestimmt.
Veränderungen im Aufsichtsrat
Infolge der im Jahr 2022 sowohl auf Anteilseigner- als auch Arbeitnehmerseite durchgeführten Neuwahlen ergaben sich personelle 
Veränderungen im Aufsichtsrat.
Mit Ablauf der Hauptversammlung vom 24. Mai 2022 setzte sich 
der neu gewählte Aufsichtsrat wie folgt zusammen:
• Klaus Rinnerberger (Vorsitzender)
• Franz Spieß (Stellvertretender Vorsitzender)
• Günther Apfalter
• Mark Dischner
• Carolin Geist
• Tom Graf
• Martin Hering
• Sina Maier
• Angela Rappl (bis 25.09.2022)
• Dr. Ulla Reisch
• Karin Sonnenmoser
• Klaus Wolff (seit 26.09.2022)
• Dr. Lorenz Zwingmann
Mit Ablauf der Hauptversammlung vom 24. Mai 2022 sind folgende 
Mitglieder im Berichtsjahr aus dem Aufsichtsrat ausgeschieden:
• Dr. Klaus Probst (Vorsitzender)
• Dr. Elisabetta Castiglioni
• Wolfgang Dehen
• Janine Heide
• Karl-Heinz Lach
• Richard Paglia
• Prof. Dr. Christian Rödl
• Regine Stachelhaus
• Inge Zellermaier
Dank an Vorstand und Mitarbeiter*innen
Im Namen des gesamten Aufsichtsrats möchte ich den Mitgliedern 
des Vorstands sowie allen Mitarbeiter*innen meinen Dank für 
ihre Anstrengungen und Leistungen im Geschäftsjahr 2022 aussprechen. Auch im Jahr 2023 wird sich die LEONI AG weiterhin in 
einem herausfordernden Umfeld bewegen. Alle Beteiligten werden 
durch die abschließenden Schritte im Rahmen der Refinanzierung 
sowie die voranschreitende Transformation weiter gefordert sein. 
Für die anstehenden Aufgaben wünschen wir dem Vorstand und 
allen Mitarbeiter*innen viel Erfolg.
Nürnberg, Juni 2023
Klaus Rinnerberger
Vorsitzender des Aufsichtsrats



=== Seite 32 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Erklärung zur Unternehmensführung
Aufsichtsrats sowie insbesondere zur Anzahl und den Schwerpunkten der Sitzungen wird im Bericht des Aufsichtsrats ausführlich dargestellt.
Der Aufsichtsrat hat zudem sein Kompetenzprofil kritisch reflektiert und teilweise angepasst. Zur Vermeidung von Interessenkonflikten beinhaltet das Kompetenzprofil des Aufsichtsrats nach 
wie vor das Merkmal der Unabhängigkeit einer angemessenen 
Anzahl der Aufsichtsratsmitglieder www.leoni.com/de/investorrelations/corporate-governance/. Näheres hierzu findet sich auch 
im nachfolgenden Abschnitt „Diversitätskonzept“. Der Umgang 
mit potentiellen Interessenkonflikten im Geschäftsjahr 2022 wird 
im Bericht des Aufsichtsrats geschildert.
Darüber hinaus nimmt der Vorsitzende des Aufsichtsrats in enger 
Abstimmung mit dem Vorstand in einem angemessenen Umfang 
an Gesprächen mit Investor*innen teil, soweit solche Gespräche 
die Arbeit und die Aufgaben des Aufsichtsrats betreffen.
c) Ausschüsse des Aufsichtsrats
Um die Effizienz der Aufsichtsratsarbeit zu erhöhen, existieren 
ein Prüfungs-, Personal-, Nominierungs-, Vermittlungs-, Sonder- und ein Strategieausschuss, die im Berichtsjahr bis auf den 
Nominierungsausschuss und den Vermittlungsausschuss regelmäßig tagten. Die jeweiligen Ausschussvorsitzenden berichten in 
den Aufsichtsratssitzungen über die Arbeit der Ausschüsse. Der 
im Geschäftsjahr 2021 gegründete Ad-hoc-Ausschuss Erwerbsangebot wurde per Beschluss vom 1. Februar 2022 formal rückwirkend zum 31. Dezember 2021 aufgelöst.
Aufgabe des Prüfungsausschusses ist es, vorab den Jahresabschluss, den Konzernabschluss, den Lagebericht und den 
Konzernlagebericht, den Bericht des Vorstands über die 
Beziehungen zu verbundenen Unternehmen (Abhängigkeitsbericht) 
sowie den Gewinnverwendungsvorschlag des Vorstands zu diskutieren und zu prüfen. Darüber hinaus erörtert der Prüfungsausschuss den Halbjahres- und etwaige Quartalsfinanzberichte 
mit dem Vorstand. Er befasst sich mit Fragen der Rechnungslegung und der Compliance, dem Risikomanagement, der Internen Revision und dem internen Kontrollsystem einschließlich der 
Prüfung der Wirksamkeit der jeweils vorhandenen Systeme und 
Maßnahmen. Der Prüfungsausschuss bereitet den Vorschlag des 
Aufsichtsrats an die Hauptversammlung zur Wahl des Abschlussprüfers vor und unterbreitet dem Aufsichtsrat eine entsprechende 
begründete Empfehlung. Zudem prüft er die Unabhängigkeit des 
Abschlussprüfers und holt die entsprechende Unabhängigkeitserklärung ein. Er erteilt den Prüfungsauftrag an den Abschlussprüfer und schließt die Honorarvereinbarung mit diesem, befasst 
sich mit der Bestimmung von Prüfungsschwerpunkten und überwacht die Abschlussprüfung.
Der Prüfungsausschuss tagt mindestens viermal jährlich. Im 
Berichtsjahr 2022 hielt der Prüfungsausschuss vier ordentliche und 
eine außerordentliche Sitzung ab. Er besteht aus vier vom Aufsichtsrat zu wählenden Mitgliedern – davon jeweils zwei Anteilseigner- und zwei Arbeitnehmervertreter*innen –, unter denen der 
Aufsichtsrat ein Mitglied zur bzw. zum Vorsitzenden bestellt. Zum 
31. Dezember 2022 gehörten dem Prüfungsausschuss Dr. Lorenz 
Zwingmann (Vorsitzender), Karin Sonnenmoser, Franz Spieß und 
Klaus Wolff an.
b) Aufgaben und Arbeitsweise des Aufsichtsrats
Der Aufsichtsrat der LEONI AG überwacht und berät den Vorstand 
bei der Leitung des Unternehmens. Seine Arbeit ist durch Gesetz, 
Satzung, DCGK 2022 und Geschäftsordnung geregelt. Die jeweils 
aktuelle Geschäftsordnung des Aufsichtsrats ist auf der Homepage der LEONI AG unter www.leoni.com/de/investor-relations/
corporate-governance/ veröffentlicht. Im Geschäftsjahr 2022 
haben sich keine Änderungen an der Geschäftsordnung des Aufsichtsrats ergeben.
Der Aufsichtsrat überprüft regelmäßig die Effizienz seiner Arbeit. 
Im vergangenen Geschäftsjahr fand am 8. November 2022 eine 
sogenannte Executive Session statt. Im Rahmen dieser Sitzung 
besprach der Aufsichtsrat ohne Beisein des Vorstands auch die 
Ergebnisse der in Form einer Selbstevaluierung mittels Fragebogen durchgeführten Effizienzprüfung. Hierbei war als Folge 
festzustellen, dass der Aufsichtsrat auch zukünftig Wert auf 
seine stetige Weiterbildung legt sowie das Ziel verfolgt, Kompetenzen innerhalb des Aufsichtsrats, die Zukunftsfragen für LEONI 
betreffen – z. B. in den Bereichen ESG oder Digitalisierung – weiter 
zu verstärken. 
Unter Berücksichtigung von auch im Geschäftsjahr 2022 noch 
anhaltenden pandemiebedingten Hygieneanforderungen konnte 
zusätzlich zu den virtuellen bzw. hybriden Sitzungen und den 
Präsenzsitzungen am Sitz der Gesellschaft im Juli eine ordentliche Sitzung sowie am darauffolgenden Tag die Strategieklausur 
an einem weiteren deutschen Standort abgehalten werden. 
Zudem fand im September eine zweitägige Sitzung an einem ausländischen Produktionsstandort statt. Näheres zur Arbeit des 



=== Seite 81 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Weitere Indikatoren (inkl. Nichtfinanzielle Konzernerklärung)
der Menschenrechte, laut der Menschenrechtsverletzungen nicht 
geduldet und Verstöße sanktioniert werden, unterstrichen. 
Zur Vorbereitung auf das Lieferkettensorgfaltspflichtengesetz
hat LEONI im Berichtsjahr das Projekt Human Rights durchgeführt.
In diesem Rahmen wird derzeit eine Richtlinie zum Thema Menschenrechte sowie interne online Schulungen zum Thema Menschenrechte für jede*n aktive*n Mitarbeiter*in mit personalisiertem Netzwerkzugang erstellt. Darüber hinaus wird zur Feststellung 
menschenrechtlicher Risiken innerhalb des Konzerns eine Risikoanalyse konzipiert und ein erstes Pilotprojekt am Standort Mexiko 
durchgeführt. Die interne Risikoanalyse wird im Jahr 2023 bei 
allen LEONI-Standorten ausgerollt werden. Weiteren ökologischen 
und sozialen Standards wird LEONI mit Zertifizierungen der 
Produktionsstandorte nach ISO 14001 gerecht. 
Ökologische und soziale Standards bei Geschäftspartnern in der 
Lieferkette
Unser Code of Conduct für Geschäftspartner stellt sicher, dass 
die Einhaltung der Menschenrechte von Geschäftspartnern und 
Lieferanten entlang der gesamten Lieferkette gewährleistet wird. 
Der hierzu im Jahr 2019 veröffentlichte LEONI Code of Conduct 
für Geschäftspartner wurde 2021 im Hinblick auf verschiedene 
Nachhaltigkeitsthemen weiterentwickelt sowie um konkrete 
Erwartungen zu Umwelt- und Klimaschutzthemen ergänzt. 
Bevor LEONI eine Geschäftsverbindung eingeht, durchlaufen Lieferanten für Produktionsmaterial einen Lieferantenqualifizierungsprozess. Derzeit ist in den allgemeinen Einkaufsbedingungen 
festgehalten, dass LEONI erwartet, dass Geschäftspartner die 
Prinzipien des UN Global Compact einhalten. Ein neuer Lieferant 
wird im Rahmen des Lieferantenqualifizierungsprozesses nur dann 
freigegeben, wenn er diesen Prinzipien zugestimmt hat oder nachweisen kann, dass er einen gleichwertigen Code of Conduct in 
seinem Unternehmen etabliert hat und einhält. Im Rahmen der 
Freigabeprozesse füllen Lieferanten darüber hinaus ein SelfAssessment aus, in dem nicht nur Lieferbedingungen und kommerzielle Themen abgefragt werden, sondern auch Maßnahmen 
zum Umweltschutz wie Zertifizierungen (z. B. ISO 14001). Diese 
Anforderungen stellt LEONI derzeit nur an ProduktionsmaterialLieferanten, für die ein zentraler Lieferantenqualifizierungsprozess 
sowie eine zentrale Freigabe vorgeschrieben sind. Bei Setzteillieferanten, die von Kunden als Zulieferanten vorbestimmt werden, 
werden diese Anforderungen derzeit nicht von LEONI nachverfolgt, 
da dies in der Verantwortung der nominierenden Kunden liegt 
(Auswahlprozess).
Für die Lieferanten von Nicht-Produktionsmaterial gibt es derzeit keinen zentralen Lieferantenqualifizierungsprozess. Jeder 
Neulieferant erhält den gleichen Self-Assessment Fragebogen, 
wie er bei den Lieferanten für Produktionsmaterial angewendet 
wird. Derzeit werden die allgemeinen Einkaufsbedingungen für 
Nicht-Produktionsmaterial überarbeitet, darin sind die gleichen 
Anforderungen aufgeführt, wie bei den allgemeinen Einkaufsbedingungen für Produktionsmaterial-Lieferanten. 
Eine explizite Bewertung der Lieferanten nach Nachhaltigkeitskriterien hat bislang nicht stattgefunden. Bisher wurden mittels Lieferantenselbstauskunftsfragebogen die Gültigkeit der 
Umweltzertifikate von einem internen Service Team abgefragt, 
überprüft und gegebenenfalls neu beim Lieferanten angefordert. 
In Vorbereitung auf das LkSG hat LEONI 2022 Nachhaltigkeit als 
eine eigene Säule für die Bewertung von Schlüssellieferanten 
festgelegt. Diese Bewertung berücksichtigt die Nachhaltigkeitsleistung der Lieferanten, die durch die Auswertung unseres Dienstleisters NQC bewertet werden, die Einhaltung des LEONI Code of 
Conduct for Business Partner, die Datentransparenz und -qualität
sowie die Zusammenarbeit der Lieferanten mit LEONI in Bezug auf 
die Nachhaltigkeitsziele. Die relevanten Lieferanten wurden im 
Berichtsjahr über den neuen Bewertungsprozess informiert.
Im ersten Quartal 2023 wird LEONI die Lieferantenbewertung für 
das zweite Halbjahr 2022 durchführen. Auf Basis dieser Bewertung 
werden wir bei Bedarf Maßnahmen von den betroffenen Lieferanten einfordern und gegebenenfalls eigene zusätzliche Aktivitäten 
festlegen.
Sollten im Bewertungszeitraum schwerwiegende Verstöße gegen 
Menschenrechte oder Umweltrechte gemeldet und bestätigt werden, erhält der betroffene Lieferant, abgesehen von den möglichen rechtlichen und weitergehenden Konsequenzen in Bezug auf 
die Geschäftsbeziehung, eine C-Einstufung für die Nachhaltigkeit (niedrigste mögliche Bewertungsstufe in der Lieferantenbewertung).
LEONI hat im Berichtsjahr die Einführung einer Einkaufssoftware 
beschlossen, die einen zentralisierten Lieferanten Onboarding Prozess systematisch abbildet. Diese Software wird ab dem ersten 
Quartal 2023 für die Produktionsmaterial-Lieferanten und ab dem 
ersten Quartal 2024 für die Nicht-Produktionsmaterial-Lieferanten 



=== Seite 82 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Weitere Indikatoren (inkl. Nichtfinanzielle Konzernerklärung)
angewendet. Das Konzept zur Qualifizierung von Lieferanten sieht 
auch Nachhaltigkeitskriterien vor. Zusätzlich ist der LEONI Code of 
Conduct für Geschäftspartner in den LEONI-Standardverträgen 
integriert, sodass jeder neu beauftragte Lieferant den Code of 
Conduct für Geschäftspartner anerkennen muss. Die Anpassung 
des Lieferanten-Auditprozesses in Bezug auf Nachhaltigkeitsaspekte wird 2023 erfolgen.
Basierend auf der Wesentlichkeitsanalyse wurden seitens LEONI 
die Initiativen Ecological and Social Standards along the entire
Value Chain und Transparency of the Value Chain initiiert. Die
Initiative Ecological and Social Standards along the Entire Value 
Chain wurde ins Leben gerufen, um die nachweisliche Sicherstellung der Menschenrechte in der gesamten Lieferkette voranzutreiben. Ziele dieser Initiative sind u. a. Transparenz über die Risiken für die Einhaltung der ökologischen und sozialen Standards
innerhalb der Wertschöpfungskette, Integration der Nachhaltigkeitskriterien innerhalb der Einkaufs- und Lieferantenmanagement-Prozesse sowie die Akzeptanz des LEONI Code of Conducts 
for Business Partner. Zur Erreichung dieser Ziele hat LEONI einen 
Aktivitätenplan definiert, der regelmäßig verfolgt wird.
Die Initiative Transparency of the Value Chain wurde gegründet, 
um die erforderliche Transparenz in der Lieferkette sicherzustellen. Mit dieser Initiative werden u. a. folgende Ziele verfolgt: 
Transparenz für Lieferanten von Produktionsmaterial (Fokus auf 
Schlüssellieferanten), die Einführung von CO2-Berechnungen für 
alle Produkte und die beschriebene Umsetzung der Lieferantenbewertung in Bezug auf die Nachhaltigkeit. 
Im Berichtsjahr hat die BG AM der Division WCS mit der Abfrage 
des PCF (Product Carbon Footprint) bei ihren VormaterialLieferanten begonnen. Die erhaltenen Daten helfen der BG AM 
einerseits, dabei den eigenen PCF zu ermitteln, und andererseits, einen besseren Überblick über die Scope 3 Emissionen zu 
bekommen. Im nächsten Schritt können diese Informationen 
verwendet werden, um Aufträge und Bestellungen anhand ökologischer Kriterien gezielter zu steuern.
Bekämpfung von Korruption und Bestechung
Integrität und Compliance als elementare Unternehmensleitbilder prägen unser unternehmerisches Handeln. Wesentliche 
Zielsetzung des Compliance Management Systems ist es, regelkonformes Verhalten dauerhaft im Denken und Handeln aller 
LEONI Mitarbeiter*innen zu verankern und die Compliance Kultur 
nachhaltig zu stärken. Wir setzen dafür intern darauf, unsere Mitarbeiter*innen einschließlich aller Führungskräfte zu sensibilisieren. 
Um dies sicherzustellen, werden regelmäßig sowohl Onboardingals auch Auffrischungsschulungen für alle Mitarbeiter*innen mit 
Bildschirmarbeitsplatz durchgeführt. Die Effektivität des Compliance Management Systems wird regelmäßig durch externe Prüfer*innen nach IDW-Prüfungsstandard 980 überprüft.
Mithilfe des konzernweiten Compliance Management Systems von 
LEONI wird die Einhaltung der gesetzlichen Bestimmungen und 
unternehmensinternen Regelungen sichergestellt. Im Fokus des 
Compliance Management Systems steht deshalb insbesondere, 
potenzielle strukturelle Korruptionsrisiken zu identifizieren sowie 
Korruption und nicht Compliance konformes Verhalten innerhalb 
des Unternehmens zu vermeiden. Mit der Bekämpfung von Compliance Risiken – insbesondere hinsichtlich Bestechung und Korruption – verfolgt LEONI das Ziel, seinen Geschäftserfolg abzusichern. 
Grundlage unseres Compliance Verständnisses ist der für alle 
Mitarbeiter*innen verbindlich geltende LEONI Code of Conduct. 
Das Compliance Management System von LEONI basiert auf den 
drei Säulen Vorbeugen, Erkennen und Handeln in Bezug auf Fehlverhalten. Diese bilden ein umfassendes System von Compliance 
Maßnahmen und Prozessen im Rahmen des Compliance Programms. Das Compliance Management Systems wird regelmäßig 
intern beziehungsweise extern überprüft und weiterentwickelt.
Für die konzernweite Implementierung und Steuerung der Compliance ist der Leiter des Bereichs Corporate Ethics, Risk & Compliance – zugleich Chief Compliance Officer – mit seinem internationalen Team zuständig. Er ist direkt der CHRO der LEONI AG 
unterstellt, berichtet dieser auch disziplinarisch und hat darüber 
hinaus Berichtslinien an den Vorsitzenden des Aufsichtsrats sowie 
den Vorsitzenden des Prüfungsausschusses des Aufsichtsrats. Er 
berichtet dem Gesamtvorstand, den Divisionsgeschäftsführungen 
und den Aufsichtsorgangen regelmäßig über Compliance-relevante 
Themen.
Die Wahrnehmung seiner menschenrechtlichen Verantwortung versteht LEONI als kontinuierlichen Prozess. Deshalb werden interne 
Regelwerke und Prozesse wie der LEONI Code of Conduct, die LEONI 
Sozialcharta und entsprechende Richtlinien fortlaufend überprüft 
und bei Bedarf z. B. bei Änderung der Gesetzeslage aktualisiert. 
2022 hat sich LEONI auf die im Jahr 2023 kommenden Regulierungen 
wie das deutsche Lieferkettensorgfaltspflichtengesetz (LkSG) und 



=== Seite 95 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
spondierendem Grundgeschäft zur Absicherung der mit unseren 
Kunden vereinbarten Abrechnungsmodelle getätigt. Bei einem zum 
Stichtag stark fallenden Kupferpreis können sich Abwertungsrisiken für die Kupferbestände ergeben. Eine Verknappung der 
Kupferbestände kann zu Lieferengpässen und höheren Kupferpreisen führen. Um Lieferengpässe zu vermeiden, setzt LEONI 
auf langfristige und direkte Lieferbeziehungen mit den Kupferlieferanten.
Risiken und Chancen aus Materialverfügbarkeit und -preisentwicklung (ohne Kupfer) – Anhaltende Materialknappheiten aufgrund zu geringer Produktionskapazitäten sowie inflationsbedingte Kostensteigerungen (z. B. Material-, Personal-, Logistik-oder 
Energiekosten) können zu zusätzlichen Kostensteigerungen bei 
unseren wichtigsten Teile- und Rohstofflieferanten führen. Dies 
kann Preisforderungen und damit einen Anstieg der Einkaufspreise bei den entsprechenden Einzelteilen und zusätzlich bei 
Verknappung auch Lieferengpässe nach sich ziehen. Bisher konnten Materialkostensteigerungen durch den internationalen Wettbewerb unserer Lieferanten sowie eingeleitete Gegenmaßnahmen 
des Strategischen Einkaufs im Zusammenwirken mit angrenzenden 
Fachabteilungen weitgehend vermieden werden. Gleichwohl 
besteht in diesem Zusammenhang das Risiko, dass Kostensteigerungen nicht im selben Maße an die Kunden weitergegeben 
werden können. 
Generell würde sich eine günstigere Entwicklung der Teile- und 
Rohstoffpreise sowie eine sich abschwächende Inflation positiv 
auf die Materialkostenquote und damit auf die Margen von LEONI 
auswirken.
Risiken und Chancen aus der Digitalisierung – Mit der Digitalisierung (Internet der Dinge, Industrie 4.0) sind Risiken verbunden, die 
zu neuen Wettbewerbern oder der Substitution von existierenden 
Lösungen führen könnten. 
Neue technologische und gesellschaftliche Trends bieten LEONI 
aber zugleich gute Wachstumschancen – insbesondere die fortschreitende Digitalisierung, aber auch die zunehmende Mobilität, Energie- und Datenmanagement, Umweltbewusstsein und 
Ressourcenknappheit. So kann sich beispielsweise der Trend in der 
Automobilindustrie zu Hybrid- und Elektroantrieben sowie Elektrikund Elektronik-Innovationen im Fahrzeug positiv auf unsere künftige Entwicklung auswirken.
Operative Risiken und Chancen
Projekt- und Performancerisiken – Neben den projektübergreifenden Risiken, wie z. B. den Standort-/Länderrisiken und den 
Personalkostenschwankungen, gibt es auch projektspezifische 
Kostenrisiken. Sie können aus Sondermaßnahmen zur Sicherstellung des Produktionsstarts bei unseren Kunden während der 
Anlaufphase oder z. B. aus Kalkulationsfehlern, die sich eventuell auf die komplette Laufzeit auswirken, resultieren. Sofern 
es nicht gelingt, die Vielzahl der jährlichen Fertigungsanläufe 
termingerecht und den Anforderungen der Kunden entsprechend 
sicherzustellen, könnte dies gravierende Folgen für das künftige Geschäft haben. Wir sind bestrebt, dieses Risiko durch eine 
Risikoaggregation auf Basis der wesentlichen Schwankungsbreiten 
für bedeutende neue Kundenprojekte vor der Projektannahme 
und durch ein Frühwarnsystem auf Basis der Risiken und Chancen 
bezogen auf die Projektlaufzeit zu minimieren. Falls sich ein Projekt kundenseitig verzögert, kann dies zu Umsatzverlusten führen, 
die über Verhandlungen erst zeitverzögert wieder teilweise oder 
komplett ausgeglichen werden können. Mit der Neustrukturierung 
des Projektmanagements und der damit einhergehenden noch 
engeren Verzahnung aller CxO-Bereiche wird die Sicherstellung der 
Rentabilität der Kundenprojekte konsequent nachverfolgt. Zusätzlich ist eine zentrale Management Area (Central Project Audit), 
die direkt an den CEO der WSD berichtet, ausschließlich mit der 
unabhängigen Prüfung von großen Kundenprojekten beschäftigt, 
um frühzeitig Abweichungen von der Projektplanung zu identifizieren, damit diesen unmittelbar entgegengewirkt werden kann. 
Die auf Grundlage dieser Prüfungshandlungen gemachten Feststellungen, deren Anzahl unterjährigen Schwankungen unterliegen kann, werden darüber hinaus regelmäßig im Rahmen eines 
projektübergreifenden Meetings transparent gemacht und die 
Maßnahmenumsetzung konsequent nachverfolgt. Zudem werden 
die wesentlichen Kundenprojekte regelmäßig intensiv durch die 
Controlling-Abteilung geprüft und, soweit notwendig, drohende 
Verluste für einzelne Projekte erfasst bzw. Projektplanungen 
angepasst. 
Cyberrisiken – Ein weltweit operierendes Unternehmen wie LEONI 
kann nur mit Hilfe komplexer IT-Systeme gesteuert werden. Auch 
die permanente Lieferbereitschaft – insbesondere gegenüber der 
Automobilindustrie, die in der Regel eine Just-in-time- oder Justin-Sequence-Lieferung fordert – hängt von der ständigen Verfügbarkeit der entsprechenden Systeme und Daten ab. Gravierende 
Störungen wie Systemausfälle, Angriffe auf unsere Netzwerke, 



=== Seite 96 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
der Verlust oder die Manipulation von Daten können Ausfälle in der 
Lieferkette zum Kunden zur Folge haben. LEONI arbeitet sowohl im 
konzeptionellen als auch im operativen Bereich permanent an der 
Optimierung des IT-Umfeldes. Ein Beispiel dafür ist das Vorhalten 
eines zweiten, redundanten Rechenzentrums als Notfallsystem. 
Darüber hinaus steigen die Bedrohungen für unsere Informationssicherheit aufgrund der weltweit zunehmenden Professionalität in 
der Computerkriminalität. Wie andere große multinationale Unternehmen sind wir Cyber-Angriffen von erfahrenen Gegnern ausgesetzt, die vom organisierten Verbrechen und von Nationen, die 
Wirtschaftsspionage betreiben, unterstützt werden. Zur Risikominimierung ergreifen wir eine Reihe von Maßnahmen, die unter 
anderem die sogenannte Netzwerksegmentierung, die Schulung 
von Mitarbeiter*innen sowie die Überwachung unserer Netzwerke 
und Informationssysteme etwa durch Firewalls und Virenscanner 
umfassen. Außerdem besteht eine Cyber Secure Versicherung, die 
einen Teil des verbleibenden Risikopotenzials abdeckt.
Risiken aus Informationstechnologie – Im Geschäftsjahr wurde 
das Projekt zur Einführung von SAP S/4 HANA in der Division WSD 
konsequent fortgeführt. 2022 sind die notwendigen Maßnahmen 
für die pilothafte Ablösung einer bestehenden ERP-Plattform und 
Migration in Richtung SAP S/4 HANA weiter vorangetrieben worden. 
Risiken in einem Großprojekt zur Ablösung bestehender ERP-Systeme können insbesondere durch die Abhängigkeit hochvernetzter 
Prozesse und Systeme entstehen, daher wird jeder Projektschritt 
mit den entsprechend notwendigen Risikomitigierungen begleitet. 
Risiken aus Produkthaftung/Rückruf – LEONI-Produkte werden 
überwiegend für technisch anspruchsvolle Erzeugnisse oder Systeme mit hohen Sicherheitsstandards verwendet. Ein Ausfall 
könnte zu weitreichenden Konsequenzen von Stillstandskosten 
über Vertragsstrafen bis hin zu Personenschäden führen. Die 
damit verbundenen Produkthaftungsrisiken minimieren wir durch 
Maßnahmen im Rahmen der Prozesssicherheit und des Qualitätsmanagements. Grundsätzlich sind die LEONI-Werke nach ISO 9001
zertifiziert, ein Teil der Werke in Abhängigkeit von den zu beliefernden Abnehmergruppen beispielsweise zusätzlich nach IATF 16949 
(Automobilindustrie), EN/AS 9100 (Luft- und Raumfahrt) und 
ISO 13485 (Medizintechnik). Zudem bestehen Versicherungen 
für Betriebs-, Produkt- und Umwelthaftung sowie für Rückrufaktionen. Um ein strukturiertes Notfallmanagement sicherzustellen, werden Produkthaftungsfälle und Rückrufe im Unternehmensbereich WSD durch einen implementierten Alert Workflow 
bzw. im Unternehmensbereich WCS über einen Red Alert Prozess 
an alle betroffenen Bereiche gemeldet.
Risiken aus dem Verlust eines Kunden – Der Verlust eines oder 
mehrerer von uns belieferter Großkunden kann übergangsweise zu 
Gewinn-/Deckungsbeitragsausfällen und zusätzlichen Kapazitätsanpassungskosten führen. Die langen Vertragslaufzeiten, meistens über die Lebensdauer einer Fahrzeugbaureihe, sowie der Aufbau sehr enger und stabiler Kundenbeziehungen, z. B. durch eine 
umfassende Entwicklungsarbeit und einen zuverlässigen Lieferservice, sorgen dafür, dass sich ein Kundenverlust in der Regel 
frühzeitig ankündigen würde und entsprechende Maßnahmen 
rechtzeitig eingeleitet werden könnten.
Risiken im Zusammenhang mit Personal – Veränderungen in der 
Verfügbarkeit von Mitarbeiter*innen – kurzfristig auch coronabedingt – in Hoch- und vielen Niedriglohnländern (z. B. durch einen 
wachsenden Fachkräftemangel), allgemeine Inflationstendenzen 
sowie ein damit einhergehender Anstieg der Lohn- und Gehaltskosten an beschäftigungsintensiven Produktionsstandorten in 
Osteuropa, Nordafrika und Asien stellen das Personalmanagement 
vor Herausforderungen. Aufgrund des hohen Umfangs an Produktion in Ländern mit niedrigem Lohnniveau können sich Mindestlohnsteigerungen dort in den Personalkosten deutlich auswirken. 
Um weiterhin als attraktiver Arbeitgeber Beschäftigte rekrutieren 
und binden zu können, werden in Ländern mit Neuanläufen verstärkt Anstrengungen zur Personalbeschaffung, -bindung und 
-förderung unternommen – zum Beispiel interne Qualifizierungsund Integrationsprogramme sowie zusätzliche Sozialleistungen. 
Die Unwägbarkeiten in Bezug auf die Inflationsentwicklung sowie 
den Fachkräftemangel könnten auch 2023 negative Effekte auf 
die Verfügbarkeit von Personal haben. Um dem vorzubeugen und 
entgegenzuwirken, hat LEONI an den Produktionsstandorten Maßnahmen initiiert, um die Mitarbeiterbindung zu erhöhen.
Chancen aus operativen Stärken – Zu den operativen Stärken des 
LEONI-Konzerns zählen die in den wichtigsten Märkten europaweit starke Position, unsere globale Vertriebs-, Entwicklungs- und 
Produktionspräsenz sowie das breite, internationale Kundenportfolio. Diese Faktoren ermöglichen es uns, weltweit von positiven 
Marktentwicklungen zu profitieren. Zudem fokussiert sich LEONI 
klar auf Kernprodukte und -märkte, verfügt entlang der gesamten 
Wertschöpfungskette über eine durchgehend hohe Kompetenz 
und deckt ein umfangreiches Technologieportfolio ab. 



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



=== Seite 199 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Prüfvermerk Nichtfinanzielle Konzernerklärung
Prüfvermerk
Nichtfinanzielle
Konzernerklärung
Vermerk des unabhängigen Wirtschaftsprüfers 
über eine betriebswirtschaftliche Prüfung zur
Erlangung begrenzter Sicherheit in Bezug auf
die nichtfinanzielle Berichterstattung
An die Leoni AG, Nürnberg 
Unser Auftrag
Wir haben die im Konzernlagebericht, der mit dem Lagebericht 
zusammengefasst ist, enthaltene nichtfinanzielle Konzernerklärung der LEONI AG, Nürnberg, (im Folgenden „die Gesellschaft“), für das Geschäftsjahr vom 1. Januar bis zum 31. Dezember 2022 (im Folgenden „nichtfinanzielle Berichterstattung“) einer 
betriebswirtschaftlichen Prüfung zur Erlangung begrenzter Sicherheit unterzogen.
Verantwortung der gesetzlichen Vertreter
Die gesetzlichen Vertreter der Gesellschaft sind verantwortlich für 
die Aufstellung der nichtfinanziellen Berichterstattung in Übereinstimmung mit den §§ 315c i.V.m. §§ 289c bis 289e HGB und Artikel 8
der Verordnung (EU) 2020/852 des Europäischen Parlaments und 
des Rates vom 18. Juni 2020 über die Einrichtung eines Rahmens 
zur Erleichterung nachhaltiger Investitionen und zur Änderung der 
Verordnung (EU) 2019/2088 (im Folgenden die „EU-Taxonomieverordnung“) und den hierzu erlassenen delegierten Rechtsakten 
sowie mit der in Abschnitt „Angaben nach der EU-TaxonomieVerordnung“ der nichtfinanziellen Berichterstattung dargestellten 
Auslegung der in der EU-Taxonomieverordnung und den hierzu 
erlassenen delegierten Rechtsakten enthaltenen Formulierungen 
und Begriffe durch die gesetzlichen Vertreter.
Diese Verantwortung der gesetzlichen Vertreter der Gesellschaft 
umfasst die Auswahl und die Anwendung angemessener Methoden zur nichtfinanziellen Berichterstattung sowie das Treffen 
von Annahmen und die Vornahme von Schätzungen zu einzelnen 
nichtfinanziellen Angaben des Konzerns, die unter den gegebenen 
Umständen angemessen sind. Ferner sind die gesetzlichen Vertreter verantwortlich für die internen Kontrollen, die sie als notwendig erachtet haben, um die Aufstellung einer nichtfinanziellen 
Berichterstattung zu ermöglichen, die frei von wesentlichen falschen Darstellungen aufgrund von dolosen Handlungen (Manipulation der nichtfinanziellen Berichterstattung) oder Irrtümern ist.
Die EU-Taxonomieverordnung und die hierzu erlassenen delegierten Rechtsakte enthalten Formulierungen und Begriffe, die noch 
erheblichen Auslegungsunsicherheiten unterliegen und für die 
noch nicht in jedem Fall Klarstellungen veröffentlicht wurden. 
Daher haben die gesetzlichen Vertreter ihre Auslegung der EUTaxonomieverordnung und der hierzu erlassenen delegierten 
Rechtsakte im Abschnitt „Angaben nach der EU-TaxonomieVerordnung“ der nichtfinanziellen Berichterstattung dargelegt.
Sie sind verantwortlich für die Vertretbarkeit dieser Auslegung. 
Aufgrund des immanenten Risikos, dass unbestimmte Rechtsbegriffe unterschiedlich ausgelegt werden können, ist die Rechtskonformität der Auslegung mit Unsicherheiten behaftet.
Die Genauigkeit und Vollständigkeit der Umweltdaten in der nichtfinanziellen Berichterstattung unterliegen inhärent vorhandenen 
Grenzen, welche aus der Art und Weise der Datenerhebung und 
-berechnung sowie getroffenen Annahmen resultieren.
Unabhängigkeit und Qualitätssicherung der Wirtschaftsprüfungsgesellschaft
Wir haben die deutschen berufsrechtlichen Vorschriften zur 
Unabhängigkeit sowie weitere berufliche Verhaltensanforderungen 
eingehalten.
Unsere Wirtschaftsprüfungsgesellschaft wendet die nationalen 
gesetzlichen Regelungen und berufsständischen Verlautbarungen 
– insbesondere der Berufssatzung für Wirtschaftsprüfer und vereidigte Buchprüfer (BS WP/vBP) sowie des vom Institut der Wirtschaftsprüfer (IDW) herausgegebenen IDW Qualitätssicherungsstandards: Anforderungen an die Qualitätssicherung in der 
Wirtschaftsprüferpraxis (IDW QS 1) – an und unterhält dementsprechend ein umfangreiches Qualitätssicherungssystem, das 
dokumentierte Regelungen und Maßnahmen in Bezug auf die Ein-


