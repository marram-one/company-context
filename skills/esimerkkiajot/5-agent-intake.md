# Esimerkkiajo · agent-intake · Uuden agentin käyttöönotto

*Kuvitteellinen esimerkki. Yritys on kirjan mittalaitevalmistaja, jossa työskentelee noin 90 henkeä. Ajo on lyhennetty.*

## Tilanne

Tikettien käsittelyn ohje on kasvanut vuoden aikana, ja siihen on kirjoitettu yrityksen linjauksia. Tuotetukipäällikkö haluaa siivota ohjeen ennen kuin agentti kytketään kansioon.

## Mitä käyttäjä antoi

Agentin nykyisen ohjeen (seitsemän virkettä), rekisterin rivin AG-003 ja kansion kartan.

## Keskustelu (lyhennetty)

**Skilli:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Aloitan vastuuhenkilöstä. Oletko sinä tämän agentin vastuuhenkilö, ja kuka tarkistaa sen työn ensimmäisen kuukauden ajan?

**Käyttäjä:** Minä vastaan. Tarkistaja on vanhempi tuki-insinööri.

**Skilli:** Rekisterissä agentti on suora, mutta ohjeen mukaan käsittelijä tarkistaa jokaisen luonnoksen ennen lähettämistä. Silloin käyttö on välillistä. Kumpi pitää paikkansa käytännössä?

**Käyttäjä:** Käsittelijä tarkistaa, mutta kiireessä luonnos lähtee sellaisenaan.

**Skilli:** Kirjaan sen välilliseksi ja merkitsen, että se on käytännössä lähes suoraa. Pystyykö agentti lukemaan kansiota jo nyt?

**Käyttäjä:** Ei vielä. Toimittaja kytkee sen ensi kuussa.

## Tulos

**Siirtolista (ote):**

| Virke | Luokka | Kohdetiedosto | Poistetaan agentin ohjeesta, kun |
|---|---|---|---|
| "Sinuttele asiakasta." | yhteinen linjaus | 01-company/tone-of-voice.md | agentti lukee kansiota ja on testattu |
| "Jokainen anturivika on reklamaatio." | yhteinen linjaus, ristiriidassa kansion kanssa | 01-company/quality-requirements.md | heti korvattava: kansion hyväksytty linjaus on toinen |
| "Vaihtoanturin hinta on …" | järjestelmän tieto | – | kun hinta haetaan järjestelmästä |
| "Jos asiakas on vihainen, siirrä tuotetukipäällikölle." | agentin oma | – | – |

Koska agentti ei vielä lue kansiota, yhteiset säännöt jäävät sen ohjeeseen merkinnällä "siirtyy kansioon". Poikkeus on vanhentunut reklamaatiosääntö. Laatujohtaja on jo hyväksynyt sen tilalle uuden linjauksen, joten tuotetukipäällikkö päättää, kirjoitetaanko uusi linjaus väliaikaisesti agentin ohjeeseen.

**Työohjeen luonnos** sisältää tehtävän, käyttötilanteen, luettavat tiedostot, työkalut, työnkulun ja tuotoksen sekä sen, milloin asia siirretään ihmiselle. Jokaisessa luonnoksessa agentti kertoo, mihin tiedostoon ja kohtaan johtopäätös perustuu.

**Valmius:** ei valmis käyttöönottoon. Agentti ei vielä lue kansiota, hyvitysrajaa ei ole vahvistettu järjestelmään, eikä testiä ole ajettu.

**Seuraavaksi:**

- **Seuraavan päätöksen tekee:** tuotetukipäällikkö (vanha reklamaatiosääntö).
- **Seuraava askel:** vie työohje itse toimittajan alustalle. Kun kansio on kytketty, testaa agentti skillillä shared-context-test ja poista vasta sen jälkeen yhteiset säännöt ohjeesta.

## Mitä ihminen teki seuraavaksi

Tuotetukipäällikkö korvasi vanhan reklamaatiosäännön hyväksytyllä linjauksella heti. Muut yhteiset säännöt jäivät ohjeeseen siihen asti, kun toimittaja kytki kansion ja testit oli ajettu.

## Mitä skilli jätti tekemättä

- Se ei kopioinut käyttötilannetta rekisteristä eikä ohjeesta, vaan kysyi ristiriidasta.
- Se ei poistanut toimivia sääntöjä agentilta ennen kuin korvaava tiedosto oli luettavissa.
- Se ei päivittänyt agentin asetuksia.
- Se ei hyväksynyt agenttia käyttöön.
