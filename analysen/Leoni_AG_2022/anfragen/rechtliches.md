# Anfrage: rechtliches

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

Antworte ausschließlich mit JSON nach diesem Schema und speichere es als `antworten/rechtliches.json`:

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
Kategorie: Rechtsstreitigkeiten und Eventualverbindlichkeiten

Prüfpunkte:
- Gibt es laufende Verfahren mit möglicherweise wesentlichen finanziellen Folgen?
- Wie hoch sind Rückstellungen und nicht bilanzierte Eventualverbindlichkeiten?
- Gibt es behördliche Untersuchungen (z. B. Kartellrecht, Compliance)?

Relevante Seiten aus dem Geschäftsbericht:

=== Seite 84 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Weitere Indikatoren (inkl. Nichtfinanzielle Konzernerklärung)
Die Schwerpunkte der Compliance Quality Reviews sind:
• Compliance Awareness: Richtlinien, Trainings, Tone from the Top, 
Hinweismanagement, etc.,
• Compliance Kontrollen: Business Partner Prüfungen, Hospitality 
Log, Due Diligence Prozesse, etc.,
• Hochrisikoprozesse: Berücksichtigung von Compliance in den 
Geschäftsprozessen wie Finanzen, Einkauf, HR, Vertrieb, etc. 
und
• Sonderereignisse: Berücksichtigung lokaler Besonderheiten 
wie durchgeführte Sonderuntersuchungen, wesentliche Feststellungen anderer Audits & Reviews, etc.
Auf Basis des durchgeführten Compliance Quality Reviews werden mögliche weitere Compliance Risiken/Risikoszenarien und 
Prozessschwächen identifiziert. Um den jeweiligen identifizierten 
Risiken und Prozessschwächen angemessen begegnen zu können 
bzw. diese weitestgehend zu minimieren, müssen diesen risikominimierende Maßnahmen gegenüberstehen, die im Rahmen der 
Compliance Quality Reviews abgeleitet und entsprechend adressiert werden. Ethics, Risk & Compliance überwacht die Umsetzung 
der Maßnahmen und steht den ausführenden Facheinheiten bei 
Bedarf beratend zur Seite.
Im Berichtsjahr wurden insgesamt an elf LEONI-Standorten
Compliance Quality Reviews durchgeführt.
Angaben nach der EU-Taxonomie-Verordnung (EU-Tax-VO) 
Zur Erreichung von Klimazielen sowie weiterer Nachhaltigkeitsziele 
wurden von der EU-Kommission der European Green Deal und die 
Taxonomie-Verordnung als ein Bestandteil ihres Aktionsplans zur 
Finanzierung von nachhaltigem Wachstum vom 8. März 2018 veröffentlicht. Die angestrebte Neuausrichtung der Finanzströme in 
ökologisch nachhaltige Tätigkeiten muss durch ein gemeinsames 
Verständnis dessen, was ökologisch nachhaltig bedeutet, untermauert werden. Daher sieht die EU-Tax-VO ein einheitliches Klassifizierungssystem für Wirtschaftstätigkeiten vor, die als ökologisch 
nachhaltig eingestuft werden können. Zu diesem Zweck verfolgt 
die EU-Tax-VO sechs Umweltziele (zwei klimabezogene und vier 
weitere Umweltziele).
Hinsichtlich der Berichterstattung für das Geschäftsjahr 2022 
sieht Art. 10 des Delegierten Rechtsakts zu Art. 8 der EU-Tax-VO
Erleichterungsregelungen für die Veröffentlichung der nichtfinanziellen Informationen vor. Für dieses Geschäftsjahr ist aufbauend auf der letztjährigen Ermittlung der taxonomiefähigen 
Wirtschaftstätigkeiten in Bezug auf die ersten beiden Umweltziele 
(Klimaschutz und Anpassung an den Klimawandel) der Anteil der 
mit diesen Tätigkeiten verbundenen Umsatzerlöse, Investitionsausgaben (CAPEX) und Betriebsaufwand (OPEX) am jeweiligen 
Gesamtwert des Konzerns zu überprüfen. Außerdem muss dargelegt werden, inwieweit taxonomiefähige Tätigkeiten von LEONI 
zu einem der Umweltziele beitragen, dabei keines der jeweils 
anderen fünf Umweltziele wesentlich beeinträchtigen sowie die 
sozialen Mindeststandards beachten und somit als taxonomiekonform gelten.
Vorgehen zur Ermittlung relevanter Tätigkeiten anhand einer 
Betroffenheitsanalyse
Zur Ermittlung der für LEONI taxonomiefähigen Wirtschaftstätigkeiten wurden alle Unternehmensaktivitäten gemäß der Tätigkeitsbeschreibungen in Annex I und II des Delegierten Rechtsakts zur 
EU-Tax-VO untersucht. Dabei wurde ein Fokus auf Forschung und 
Entwicklung sowie nicht umsatzgenerierende Tätigkeiten aus den 
Bereichen Immobilien, Fuhrpark und Energieeffizienzmaßnahmen 
gelegt. Anschließend haben wir die identifizierten Wirtschaftstätigkeiten mit den in den Annexen genannten NACE-Codes abgeglichen. 
Hierfür wurde die Expertise der relevanten Fachbereiche eingeholt. 
Da u. a. für bestimmte Zertifizierungen NACE-Codes berücksichtigt 
werden, konnte der Umweltbereich eine grobe Einschätzung (Überprüfung) zu relevanten Tätigkeiten vornehmen.
Auf Basis der vorliegenden Dokumente zu den sechs Umweltzielen der EU-Taxonomie (delegierte Rechtsakte zu den Umweltzielen 1 und 2) wurde eine grundsätzliche Prüfung der Beiträge der 
Geschäftsaktivitäten von LEONI vorgenommen. LEONI sieht seinen 
maßgeblichen Beitrag im Bereich des Klimaschutzes. 
Im Geschäftsjahr 2021 wurde die Fertigung der Hochvolt-Kabelbäume unter die taxonomiefähigen Tätigkeiten (gemäß Annex I
Ziffer 3.6. Herstellung anderer CO2-armer Technologien) eingeordnet mit der Begründung, dass Hochvolt-Bordnetze, die 
für den Anschluss des Elektroantriebs hergestellt und verbaut 
werden, als Enabler direkt und wesentlich zu dieser CO2-armen 
Antriebstechnologie beitragen. Im Berichtsjahr wurde die Fertigung der Hochvolt-Kabelbäume in Anwendung der Ziffer Nr. 37 
Section II der Draft Commission Notice on the interpretation 



