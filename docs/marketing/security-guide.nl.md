# Ransomware en datalekken: een praktische gids voor organisaties

**Wat aanvallers echt tegenhoudt, in de volgorde waarin je het aanpakt.**

De meeste organisaties die door ransomware of een datalek worden getroffen, waren geen doelwit omdat ze belangrijk waren. Ze werden geraakt omdat er iets makkelijk te vinden was: een login zonder tweestapsverificatie, een VPN die een update had gemist, een testserver waar niemand meer aan dacht. Aanvallers scannen dagelijks het hele internet op zulke openingen, volledig automatisch. Klein zijn beschermt je niet. Wat wel helpt: moeilijker binnen te komen zijn dan de organisatie naast je.

Het goede nieuws is dat een korte lijst maatregelen de meeste van deze aanvallen tegenhoudt, en dat die vooral aandacht kost, niet veel geld. Deze gids geeft je die lijst, met wat het meeste verschil maakt bovenaan, en vertelt je wat je in de eerste uren doet als het toch misgaat.

---

## Hoe aanvallers binnenkomen

In onderzoeken naar incidenten komen steeds dezelfde ingangen terug:

1. **Gestolen of geraden wachtwoorden.** Wachtwoorden lekken uit bij andere hacks, worden buitgemaakt met phishing of worden op meerdere plekken gebruikt. Zonder tweestapsverificatie is één wachtwoord genoeg om in te loggen op e-mail, de VPN of een beheerportaal in de cloud.
2. **Systemen op internet die niet zijn bijgewerkt.** VPN-servers, firewalls, remote-desktopservers, tools voor bestandsoverdracht en webapplicaties met een bekende kwetsbaarheid. Zodra zo'n lek bekend wordt, misbruiken aanvallers het vaak al binnen een paar dagen.
3. **Phishing.** Een e-mail die iemand zijn wachtwoord laat invullen op een nep-inlogpagina, een inlogverzoek laat goedkeuren of een bestand laat openen dat malware installeert.
4. **Vergeten systemen.** Een oude website, een testomgeving, een open database of een opslagbucket die ooit voor een project is aangemaakt en nooit is opgeruimd. Wat je niet kent, werk je ook niet bij.
5. **Leveranciers.** Een IT-dienstverlener, softwareleverancier of partner met toegang tot jouw systemen. Hun hack wordt de jouwe.

Eenmaal binnen nemen aanvallers meestal de tijd. Ze zoeken beheerdersaccounts, kopiëren je gegevens en wissen of versleutelen je back-ups voordat ze de ransomware starten. Daarom is ransomware tegenwoordig bijna altijd ook een datalek: zelfs als je alles kunt terugzetten, dreigen ze te publiceren wat ze hebben meegenomen.

---

## De tien maatregelen die het meeste uitmaken

### Deze week

**1. Zet tweestapsverificatie aan op alles wat vanaf internet bereikbaar is.**
Begin met e-mail, toegang op afstand (VPN, remote desktop), beheerportalen in de cloud en je boekhoud- en bankpakket. Kies liever een authenticator-app, een passkey of een hardwaresleutel dan sms. Gebruik voor beheerdersaccounts methoden die niet te phishen zijn, zoals passkeys of beveiligingssleutels.

*Check:* kan iemand, waar dan ook, op een van je systemen inloggen met alleen een wachtwoord? Zo ja, dan is dat je eerste klus.

**2. Zoek uit wat je allemaal op internet hebt staan.**
Maak een lijst van elk domein, subdomein, IP-adres en elke dienst die van buitenaf bereikbaar is: websites, mailservers, VPN's, portalen, testomgevingen. Vraag het na bij je IT-dienstverlener en je webbureau, en kijk welke subdomeinen in de openbare certificaatregisters staan (crt.sh laat ze gratis zien). Wat je niet kent, kun je niet beschermen.

*Check:* is er iemand in je organisatie verantwoordelijk voor deze lijst, en wanneer is hij voor het laatst bijgewerkt?

**3. Werk systemen die aan internet hangen als eerste bij, en snel.**
Niet alles kan tegelijk worden bijgewerkt. Zet VPN's, firewalls, tools voor toegang op afstand, mailservers en webapplicaties bovenaan. Wordt er een kritieke kwetsbaarheid in een van die systemen bekend, behandel dat dan als urgent: dagen, geen weken. De Amerikaanse overheidsdienst CISA houdt een gratis, openbare lijst bij van kwetsbaarheden die op dit moment actief worden misbruikt (de Known Exploited Vulnerabilities-catalogus). Staat iets wat jij gebruikt op die lijst? Werk het vandaag nog bij.

*Check:* wie hoort het als er een kritieke update voor je firewall of VPN verschijnt, en hoe snel wordt die geïnstalleerd?

### Deze maand

