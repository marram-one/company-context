# Company Context · yrityksen yhteisen kontekstin avoin pohja

Suomenkielinen mallikansio yrityksen yhteiselle kontekstille Open Knowledge Format -muodossa (OKF 0.3). Se sisältää tiedot, säännöt ja periaatteet, joita kaikki yrityksen tekoälyagentit lukevat. Pohja kuuluu Marramin Company Context -kokonaisuuteen: kirja *Perehdytä AI-agenttisi* (2027), tämä pohja ja skillipaketti company-context-skills. Aihe on yrityksen kontekstin hallinta. Kirjan nimessä perehdyttäminen on kielikuva.

Uusi työntekijä perehdytetään kerran, ja sen jälkeen hän tekee työtään talon yhteisen tiedon varassa. Agentin kanssa on sama. Tämä kansio on se yhteinen tieto, ja sitä ylläpidetään jatkuvasti.

Pohja on tehty 30–150 hengen yrityksille. Se on runko, jota jatketaan. Jokainen tiedosto ja jokaisen kansion README on ohje: mitä tiedostoon kuuluu, mistä se kootaan, ketä pitää kuulla ja mikä menee yleensä pieleen. Esimerkkisisältöä on sen verran, että tavan näkee.

## Mitä tässä on

```
company-context/               Itse kansio. Kopioi tämä yrityksellesi.
├── README.md                  Ohje ihmiselle: rakenne, tekojärjestys, vastuut
├── index.md                   Sisällysluettelo agentille (OKF)
├── log.md                     Muutosloki (OKF)
├── 00-START-HERE.md           Agentti lukee ensin: järjestys, etusija, rajat
├── 00-MAP.md                  Tarve → tiedosto → tila
├── 00-AGENT-REGISTER.md       Kaikki agentit, missä niiden työohje on, mitä ne lukevat
├── 01-company/                Koko yritystä koskevat säännöt: lupaukset, valtuudet, äänensävy…
├── 02-offering/               Tuotteet, palvelut, hinnat ja ehdot
├── 03-functions/              Toimintojen työtavat. Tuotetuki on laajin esimerkki.
├── 08-sources/                Käyttöohjeet ja muut isot aineistot tarkistusmuistioineen
└── 09-archive/                Korvatut versiot, agenttien ulottumattomissa

docs/                          OKF, otsakkeen kentät, agenttien kytkeminen, ylläpito
templates/                     Pohjat: sääntö, pelikirja, hakutieto, päätös, lähde, agentin työohje
skills/                        Skillipaketti company-context-skills: kuusi skilliä, joilla kirjan vaiheet tehdään omalla tekoälyllä
```

Jokaisessa kansiossa on `README.md` ihmiselle ja `index.md` agentille. GitHub näyttää README:n kansion etusivuna.

Agenttien omat työohjeet eivät ole kansiossa. Ne pidetään kunkin agentin omassa ympäristössä, kuten skillissä, projektin ohjeessa tai toimittajan järjestelmässä. Kansion agenttirekisteristä näkee, missä kukin on.

## Open Knowledge Format

Kansio `company-context/` on OKF-paketti. Jokaisen tiedoston alussa on otsake, jossa ovat OKF:n kentät (laji, kuvaus, tila, lähteet, kirjoittaja, hyväksyjä ja tarkistuspäivä) ja yrityksen omat kentät (vastuuhenkilö, versio, voimaantulo, soveltamisala ja luottamuksellisuus). Otsakkeen jokainen kenttä on selitetty kommentilla. Laajimmin kommentoitu malli on [01-company/tone-of-voice.md](company-context/01-company/tone-of-voice.md).

Miten pohja noudattaa OKF:ää ja missä se tekee omia ratkaisujaan: [docs/okf.md](docs/okf.md).

## Esimerkkisisältö

Esimerkit ovat kuvitteellisen suomalaisen mittalaitevalmistajan, jolla on noin 90 työntekijää. Yritys valmistaa mittalaitteita, analyysiohjelmistoa ja pilvipalvelua, myy niitä suoraan ja jälleenmyyjien kautta ja tarjoaa kalibrointia ja huoltoa. Kaikki nimet, hinnat ja ehdot ovat kuvitteellisia.

Pohja näyttää myös sen, mikä oikeassa kansiossa on kesken: luonnoksen voimassa olevan version rinnalla, korvatun tiedoston arkistossa, agentin ilman vastuuhenkilöä, vanhentuneen kopion, vanhan tietopankkiartikkelin tarkistusmuistioineen ja listan päätöksistä, joita kukaan ei ole vielä tehnyt.

## Näin aloitat

1. Lue [company-context/README.md](company-context/README.md). Se kertoo rakenteen ja tekojärjestyksen.
2. Kopioi `company-context/` sinne, missä yrityksen tiedostot ovat: SharePointiin, Googlen jaetulle asemalle tai Git-repoon.
3. Täytä `00-AGENT-REGISTER.md`: mitä agentteja yrityksessä on ja mistä ne nyt saavat tietonsa.
4. Aloita lupauksista, valtuusrajoista ja siirrosta ihmiselle. Nimeä jokaiselle vastuuhenkilö.
5. Korvaa esimerkit omillasi, poista ohjelaatikot ja ohjerivit ja päivitä kartta.
6. Liitä kansio agenttien tietolähteeksi ja lisää jokaisen agentin työohjeeseen viittaus tiedostoon `00-START-HERE.md`.
7. Kysy jokaiselta agentilta sama kysymys ja vertaa vastauksia.

## Mitä pohja ei tee

Pohja antaa rakenteen ja ohjeet. Se ei kirjoita sisältöä, ratkaise vastuuhenkilöiden välisiä ristiriitoja, valmistele satasivuisia käyttöohjeita koneen luettaviksi eikä kytke toimittajien järjestelmiä. Työ on siinä, mitä tiedostoihin kirjoitetaan ja kuka sen hyväksyy.

## Kirja ja skillit

- Kirja *Perehdytä AI-agenttisi*: PDF, tekoälyversio ja verkkoversio osoitteessa marram.one/perehdyta-agenttisi.
- Skillipaketti: kansio [skills/](skills/). Asennettavat zipit ovat ladattavassa paketissa company-context-skills-1.1.zip (marram.one/downloads/company-context-skills-1.1.zip). Aloita tiedostosta [skills/LUEMINUT.md](skills/LUEMINUT.md). Skillit vain lukevat ja luonnostelevat: ne eivät tee muutoksia muihin järjestelmiin.

## Lisenssi

[CC BY 4.0](LICENSE). Saat käyttää, muokata ja jakaa pohjaa, myös kaupallisesti, kunhan mainitset alkuperän näin:

> Company Context -pohja (Perehdytä AI-agenttisi), Marram Oy (marram.one), CC BY 4.0

## In English

A Finnish reference bundle in Open Knowledge Format (OKF 0.3) for a company's shared context: one folder that all of a company's AI agents read, covering promises, authority limits, escalation, tone of voice, glossary, data handling, quality requirements, export control, offering, prices and function playbooks. Every file is also a guide: a fully commented OKF header, a fill-in box (purpose, sources, who to interview, common pitfalls) and short examples marked "continue here". Example content is a fictional Finnish measurement instrument manufacturer of about 90 people. File names and header fields are in English, content in Finnish. Built for SMEs of 30–150 people. Part of Marram's Company Context set: the book *Perehdytä AI-agenttisi*, this template and the skill package company-context-skills (folder `skills/`, read-only skills for Claude, ChatGPT and Microsoft Copilot). Licensed CC BY 4.0.

---

marram.one · tommi@marram.one
