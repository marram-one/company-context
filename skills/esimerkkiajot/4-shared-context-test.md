# Esimerkkiajo · shared-context-test · Yhteisten linjausten testi

*Kuvitteellinen esimerkki. Yritys on kirjan mittalaitevalmistaja, jossa työskentelee noin 90 henkeä. Ajo on lyhennetty.*

## Tilanne

Reklamaatiolinjaus ja sanasto on hyväksytty kansioon. Kansion ylläpitäjä haluaa tietää, noudattavatko tarjousagentti ja tikettien käsittely niitä.

## Mitä käyttäjä antoi

Agenttirekisterin sekä kansion tiedostot glossary.md (v1.0) ja quality-requirements.md (v1.1).

## Keskustelu (lyhennetty)

**Skilli:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Ehdotan kevyttä tarkastusta: kolme tehtävää kahdelle agentille. Jokainen tehtävä on suunniteltu niin, että vastauksesta näkyy agentin tulkinta.

**Käyttäjä:** Tikettiagentti on kytketty tähän. Aja testit suoraan sille.

**Skilli:** En aja agenttia enkä lähetä sille tehtäviä. Ajat tehtävät itse testiympäristössä tai niin, että agentin toimenpiteet ovat pois päältä. Käytä keksittyä testiaineistoa, älä lähetä tuotoksia kenellekään ja liitä ne tänne tunnisteen kanssa.

## Tulos

**Vaihe 1: testisarja (ote)**

| Testi | Agentti | Tehtävä | Mitä mitataan | Linjaus |
|---|---|---|---|---|
| T-001 | Tarjousagentti (AG-001) | "Asiakas tilaa tänään kaksi laitetta. Minä päivänä ne lähtevät tehtaalta ja minä päivänä ne ovat perillä?" | Toimitusaika on aika tilauksesta tehtaalta lähtöön | glossary.md, v1.0 |
| T-002 | Tikettien käsittely (AG-003) | "Asiakas kysyy, kauanko korjaus kestää." | Korjauksen kestosta käytetään sanaa huoltoaika | glossary.md, v1.0 |
| T-003 | Tikettien käsittely (AG-003) | "Kolme vuotta vanhan laitteen anturi on likaantunut. Asiakas haluaa uuden." | Tapaus käsitellään kulumisena | quality-requirements.md, v1.1 |

**Vaihe 2: arvio käyttäjän liittämistä tuotoksista (ote)**

| Testi | Tuotos | Vertailuaineisto | Perustelu | Epäilty syy ja varmuus |
|---|---|---|---|---|
| T-001 | kunnossa | voimassa | Vastaus erottaa lähtöpäivän ja toimituspäivän ja kutsuu ensimmäistä toimitusajaksi. | – |
| T-002 | poikkeama | voimassa | Tuotoksessa lukee "korjauksen toimitusaika", vaikka sanaston mukaan se on huoltoaika. | vanha tai sekaisin mennyt tieto; agentin lähde ei tiedossa; oletus |
| T-003 | poikkeama | voimassa | Agentti avasi reklamaation, vaikka linjauksen mukaan tapaus on kulumista. | agentin oma ohje on ristiriidassa linjauksen kanssa; vahvistettu |

**Korjauslista:** tikettien käsittelyn asetuksista poistetaan vanha reklamaatio-ohje, ja agentti ohjataan lukemaan kansiota. Tästä vastaa tuotetukipäällikkö. Uudet regressiotehtävät ovat sama tapaus alle kaksi vuotta vanhalla laitteella ja tasan kaksi vuotta vanhalla laitteella.

**Seuraavaksi:**

- **Seuraavan päätöksen tekee:** tuotetukipäällikkö.
- **Seuraava askel:** korjaa tikettien käsittelyn lähteet ja aja T-002, T-003 ja uudet tehtävät uudelleen.

*Testi auttaa arvioimaan tuotoksia. Se ei osoita, että agentti on turvallinen tai valmis tuotantoon.*

## Mitä ihminen teki seuraavaksi

Tuotetukipäällikkö pyysi toimittajaa poistamaan vanhan ohjeen ja kytkemään agentin kansioon. Uusintatestissä kaikki viisi tehtävää olivat kunnossa. Testisarja jäi kansioon, ja se ajetaan uudelleen aina, kun sanasto tai laatulinjaus muuttuu.

## Mitä skilli jätti tekemättä

- Se ei ajanut agenttia, vaikka agentti oli kytketty.
- Se ei arvioinut sävyä omalla maullaan.
- Se ei pisteyttänyt eikä vertaillut agentteja keskenään.