**4. Maak back-ups waar ransomware niet bij kan.**
Aanvallers gaan als eerste op zoek naar je back-ups om ze te wissen. Volg de 3-2-1-regel: drie kopieën van je gegevens, op twee verschillende soorten opslag, waarvan één offline of onveranderbaar (een back-up die een vaste periode niet kan worden gewijzigd of verwijderd, zelfs niet door een beheerder). Houd de beheeraccounts voor je back-ups gescheiden van je gewone accounts, met hun eigen tweestapsverificatie.

*Check:* wanneer heb je voor het laatst een volledig systeem teruggezet vanuit een back-up, en hoe lang duurde dat? Een back-up die je nooit hebt teruggezet, is een hoop, geen plan.

**5. Beperk beheerdersrechten.**
Het dagelijkse werk hoort te gebeuren op accounts zonder beheerdersrechten. Geef beheerrechten alleen aan wie ze echt nodig heeft, geef die mensen een apart beheeraccount, en verwijder accounts van vertrokken medewerkers op hun laatste werkdag. Doe hetzelfde voor leveranciers: hun toegang hoort persoonlijk te zijn, beperkt tot wat ze nodig hebben, en beveiligd met tweestapsverificatie.

*Check:* hoeveel mensen kunnen instellingen wijzigen in je e-mailomgeving, je cloudomgeving of bij je domeinregistratie? Kun je ze allemaal noemen?

**6. Beveilig je e-maildomein.**
Stel SPF, DKIM en DMARC in voor al je domeinen, ook voor domeinen waar je geen e-mail vanaf verstuurt. Deze drie DNS-records vertellen andere mailservers welke e-mails echt van jou komen, zodat criminelen niet zomaar facturen of betaalverzoeken uit jouw naam kunnen sturen. Zet DMARC op het beleid "reject" zodra je eigen e-mail de controles doorstaat.

*Check:* zoek je domein op in een gratis DMARC-checker. Staat er "p=none" of wordt er geen record gevonden, dan beschermt het je nog niet.

### Dit kwartaal

**7. Train mensen om te melden, niet alleen om te herkennen.**
Geen enkele training houdt elke phishingmail tegen. Belangrijker is dat mensen verdachte berichten snel en zonder angst melden, ook als ze al hebben geklikt. Een melding binnen tien minuten kan een aanval stoppen; een week stilte meestal niet. Maak melden een kwestie van één klik, bedank mensen die het doen, en straf nooit iemand voor een eerlijke fout.

**8. Schrijf een incidentplan van één pagina.**
Wie beslist, wie belt wie, en wat wordt als eerste uitgezet? Noteer de telefoonnummers van je IT-dienstverlener, je cyberverzekeraar, een gespecialiseerd incident-responsbedrijf en je advocaat, en bewaar er een geprinte versie van: bij een ransomware-aanval kunnen je e-mail en bestanden onbereikbaar zijn. Oefen het plan één keer per jaar met een korte tabletop-oefening (een scenario samen rond de tafel doorlopen).

**9. Ken je wettelijke meldplichten.**
- **Datalek met persoonsgegevens (AVG):** meld een datalek dat risico's oplevert voor mensen binnen 72 uur nadat je het ontdekt bij de Autoriteit Persoonsgegevens, en informeer de betrokkenen zelf als het risico hoog is.
- **Cyberbeveiligingswet (NIS2):** valt je organisatie onder de Cyberbeveiligingswet, dan geldt bij een significant incident een vroegtijdige waarschuwing binnen 24 uur, een melding binnen 72 uur en een eindrapport binnen een maand. Onder deze wet is je bestuur verantwoordelijk voor het goedkeuren van en toezicht houden op je beveiligingsmaatregelen.
- **Klanten en contracten:** veel contracten verplichten je om klanten binnen een bepaalde termijn over incidenten te informeren. Controleer je belangrijkste contracten nu, niet tijdens een incident.

**10. Test regelmatig van buitenaf.**
Je systemen veranderen elke week: nieuwe websites, nieuwe clouddiensten, nieuwe softwareversies, nieuw ontdekte kwetsbaarheden. Een test van één keer per jaar laat één moment zien. Regelmatig testen van buitenaf laat zien wat een aanvaller vandaag ziet, voordat hij er iets mee doet.

---

## Als het toch gebeurt: de eerste uren