=== Seite 100 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
Risiken aus Pensionsverpflichtungen – Die Niedrigzinsphase könnte 
auch Auswirkungen auf die Pensionsfonds von LEONI haben und 
sich in einem erhöhten Zahlungsmittelabfluss zur nach lokalen 
Regelungen vorgeschriebenen Verminderung einer Unterdeckung 
auswirken.
Risiken und Chancen aus der Währungsentwicklung – Hauptsächlich tätigen wir unsere Geschäfte in Euro oder in lokalen Märkten 
in der jeweiligen Landeswährung. Aufgrund der Globalisierung der 
Märkte sind wir jedoch mit Währungsrisiken konfrontiert. In der 
Konzernholding, der LEONI AG, verantwortet die Abteilung Corporate Finance & Treasury in Zusammenarbeit mit einer Währungskommission Risiken im Währungsbereich und berichtet diese an 
das zentrale Risikomanagement. Der Abschluss von Sicherungsgeschäften erfolgt in Abstimmung mit den bestehenden Grundgeschäften bzw. den geplanten Transaktionen. Die Auswahl der 
einzusetzenden Sicherungsinstrumente erfolgt regelmäßig nach 
eingehenden Analysen des abzusichernden Grundgeschäfts. 
Ziel ist, die Einflüsse der Wechselkursschwankungen auf das 
Konzernergebnis zu begrenzen. Zur Sicherung unserer operativen Geschäftstätigkeit nutzen wir neben den eigentlichen 
Sicherungsgeschäften primär die Möglichkeiten des Nettings der 
Fremdwährungspositionen innerhalb des Konzerns. Als weitere 
Maßnahme der Währungssicherung finanzieren wir ausländische 
Tochtergesellschaften überwiegend in der jeweiligen funktionalen 
Währung mit entsprechenden Refinanzierungen in der korrespondierenden Währung. Ökonomische Währungsrisiken ergeben sich 
zudem durch die Auswirkungen auf die preisliche Wettbewerbsfähigkeit einzelner Standorte (Werke) infolge von Veränderungen 
der Währungsrelation. 
Schwankende Währungskurse können für die nicht mit Termingeschäften abgesicherten Umfänge auch zu einem positiven 
Effekt führen.
Compliance 
Risiken aus Compliance Verstößen – Grundsätzlich kann es bei 
Compliance Verstößen zu erheblichen Bußgeldern, Reputationsverlusten und Schadensersatzansprüchen kommen. Je nach Land 
sind auch Haftstrafen für Führungskräfte und beteiligte Mitarbeiter*innen möglich. Mit einem effektiven Compliance Management 
System vermindert LEONI diese Risiken aus Rechts- und Richtlinienverstößen.
Risiken aus Korruption – Angesichts der weltweiten Geschäftstätigkeit von LEONI und insbesondere der Tatsache, dass Korruption und Erpressung in bestimmten Ländern, in denen LEONI tätig 
ist, weit verbreitet sind, könnten sich die von LEONI ergriffenen 
Compliance Maßnahmen dennoch als unzureichend erweisen, um 
rechtswidriges Verhalten zu verhindern oder aufzudecken.
Risiken aus dem Kartellrecht – LEONI unterliegt der kartellrechtlichen Regulierung in der EU und anderer Rechtsordnungen und 
ist daher Risiken in Bezug auf die Einhaltung dieser Vorschriften 
sowie die damit verbundenen Durchsetzungsmaßnahmen und Entschädigungen an private Parteien im Falle der Nichteinhaltung 
ausgesetzt. Die Feststellung eines Verstoßes gegen das Kartellrecht könnte negative Auswirkungen auf LEONI haben.
Wie bereits im Vorjahr berichtet, wurden seit Oktober 2011 in den 
USA und Kanada mehrere Zivilverfahren in Form von Sammelklagen 
und sonstigen Klagen gegen LEONI und weitere Bordnetzhersteller 
wegen angeblicher Verstöße gegen das Kartellrecht eingeleitet. 
Zwischenzeitlich sind sämtliche Verfahren in den USA durch Vergleich erledigt, es gab im Berichtsjahr auch keine Aktivitäten mehr 
zu außergerichtlich geltend gemachten Ansprüchen. Das verbliebene Verfahren in einer Provinz in Kanada ruht seit 2014. LEONI 
geht nach Einschätzung der dortigen Rechtsanwälte davon aus, 
dass sich dieses Verfahren durch den Abschluss in anderen Provinzen erledigt hat. Der formale Abschluss des Verfahrens steht 
jedoch noch immer aus. 
Im Januar 2022 haben im Zuge von Ermittlungen des Bundeskartellamts (BKartA) gegen verschiedene Kabelhersteller und 
weitere branchennahe Gesellschaften auch an Standorten 
der LEONI-Gruppe Durchsuchungen stattgefunden. Grund für 
die Durchsuchungen ist der Verdacht, dass Kabelhersteller die 
Berechnung branchenüblicher Metallzuschläge in Deutschland 
miteinander koordiniert haben sollen. LEONI kooperiert mit den 
Behörden und hat unmittelbar eine interne Untersuchung der Vorwürfe eingeleitet. Derzeit haben sich keine hinreichenden Anhaltspunkte für Verstöße ergeben, die die Verurteilung zu einer Geldbuße wahrscheinlich erscheinen lassen könnten. Insbesondere gibt 
es derzeit keine Belege für Absprachen/Abstimmungen in den letzten fünf Jahren. Gleichzeitig gibt es Ansatzpunkte für eine aussichtsreiche Verteidigung gegen die derzeit bekannten Vorwürfe 
des Bundeskartellamts. Da sich das BKartA-Verfahren in einem 
sehr frühen Stadium befindet, kann derzeit noch keine Aussage 
über dessen Ausgang getroffen werden.



