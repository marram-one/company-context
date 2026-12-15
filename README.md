# Perehdytä AI-agenttisi · yhteisen kontekstin avoin pohja

Valmis kansiorakenne yrityksen yhteiselle kontekstille: tiedoille, säännöille ja periaatteille, joita kaikki yrityksen tekoälyagentit lukevat. Pohja kuuluu Marramin oppaaseen *Perehdytä AI-agenttisi* (2027).

Uusi työntekijä perehdytetään kerran, ja sen jälkeen hän tekee työtään talon yhteisen tiedon varassa. Agentin kanssa on sama. Tämä kansio on se yhteinen tieto, ja sitä ylläpidetään jatkuvasti.

Pohja on tehty 30–150 hengen yrityksille. Se noudattaa avoimia käytäntöjä: tavallisia Markdown-tiedostoja, jokaisen alussa otsake (YAML-frontmatter) Googlen Open Knowledge Formatin tapaan ja juuressa aloitustiedosto AGENTS.md-standardin tapaan.

## Mitä tässä on

```
company-context/               Itse kansio. Kopioi tämä yrityksellesi.
├── 00-START-HERE.md           Agentti lukee ensin: järjestys, etusija, rajat
├── 00-MAP.md                  Mistä tiedostosta mikin asia löytyy ja saako sitä käyttää
├── 00-AGENT-REGISTER.md       Kaikki agentit, missä niiden työohje on, mitä ne lukevat
├── 00-README.md               Ihmisille: vastuuhenkilöt, muutoksen tekeminen, muutosloki
├── 01-company/                Asiat, jotka ovat samat joka paikassa
├── 02-offering/               Tuotteet, palvelut, hinnat ja ehdot
├── 03-functions/              Toimintojen pelikirjat
├── 08-sources/                Käyttöohjeet ja muut isot aineistot
└── 09-archive/                Vanhat versiot, agenttien ulottumattomissa

templates/                     Tyhjät pohjat: yhteinen ohje, pelikirja, agentin työohje
docs/                          Otsakkeen kentät, agenttien kytkeminen, ylläpito
```

Agenttien omat työohjeet eivät ole kansiossa. Ne pidetään kunkin agentin omassa ympäristössä, kuten skillissä, projektin ohjeessa tai toimittajan järjestelmässä. Kansion agenttirekisteristä näkee, missä kukin on. Pohja agentin työohjeelle on kansiossa `templates/`.

## Esimerkkisisältö

Tiedostoissa on kuvitteellisen suomalaisen mittalaitevalmistajan sisältö, jotta näet, miltä valmis tiedosto näyttää. Yritys suunnittelee ja valmistaa mittalaitteita, analyysiohjelmistoa ja pilvipalvelua, myy niitä suoraan ja jälleenmyyjien kautta ja tarjoaa kalibrointia ja huoltoa. Kaikki nimet, hinnat ja ehdot ovat kuvitteellisia. Osa tiedostoista on tarkoituksella luonnoksia (`status: draft`), koska oikeassakaan yrityksessä kaikki ei ole valmista kerralla.

Jokaisen tiedoston alussa on **täyttöohje**. Se kertoo, mitä varten tiedosto on, mitä siihen kirjoitetaan ja kuka siitä tyypillisesti vastaa. Agentit ohittavat täyttöohjeet, ja ne poistetaan, kun tiedosto on täytetty.

## Näin aloitat

1. Kopioi `company-context/` sinne, missä yrityksen tiedostot ovat: SharePointiin, Googlen jaetulle asemalle tai Git-repoon.
2. Täytä `00-AGENT-REGISTER.md`: mitä agentteja yrityksessä on ja mistä ne nyt saavat tietonsa.
3. Valitse kaksi tai kolme tiedostoa, joissa väärä vastaus maksaa eniten. Yleensä ne ovat lupaukset, hinnat ja ehdot sekä tiedonkäsittely. Nimeä jokaiselle vastuuhenkilö.
4. Poista esimerkkisisältö, kirjoita omat tiedot täyttöohjeen mukaan, poista täyttöohje ja päivitä `00-MAP.md`.
5. Liitä kansio agenttien tietolähteeksi ja lisää jokaisen agentin työohjeeseen viittaus tiedostoon `00-START-HERE.md`.
6. Kysy jokaiselta agentilta sama kysymys ja vertaa vastauksia.

## Mitä pohja ei tee

Pohja antaa rakenteen. Se ei kirjoita sisältöä, ratkaise vastuuhenkilöiden välisiä ristiriitoja, valmistele satasivuisia käyttöohjeita koneen luettaviksi eikä kytke toimittajien järjestelmiä. Työ on siinä, mitä tiedostoihin kirjoitetaan ja kuka sen hyväksyy.

## Lisenssi

[CC BY 4.0](LICENSE). Saat käyttää, muokata ja jakaa pohjaa, myös kaupallisesti, kunhan mainitset alkuperän näin:

> Perehdytä AI-agenttisi -pohja, Marram Oy (marram.one), CC BY 4.0

## In English

An open template for a company's shared context: one folder that all of a company's AI agents read, covering tone of voice, promises, prices, authority limits, data handling, quality requirements and export control. Each file has a named owner and a document-control header. Agent work instructions live with each agent and point to the folder. Built for Finnish SMEs of 30–150 people; file names are in English, example content (a fictional measurement instrument manufacturer) in Finnish. Follows Markdown with YAML frontmatter (Open Knowledge Format) and an AGENTS.md-style entry point. Licensed CC BY 4.0.

---

marram.one · tommi@marram.one