1. **Koppel los, zet niet uit.** Haal getroffen systemen van het netwerk (kabel eruit, wifi uit), maar laat ze aanstaan. Het geheugen en de logbestanden bevatten bewijs dat onderzoekers nodig hebben.
2. **Haal snel hulp.** Neem contact op met je IT-dienstverlener, je cyberverzekeraar (veel verzekeraars hebben een 24/7 incidentlijn en eisen dat je hen eerst belt) en zo nodig een gespecialiseerd incident-responsbedrijf.
3. **Bescherm je back-ups.** Koppel back-upsystemen los als ze nog intact zijn, en wijzig vanaf een schoon apparaat de wachtwoorden van back-up- en beheeraccounts.
4. **Communiceer via een veilig kanaal.** Ga ervan uit dat je e-mail wordt meegelezen. Bel, of gebruik een aparte berichtengroep.
5. **Start de klok voor de meldplichten.** Noteer wanneer je het incident ontdekte. De termijn van 72 uur onder de AVG, en de vroegtijdige waarschuwing binnen 24 uur onder de Cyberbeveiligingswet als die op jou van toepassing is, gaan vanaf dat moment lopen.
6. **Doe aangifte bij de politie.** Aangifte helpt het onderzoek, en je verzekeraar vraagt er vaak om.
7. **Zoek naar een gratis decryptietool.** Het No More Ransom-project (nomoreransom.org) van politie en beveiligingsbedrijven biedt gratis tools om bestanden te ontsleutelen voor veel soorten ransomware.
8. **Denk goed na voordat je betaalt.** Betalen geeft geen garantie dat je je gegevens terugkrijgt of dat ze niet worden gepubliceerd, en het maakt je een doelwit dat betaalt. Overleg met je verzekeraar, advocaat en incident-responders voordat je contact opneemt met de aanvallers.

---

## Tien vragen voor je IT-dienstverlener

De meeste organisaties besteden hun IT geheel of gedeeltelijk uit. Met deze vragen zie je snel of de basis op orde is:

1. Op welke van onze accounts kun je inloggen zonder tweestapsverificatie?
2. Heb je een volledige lijst van alles wat wij op internet hebben staan?
3. Hoe snel installeer je kritieke updates op onze firewall, VPN en servers?
4. Hebben we een offline of onveranderbare back-up, en wanneer heb je voor het laatst een volledig herstel getest?
5. Wie heeft beheerdersrechten in onze omgeving, inclusief je eigen medewerkers?
6. Hoe is jullie eigen toegang tot onze systemen beveiligd?
7. Zijn SPF, DKIM en DMARC goed ingesteld voor al onze domeinen?
8. Wat gebeurt er, stap voor stap, als je om twee uur 's nachts ransomware vindt op een van onze computers?
9. Welke logbestanden bewaar je, en hoe lang?
10. Wanneer zijn onze systemen voor het laatst van buitenaf getest, en wat kwam daaruit?

Een goede IT-dienstverlener is blij met deze vragen. Zijn de antwoorden vaag, dan is dat ook een antwoord.

---

## Snelle checklist

| Maatregel | Gedaan? |
| --- | --- |
| Tweestapsverificatie op e-mail, toegang op afstand en beheerportalen | ☐ |
| Actuele lijst van alle domeinen, subdomeinen en diensten op internet | ☐ |
| Kritieke updates op systemen aan internet binnen enkele dagen geïnstalleerd | ☐ |
| Offline of onveranderbare back-up, met dit jaar een volledig herstel getest | ☐ |
| Aparte beheeraccounts, en accounts van vertrokken medewerkers op hun laatste dag verwijderd | ☐ |
| Toegang van leveranciers persoonlijk, beperkt en beveiligd met tweestapsverificatie | ☐ |
| SPF, DKIM en DMARC (beleid "reject") op alle domeinen | ☐ |
| Verdachte e-mails met één klik te melden, en geen schuldvraag bij fouten | ☐ |
| Incidentplan van één pagina, geprint, met telefoonnummers | ☐ |
| Meldplichten (AVG, Cyberbeveiligingswet, contracten) bekend en vastgelegd | ☐ |
| Regelmatig getest wat aanvallers van buitenaf kunnen zien | ☐ |

---

## Hoe Fortivy helpt

Maatregel 2, 3, 6 en 10 hebben één ding gemeen: ze gaan over hoe je organisatie er vanaf internet uitziet. Precies dat controleert Fortivy, elke maand.

- **We brengen in kaart wat je op internet hebt staan,** inclusief de subdomeinen, testservers en vergeten diensten die op niemands lijst staan.
- **We testen het zoals aanvallers dat doen,** met dezelfde geautomatiseerde technieken, maar alleen op systemen waarvan je hebt aangetoond dat ze van jou zijn, en met je schriftelijke toestemming.
- **We filteren de ruis eruit.** AI haalt vals alarm weg, en een security-analist controleert elke kritieke bevinding voordat die bij jou terechtkomt.
- **Je krijgt elke maand een helder rapport:** wat we vonden, hoe ernstig het echt is, en hoe je het oplost voor jouw systemen. Geschreven zodat je IT-dienstverlener ermee aan de slag kan, en je auditor, verzekeraar of klant het kan lezen.

Begin met een gratis exposure-check op **fortivy.com**: vul je domein in en zie wat een aanvaller over je kan vinden, zonder dat wij ook maar één pakketje naar je systemen sturen.

*Fortivy is een Nederlands bedrijf. Je gegevens blijven in de EU.*