=== Seite 101 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Risiko- und Chancenbericht
Risiken aus Betrug (Fake-CEO Fraud) – Wie viele andere Unternehmen ist auch LEONI den Risiken des internen und externen 
Betrugs, insbesondere des Diebstahls von Geldern, ausgesetzt. 
Wie berichtet wurde LEONI im August 2016 Opfer betrügerischer 
Handlungen unter Verwendung gefälschter Dokumente und Identitäten sowie Nutzung elektronischer Kommunikationswege. In der 
Folge wurden insgesamt circa 40 Mio. € des Unternehmens auf 
Zielkonten im Ausland transferiert. Im Berichtsjahr hat der Vorstand die Aufarbeitung des Betrugsfalls auf verschiedenen Ebenen weiter vorangetrieben und laufend überwacht. Dazu gehörte 
die Kooperation mit nationalen Ermittlungsbehörden, um Täter 
ihrer strafrechtlichen Verantwortung zuzuführen, sowie die 
Geltendmachung von zivilrechtlichen Ansprüchen aufgrund möglicher Pflichtverletzungen ehemaliger Mitarbeiter*innen. Letzteres 
erfolgt korrespondierend zu geltend gemachten Ansprüchen des 
Aufsichtsrats in Bezug auf ein ehemaliges Mitglied des Vorstands. 
Die ergriffenen Maßnahmen lassen sich wie folgt zusammenfassen:
• Ermittlungen und Asset Tracing: Die Ermittlungsmaßnahmen der 
Behörden in einem der beteiligten Länder dauern noch an, während die Behörden in einem anderen Land die Ermittlungsmaßnahmen mangels Erfolgsaussichten nicht weitergeführt haben. 
LEONI unterstützt die Behörden weiterhin bei der Sachverhaltsermittlung und -aufklärung. Die Maßnahmen zur Wiedererlangung 
der Vermögenswerte wurden bereits im Jahr 2021 aufgrund nicht 
vorhandener Ansätze und Erfolgsaussichten eingestellt. 
• Geltendmachung von Ersatzansprüchen: Auf der Grundlage 
einer anwaltlichen Stellungnahme hat der Vorstand weitere 
Ersatzansprüche für den der LEONI AG entstandenen Schaden 
geltend gemacht und meldete den Betrugsfall den D&O-Versicherern der LEONI AG. Die Geltendmachung und Durchsetzung 
von Ansprüchen gegen Mitarbeiter*innen dauern an. Im Jahr 
2021 hatte LEONI ein erstinstanzliches Urteil in Rumänien gegen 
den ehemaligen Geschäftsführer erwirkt, das dessen Haftung 
für den wesentlichen Teil des Schadens aus dem Betrugsfall 
feststellt. Gegen das Urteil wurde seitens des Beklagten und 
eines in der ersten Instanz nicht zugelassenen Nebenintervenienten erfolgreich Berufung eingelegt und das Verfahren an 
das Gericht der ersten Instanz zurückverwiesen. Aussagen zu 
Verlauf und Erfolgsaussichten sind noch nicht möglich. 
• Versicherungsleistungen: Wie ebenfalls berichtet, betreibt 
LEONI im Zusammenhang mit dem Betrugsfall aus dem Jahre 
2016 mit externer Unterstützung die Geltendmachung und 
Durchsetzung von Ansprüchen gegen Mitarbeitende. LEONI 
konnte im Jahr 2017 einen Betrag von 5 Mio. € im Rahmen der 
bestehenden Vertrauensschadensversicherung erlangen. LEONI 
hat weitergehende Versicherungsansprüche gegen den Vertrauensschadensversicherer geltend gemacht. Die Prüfung und 
Durchsetzung der Ansprüche dauern an. Aussagen zu Verlauf 
und Erfolgsaussichten sind noch nicht möglich.
Risiken und Chancen aus gescheitertem Verkauf BG AM – STARK 
hat im Dezember 2022 den Vollzug des im Mai 2022 unterschriebenen Kaufvertrags zur Veräußerung der Business Group Automotive Cable Solutions an STARK überraschend verweigert. LEONI 
hat sich nach sorgfältiger Prüfung aller juristischen Optionen entschieden, STARK vor einem Schiedsgericht auf Erfüllung des Kaufvertrags zu verklagen. Da aus Sicht von LEONI keine vertragliche 
Grundlage für die Verweigerung des Vollzugs besteht, verhält sich 
STARK nach Auffassung von LEONI vertragsbrüchig. Zum jetzigen 
frühen Zeitpunkt ist noch nicht hinreichend konkret, wie sich das 
Verfahren entwickeln wird. Der Ausgang des Verfahrens ist daher 
aus heutiger Sicht nicht abschließend beurteilbar.
Risiken aus Exportkontrolle und Zoll – Politische oder regulatorische Änderungen z. B. bei Exportkontrollvorschriften, Embargomaßnahmen oder Zollbestimmungen, können unsere Geschäftstätigkeit beeinflussen und unsere Finanz- und Ertragslage 
beeinträchtigen. Bei Verstößen gegen diese Regulatorien kann 
es zu Strafzahlungen, Sanktionen sowie Reputationsschäden 
kommen. Wir achten auf die konsequente Einhaltung der entsprechenden Bestimmungen und beobachten insbesondere 
die Entwicklungen der Sanktionen gegen Russland sowie die 
russischen Gegensanktionen sehr genau. Dazu sind die Verantwortlichkeiten und die Prozesse in Bezug auf die Einhaltung 
von Exportkontrollvorschriften und Embargomaßnahmen in einer 
Konzern-Richtlinie festgelegt und für die Überwachung der Prozesse in den Ländern Exportkontroll-Koordinatoren benannt, die 
regelmäßig geschult werden.
Protektionistische Maßnahmen, Handelskriege oder Sanktionen 
können die Geschäftstätigkeit von LEONI beeinträchtigen. Die 
Zunahme von regionalen oder internationalen Handelshemmnissen 
einschließlich Antidumping Zöllen sowie der Rückzug von Staaten 
aus bi- und multilateralen Handelsabkommen können sich negativ 
auf das weltwirtschaftliche Umfeld auswirken und damit zu einer 
geringeren Nachfrage nach den Produkten von LEONI führen. Da-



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



