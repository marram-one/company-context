# Worked example · agent-inventory

Fictional company from the book: a measuring-instrument maker of about 90 people with ISO 9001 and export-controlled products. The conversation is in Finnish, as it would be with a Finnish user. It is shortened.

## Conversation (excerpt)

**User:** Tehdään meidän agenttirekisteri. Olen kansion ylläpitäjä.

**Skill:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Aloitetaan rajauksesta: koskeeko rekisteri koko yritystä vai yhtä tiimiä, ja keneltä saat vastaukset kunkin tiimin osalta?

**User:** Koko yritystä. Myynti, tuotetuki, HR ja vienti vastaavat.

**Skill:** Käydään läpi yksi kerrallaan reitit, joita pitkin tekoäly on tullut yritykseen. Ensin ohjelmistot, joita jo käytätte: mihin niistä on viime vuoden aikana tullut tekoälypainike, avustaja tai automaattinen luonnos? Mieti asiakkuudenhallintaa, tikettijärjestelmää, taloushallintoa ja jälleenmyyjäportaalia.

*(… the skill goes through the other routes and the details for each agent …)*

**Skill:** Tarjousagentin luonnoksen myyjä lähettää omalla nimellään. Lähetetäänkö luonnos usein sellaisenaan, ilman muutoksia?

**User:** Kiireessä kyllä.

## Result (excerpt: header omitted)

```markdown
# Agenttirekisteri

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen. 16.12.2026. Kattaa: koko yritys. Vastaajat: myyntijohtaja, tuotetukipäällikkö, HR-assistentti, vientipäällikkö.*

## Kattavuus

| Toiminto tai tiimi | Vastannut | Vastaaja |
|---|---|---|
| Myynti | kyllä | myyntijohtaja |
| Tuotetuki | kyllä | tuotetukipäällikkö |
| HR | kyllä | HR-assistentti |
| Vienti ja jälleenmyyjät | kyllä | vientipäällikkö |
| Markkinointi | ei vielä | – |
| Tuotanto ja laatu | ei vielä | – |
| Hankinta | ei vielä | – |
| Talous | ei vielä | – |

## Agentit

| ID | Agentti | Tila | Tehtävä | Käyttötilanne | Rakentaja | Vastuuhenkilö | Työohje on | Lukee | Kansio vai kopio | Mainitsi |
|---|---|---|---|---|---|---|---|---|---|---|
| AG-001 | Tarjousagentti | käytössä | Tekee tarjousluonnokset | välillinen | ohjelmistotalo | myyntijohtaja | tekoälyavustajan projekti | tarjouspohja, verkkosivun tuotekuvaukset | kopio: tarjouspohja; kopio: verkkosivu | myyntijohtaja |
| AG-002 | Palaverien tiivistäjä | käytössä | Tiivistää asiakaspalaverit ja ehdottaa jatkoviestin | välillinen | myyjä itse | myyntijohtaja | tekoälyavustajan projekti | myynnin sisäinen keskustelukanava | kopio: keskustelukanava | myyntijohtaja |
| AG-003 | Tikettien käsittely | käytössä | Luokittelee tiketit ja kirjoittaa vastausluonnoksen | ei tiedossa: suora vai välillinen | tekoälytalo | tuotetukipäällikkö | toimittajan alusta | vanha reklamaatio-ohje, verkkosivu, tikettijärjestelmä | kopio: reklamaatio-ohje (vanha); kopio: verkkosivu; järjestelmä: tiketit | tuotetukipäällikkö |
| AG-004 | Jälleenmyyjäportaalin avustaja | käytössä | Vastaa jälleenmyyjien teknisiin kysymyksiin | suora | portaalin toimittaja (päivitys) | vientipäällikkö | portaalin asetukset | PDF-ohjeet | kopio: PDF:t, päivitetty viime vuonna | vientipäällikkö |
| AG-005 | Vianetsintäagentti | käytössä | Ehdottaa vian syitä laitteiden lokeista | sisäinen | tuki-insinööri itse | tuki-insinööri | tekoälyavustajan projekti | tuki-insinöörin koneella olevat ohjeet, laitelokit | kopio: henkilökohtaiset tiedostot; järjestelmä: lokit | tuotetukipäällikkö |
| AG-006 | Lomakysymykset | käytössä | Vastaa henkilöstön lomakysymyksiin | sisäinen | HR-assistentti | HR-assistentti | tekoälyavustajan projekti | HR:n ohjeet | kopio: HR:n ohjeet | HR-assistentti |
| AG-007 | Tarjouspyyntöagentti | kokeilussa | Pyytää tarjouksia alihankkijoilta | suora | kolmas toimittaja | ei tiedossa | ei tiedossa | ei tiedossa | ei tiedossa | myyntijohtaja |

## Kontekstin lähteet

| Lähde | Mitä siinä on | Agentit, jotka käyttävät sitä | Kopioita |
|---|---|---|---|
| Verkkosivun tuotekuvaukset | tuotteet, lupaukset | tarjousagentti, tikettien käsittely | 2 |
| Vanha reklamaatio-ohje | reklamaatiolinjaus | tikettien käsittely | 1 |
| Myynnin keskustelukanava | sisäinen sävy ja lempinimet | palaverien tiivistäjä | 1 |

## Havainnot

- **Yhdistetty:** ei yhdistettyjä mainintoja.
- **Sama lähde useana kopiona:** tuotekuvaukset ovat kahdessa agentissa. Kun tuote muuttuu, molemmat pitää päivittää erikseen.
- **Välillinen, mutta lähetetään sellaisenaan:** tarjousagentin luonnokset lähetetään kiireessä muuttamatta. Käytännössä käyttötilanne on lähes suora.
- **Lähde voi olla vanhentunut:** tikettien käsittelyn reklamaatio-ohje on vanha. Tarkista laatujohtajalta, onko linjaus muuttunut.

- **Mahdollisesti sama agentti, ei yhdistetty:** ei havaittu.
- **Ilman vastuuhenkilöä:** tarjouspyyntöagentti (AG-007), vastuuhenkilö ei tiedossa.

## Seuraavaksi

- **Valmistui:** rekisterin luonnos neljän toiminnon vastauksista, seitsemän agenttia ja niiden lähteet.
- **Auki:** neljä toimintoa ei ole vielä vastannut, eikä tikettien käsittelyn käyttötilanne ole selvä.
- **Seuraavan päätöksen tekee:** tuotetukipäällikkö (tikettien käsittelyn käyttötilanne).
- **Päivitettävä tiedosto:** 00-AGENT-REGISTER.md
- **Seuraava askel:** kysy markkinoinnilta, tuotannolta, hankinnalta ja taloudelta reittikysymykset. Sen jälkeen kansion runko skillillä context-folder-setup.

## Avoimet kysymykset

1. Lähettääkö tikettien käsittely vastauksen asiakkaalle suoraan, vai tarkistaako käsittelijä jokaisen luonnoksen? Rekisterissä se on nyt "ei tiedossa".
2. Kuka vastaa hankinnan kokeilemasta tarjouspyyntöagentista?
3. Onko asiakkuudenhallinnassa tai taloushallinnossa tekoälyominaisuuksia, joita kukaan ei maininnut?
```