=== Seite 170 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Ergebnisverwendung
Nachdem es im Geschäftsjahr 2022 im handelsrechtlichen Jahresabschluss der LEONI AG zu einem Bilanzverlust kam, wird der nach 
dem deutschen HGB und dem Aktiengesetz (AktG) ermittelte 
Bilanzverlust von 918.827 T€ auf das neue Geschäftsjahr vorgetragen.
28 | Erfolgsunsicherheiten und sonstige
Verpflichtungen 
Verpflichtungen aus Leasingverträgen
Zu den nicht bilanzierten Eventualverpflichtungen aus Leasingverhältnissen verweisen wir auf Textziffer 20.
Bestellobligo
Am Bilanzstichtag bestanden Bestellobligos für Sachanlagen 
und immaterielle Vermögenswerte in Höhe von 13.923 T€ (Vorjahr: 
50.030 T€). 
Rechtsstreitigkeiten, Schadensersatzansprüche und Eventualverbindlichkeiten
Einzelne LEONI-Gesellschaften sind in Rechtsstreitigkeiten 
involviert oder könnten in weitere Rechtsstreitigkeiten involviert 
werden. Diese können Schadenersatzforderungen oder andere 
Ansprüche nach sich ziehen. Für derartige Forderungen und 
Ansprüche werden angemessene Beträge und ggfs. Forderungen 
gegenüber Versicherungsträgern bilanziell berücksichtigt.
Wie berichtet, wurden seit Oktober 2011 in den USA und Kanada 
mehrere Zivilverfahren in Form von Sammelklagen und sonstigen Klagen gegen LEONI und weitere Bordnetzhersteller wegen 
angeblicher Verstöße gegen das Kartellrecht eingeleitet. Seit 2017 
wurden diese Verfahren durch Abweisung oder Vergleich ohne 
Anerkennung einer Schuld abgeschlossen. Zuletzt war noch ein 
Verfahren in einer kanadischen Provinz anhängig. Das verbliebene 
Verfahren ruht seit 2014. LEONI geht nach Einschätzung dortiger 
Rechtsanwälte davon aus, dass sich dieses Verfahren durch den 
Abschluss in anderen Provinzen erledigt hat. Eine entsprechende 
Anordnung steht jedoch noch aus.
Im Januar 2022 haben im Zuge von Ermittlungen des Bundeskartellamts (BKartA) gegen verschiedene Kabelhersteller und 
weitere branchennahe Gesellschaften auch an Standorten 
der LEONI-Gruppe Durchsuchungen stattgefunden. Grund für 
die Durchsuchungen ist der Verdacht, dass Kabelhersteller die 
Berechnung branchenüblicher Metallzuschläge in Deutschland 
miteinander koordiniert haben sollen. LEONI kooperiert mit den 
Behörden und prüft die Vorwürfe. Da sich das BKartA-Verfahren
in einem sehr frühen Stadium befindet, kann derzeit noch keine 
Aussage über dessen Ausgang getroffen werden. Im Ergebnis
kam der Vorstand zu der Einschätzung, dass sich bis zum Zeitpunkt der Aufstellung des Konzernabschlusses keine hinreichenden Anhaltspunkte für Verstöße ergeben haben und somit die 
Verurteilung zu einer einer Geldbuße allenfalls möglich, aber nicht 
wahrscheinlich ist. 
In Bezug auf eine behauptete Rechtsverletzung im Zusammenhang 
mit der Übernahme von Mitarbeitenden in Frankreich machte ein 
Kläger ursprünglich einen Schaden in Höhe von 12 Mio. € geltend. 
Das Verfahren richtet sich primär gegen eine Gesellschaft, die 
Bestandteil der Business Group Industrial Solutions (BG IN) war 
und im Berichtsjahr an einen neuen Eigentümer veräußert wurde. 
Formal sind allerdings auch die LEONI AG und eine Gesellschaft 
der Division Wiring Systems beklagt. Das zuständige Gericht hat 
in Frankreich die Klage durch Urteil im Januar 2021 in allen Punkten 
abgewiesen. Der Kläger hat Berufung eingelegt und seine Forderung gleichzeitig auf 4,2 Mio. € reduziert. Auch diese hat LEONI 
erfolgreich abwehren können. Die Entscheidung ist allerdings noch 
nicht rechtskräftig. 
Wie ebenfalls bereits in den Vorjahren berichtet, betreibt LEONI 
im Zusammenhang mit dem Betrugsfall aus dem Jahre 2016 mit 
externer Unterstützung die Geltendmachung und Durchsetzung 
von Ansprüchen gegen Mitarbeitende. LEONI konnte im Jahr 
2017 einen Betrag von 5 Mio. € im Rahmen der bestehenden Vertrauensschadensversicherung erlangen. LEONI hat weitergehende 
Versicherungsansprüche gegen den Vertrauensschadensversicherer geltend gemacht. Die Prüfung und Durchsetzung der 
Ansprüche dauern an. Aussagen zu Verlauf und Erfolgsaussichten 
sind noch nicht möglich. Aktuell gibt es allerdings Bestrebungen,
in diesem Zusammenhang zu einer vergleichsweisen Lösung zu 
kommen.
Darüber hinaus sind Klagen oder Gerichtsverfahren, die einen 
erheblichen Einfluss auf die wirtschaftliche Lage von LEONI haben, 
weder anhängig gewesen noch derzeit anhängig.



=== Seite 174 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Nettoergebnisse der Finanzinstrumente
Nach Bewertungskategorien gemäß IFRS 9 stellen sich die Nettoergebnisse der Finanzinstrumente wie folgt dar:
T€ 2022 2021
Finanzielle Vermögenswerte zu fortgeführten Anschaffungskosten (AC) 20.418 23.867
Finanzielle Vermögenswerte und finanzielle Verbindlichkeiten erfolgswirksam zum beizulegenden Zeitwert (FVTPL) -35.939 -28.023
Finanzielle Verbindlichkeiten zu fortgeführten Anschaffungskosten (AC) 11 -8.114
Summe -15.510 -12.270
Saldierung von Finanzinstrumenten
LEONI hielt derivative Vermögenswerte und derivative Verbindlichkeiten gegenüber verschiedenen Kreditinstituten, die die 
Saldierungskriterien des IAS 32.42 nicht erfüllen. Entsprechend 
wurden diese derivativen Finanzinstrumente separat in der Bilanz 
ausgewiesen. Die abgeschlossenen Rahmenverträge beinhalten 
jedoch Aufrechnungsvereinbarungen im Insolvenzfall. 
Folgende Übersicht zeigt die entsprechenden Werte: 
31.12.2022 T€
Bruttowerte SaldierungNettowerte
Aufrechnungsvereinbarungen
Nettowerte
Sonstige finanzielle
Vermögenswerte
Derivate 24.661 0 24.661 -7.254 17.407
Sonstige finanzielle
Verbindlichkeiten
Derivate -9.088 0 -9.088 7.254 -1.834
31.12.2021 
Sonstige finanzielle
Vermögenswerte
Derivate 4.243 0 4.243 -3.261 982
Sonstige finanzielle
Verbindlichkeiten
Derivate -15.260 0 -15.260 3.261 -11.999
Cashflow Hedge Rücklage
Die nachfolgende Tabelle zeigt die Entwicklung der Cashflow 
Hedge Rücklage innerhalb des Konzerneigenkapitals:
T€
Cashflow
Hedge 
Rücklage 
davon: 
Absicherung
von Währungsrisiken
davon: 
Absicherung
von Zinsrisiken
01.01.2022 -763 982 -1.745
Wertveränderung des
Sicherungsgeschäfts aus:
Absicherung von Umsätzen, Umsatzkosten, Investitionen in Anlagevermögen sowie der variablen Verzinsung des Schuldscheindarlehens 22.254 13.027 9.227
Umgliederung in die GuV -9.044 -9.044
Steuereffekt -2.637 -2.637
31.12.2022 9.810 2.328 7.482
01.01.2021 3.014 6.366 – 3.352
Wertveränderung des
Sicherungsgeschäfts aus:
Absicherung von Umsätzen, Umsatzkosten, Investitionen in Anlagevermögen sowie der variablen Verzinsung des Schuldscheindarlehens 4.562 2.955 1.607
Umgliederung in die GuV -10.161 -10.161
Steuereffekt 1.822 1.822
31.12.2021 -763 982 -1.745
Die zugrundeliegenden Sicherungsgeschäfte werden in den 
Abschnitten Währungs- und Zinsrisiken beschrieben.
Kreditrisiko 
Das Ausfallrisiko entsteht aus Guthaben bei Banken und Finanzinstitutionen, den vertraglichen Cashflows aus Schuldtiteln, 
derivativen Finanzinstrumenten mit positivem Marktwerkt sowie 
vor allem aus ausstehenden Forderungen aus Lieferungen und 
Leistungen und Vertragsvermögenswerten.
Alle Kunden, die mit dem Konzern Geschäfte auf Kreditbasis 
abschließen, werden einer Bonitätsprüfung unterzogen. Die regelmäßige Analyse des Forderungsbestands und der Forderungsstruktur ermöglicht eine laufende Überwachung des Risikos. Das 
Debitorenmanagement ist dezentral organisiert und unterliegt 
den Vorgaben einer Richtlinie zum konzernweiten Debitorenmanagement.
Folgende Tabelle zeigt die regionale Aufteilung der Kundenforderungen:
in Prozentpunkten 2022 2021
EMEA 70 59
davon: Deutschland 25 15
Frankreich 19 10
Belgien 6 2
Rumänien 6 3
Marokko 5 3
Übrige 9 26
Asien 17 28
davon: China 16 24
Indien 1 2
Übrige 1 2
Amerika 12 13
davon: USA 9 9
Übrige 3 4



=== Seite 179 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Konzernanhang > Erläuterungen
Die Sicherungsinstrumente, die LEONI in Sicherungsbeziehungen 
designiert hat, hatten folgende Auswirkungen auf die Bilanz:
Devisentermingeschäft 2022 T€ Nominalwert Buchwert
Wertänderung
zur Ermittlung
von Ineffektivitäten
kurz- oder langfristige sonstige
finanzielle Vermögenswerte 276.266 11.605 
13.027
kurz- oder langfristige sonstige
finanzielle Verbindlichkeiten 109.466 -7.052 
Devisentermingeschäft 2021 
kurz- oder langfristige sonstige
finanzielle Vermögenswerte 113.082 2.771 
2.955
kurz- oder langfristige sonstige
finanzielle Verbindlichkeiten 119.739 -2.869 
Die beizulegenden Zeitwerte von Devisentermingeschäften wurden auf Basis von aktuellen, am Markt beobachtbaren Referenzkursen unter Berücksichtigung der Terminauf- bzw. abschläge 
bestimmt. Dem Nichterfüllungsrisiko der Geschäftspartner als 
auch dem Nichterfüllungsrisiko des Konzerns trägt LEONI durch die 
Ermittlung von Berichtigungswerten, sogenannten „Credit Value 
Adjustments“ (CVA) oder „Debt Value Adjustments“ (DVA), auf 
Basis eines Auf-/Abschlagsverfahrens Rechnung.
Die gesicherten Grundgeschäfte hatten folgende Auswirkungen 
auf die Bilanz: 
T€
Wertveränderung zur Ermittlung der Ineffektivität Cashflow Hedge Rücklage 
2022 2021 2022 2021
Absicherung von Umsätzen, 
Umsatzkosten und Investitionen in Anlagevermögen
12.208 3.065 2.328 982 
2022 
 Nominalwert in T€ Durchschnittliche Sicherungskurse
Restlaufzeit 
bis 6 Monate
Restlaufzeit 
6 Monate bis 1 Jahr
Restlaufzeit 
1 bis 2 Jahre Summe Kauf Verkauf
Aktiva Währungssicherungskontrakte 168.063 103.113 5.090 276.266
Devisentermingeschäfte
EUR-GBP 4.366 8.257 5.090 17.713 0,90 0,89
EUR-RON 80.577 46.936 127.513 5,21
EUR-TND 16.124 7.943 24.066 3,47
USD-MXN 64.664 39.330 103.995 21,37
Sonstige 2.332 647 2.979
Passiva Währungssicherungskontrakte 69.986 39.480 109.466
Devisentermingeschäfte
EUR-GBP 13.505 13.833 27.339 0,87
EUR-EGP 12.489 7.410 19.899 22,99
EUR-TND 32.726 11.585 44.311 3,31
EUR-USD 11.266 6.651 17.917 1,01
2021 
Aktiva Währungssicherungskontrakte 105.375 7.706 113.081
Devisentermingeschäfte
EUR-EGP 12.975 3.550 16.525 20,70
EUR-GBP 11.021 4.156 15.177 0,87
EUR-RON 61.402 61.402 5,01
EUR-TND 19.491 19.491 3,35
Sonstige 486 486
Passiva Währungssicherungskontrakte 83.028 36.710 119.738
Devisentermingeschäfte
EUR-GBP 7.304 7.304 0,86
EUR-RON 16.259 16.259 5,06
EUR-USD 14.844 4.120 18.964 1,21
EUR-MXN 50.094 13.795 63.889 20,74
Sonstige 10.786 2.536 13.322



=== Seite 194 ===

Brief an die Aktionär*innen Unternehmensinformationen Zusammengefasster Lagebericht Konzernabschluss Zusatzinformationen
Bestätigungsvermerk des unabhängigen Abschlussprüfers
Die Angaben der gesetzlichen Vertreter zu den Rückstellungen 
für drohende Verluste aus belastenden Kundenverträgen sind
in Ziffer 1 „Konsolidierungsgrundsätze und Zusammenfassung 
wesentlicher Bilanzierungs- und Bewertungsmethoden“ 
(Abschnitte „Sonstige Rückstellungen“ sowie „Wesentliche 
Ermessensentscheidungen, Schätzungen und Annahmen“) und 
Ziffer 25 „Rückstellungen“ des Konzernanhangs enthalten.
b) Im Rahmen unserer risikoorientierten Prüfung haben wir insbesondere das methodische Vorgehen zur Ermittlung der Rückstellungen für drohende Verluste aus belastenden Kundenverträgen kritisch gewürdigt und dabei beurteilt, inwieweit das 
Vorgehen durch Subjektivität, Komplexität oder sonstige inhärente Risikofaktoren beeinflussbar ist. In diesem Zusammenhang haben wir untersucht, ob die allgemeinen Ansatz- und 
Bewertungsvorschriften für Rückstellungen einschließlich 
der diese weiter konkretisierenden Kriterien des IAS 37.66 ff. 
angewendet wurden. Bei unserer Auseinandersetzung mit dem 
Prozess zur Ermittlung der Rückstellungen für drohende Verluste aus belastenden Kundenverträgen haben wir die Kontrollen hinsichtlich Gestaltung und Implementierung geprüft. 
Auf Basis einer repräsentativen Stichprobenauswahl haben wir 
für einzelne Projekte die von den gesetzlichen Vertretern vorgenommenen Ermessensentscheidungen beurteilt. Dabei haben 
wir eine kritische Durchsicht der zugrunde liegenden Verträge 
und Vereinbarungen vorgenommen und nachvollzogen, ob darin 
enthaltene Regelungen bei der Ermittlung der Rückstellungen 
berücksichtigt wurden. Darüber hinaus haben wir die aktuellen Projektinformationen (Planerlöse und -kosten) anhand 
einer Befragung von Projektverantwortlichen analysiert und 
plausibilisiert. Die getroffenen Einschätzungen und Annahmen 
haben wir auf Basis der gewonnenen Erkenntnisse und unter 
Berücksichtigung historischer Finanzdaten und externer 
Marktprognosen gewürdigt. Hierbei haben wir die Berechnung 
der Rückstellungen mit den Vertrags- und Planungsdaten 
abgestimmt. 
Sonstige Informationen 
Die gesetzlichen Vertreter bzw. der Aufsichtsrat sind für die sonstigen Informationen verantwortlich. Die sonstigen Informationen 
umfassen:
• den Bericht des Aufsichtsrats,
• die in Abschnitt 5.4 des zusammengefassten Lageberichts enthaltene nichtfinanzielle Konzernerklärung nach §§ 315b und 315c 
HGB,
• die zusammengefasste Erklärung zur Unternehmensführung 
nach §§ 289f und 315d HGB einschließlich der darin enthaltenen 
weiteren Berichterstattung über Corporate Governance, auf die 
in Abschnitt 1.7 des zusammengefassten Lageberichts Bezug 
genommen wird,
• die im Abschnitt „6.5. Stellungnahme zur Angemessenheit und 
Wirksamkeit des Internen Kontroll- und RisikomanagementSystems“ des zusammengefassten Lageberichts enthaltenen 
und als ungeprüft gekennzeichneten Angaben,
• die Versicherung der gesetzlichen Vertreter nach § 297 Abs. 2 
Satz 4 HGB bzw. nach § 315 Abs. 1 Satz 5 HGB zum Konzernabschluss und zum zusammengefassten Lagebericht und
• alle übrigen Teile des veröffentlichten Geschäftsberichts,
• aber nicht den Konzernabschluss, nicht die inhaltlich geprüften 
Angaben im zusammengefassten Lagebericht und nicht unseren 
dazugehörigen Bestätigungsvermerk.
Der Aufsichtsrat ist für den Bericht des Aufsichtsrats verantwortlich. Für die Erklärung nach § 161 AktG zum Deutschen Corporate 
Governance Kodex, die in der zusammengefassten Erklärung 
zur Unternehmensführung enthalten ist, sind die gesetzlichen 
Vertreter und der Aufsichtsrat verantwortlich. Im Übrigen sind 
die gesetzlichen Vertreter für die sonstigen Informationen verantwortlich. 
Unsere Prüfungsurteile zum Konzernabschluss und zum 
zusammengefassten Lagebericht erstrecken sich nicht auf die 
sonstigen Informationen, und dementsprechend geben wir weder 
ein Prüfungsurteil noch irgendeine andere Form von Prüfungsschlussfolgerung hierzu ab.
Im Zusammenhang mit unserer Prüfung haben wir die Verantwortung, die oben genannten sonstigen Informationen zu lesen und 
dabei zu würdigen, ob die sonstigen Informationen
• wesentliche Unstimmigkeiten zum Konzernabschluss, zu den 
inhaltlich geprüften Angaben des zusammengefassten Lageberichts oder zu unseren bei der Prüfung erlangten Kenntnissen 
aufweisen oder
• anderweitig wesentlich falsch dargestellt erscheinen.


