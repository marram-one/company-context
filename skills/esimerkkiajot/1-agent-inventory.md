# Esimerkkiajo · agent-inventory · Agenttirekisteri

*Kuvitteellinen esimerkki. Yritys on kirjan mittalaitevalmistaja, jossa työskentelee noin 90 henkeä. Ajo on lyhennetty.*

## Tilanne

Yrityksen tekoälyasiantuntija on saanut tehtäväkseen kansion ylläpidon. Hän tietää kolmesta agentista. Johtoryhmä haluaa tietää, montako niitä oikeasti on.

## Mitä käyttäjä antoi

Lyhyen viestin ja neljän tiimin vetäjän sähköpostivastaukset liitteinä. Hän ei kytkenyt sähköpostia, vaan liitti viestit itse.

## Keskustelu (lyhennetty)

**Käyttäjä:** Tehdään meidän agenttirekisteri. Liitteenä myynnin, tuotetuen, HR:n ja viennin vastaukset.

**Skilli:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Luin neljä vastausta. Niissä mainitaan seitsemän tekoälyä. Teen niistä ensin luonnoksen ja kysyn vain sen, mitä ilman rekisteri ei valmistu. Ensimmäinen kysymys: mitkä yrityksenne toiminnot eivät vielä ole vastanneet?

**Käyttäjä:** Markkinointi, tuotanto ja laatu, hankinta ja talous.

**Skilli:** Kirjaan ne kattavuuteen. Myynti mainitsee tarjousagentin, jonka luonnoksen myyjä lähettää omalla nimellään. Lähetetäänkö luonnos usein sellaisenaan?

**Käyttäjä:** Kiireessä kyllä.

**Skilli:** Tuotetuki kertoo, että tikettien käsittely kirjoittaa luonnoksen käsittelijälle. Toimittajan esitteessä sama järjestelmä vastaa asiakkaille suoraan. Kumpi pitää paikkansa teillä?

**Käyttäjä:** En tiedä. Kysyn tuotetukipäälliköltä.

## Tulos

Rekisteri on kokonaisuudessaan skillin tulospohjan mukainen. Tässä siitä keskeiset osat.

**Kattavuus:** neljä toimintoa kahdeksasta on vastannut. Markkinointi, tuotanto ja laatu, hankinta sekä talous eivät ole vielä vastanneet.

| ID | Agentti | Tila | Käyttötilanne | Vastuuhenkilö | Kansio vai kopio |
|---|---|---|---|---|---|
| AG-001 | Tarjousagentti | käytössä | välillinen | myyntijohtaja | kopio: tarjouspohja; kopio: verkkosivu |
| AG-002 | Palaverien tiivistäjä | käytössä | välillinen | myyntijohtaja | kopio: keskustelukanava |
| AG-003 | Tikettien käsittely | käytössä | ei tiedossa: suora vai välillinen | tuotetukipäällikkö | kopio: reklamaatio-ohje (vanha); järjestelmä: tiketit |
| AG-004 | Jälleenmyyjäportaalin avustaja | käytössä | suora | vientipäällikkö | kopio: PDF-ohjeet |
| AG-005 | Vianetsintäagentti | käytössä | sisäinen | tuotetukipäällikkö | kopio: henkilökohtaiset tiedostot; järjestelmä: lokit |
| AG-006 | Lomakysymykset | käytössä | sisäinen | HR-assistentti | kopio: HR:n ohjeet |
| AG-007 | Tarjouspyyntöagentti | kokeilussa | suora | ei tiedossa | ei tiedossa |

**Kontekstin lähteet:** verkkosivun tuotekuvaukset ovat kahdessa agentissa. Reklamaatiolinjauksesta on käytössä vanha ohje.

**Havainnot:**

- Yksikään agentti ei lue yhteistä kansiota. Kaikki käyttävät kopioita.
- Tarjousagentti on merkitty välilliseksi, mutta sen luonnokset lähetetään kiireessä sellaisenaan.
- Tarjouspyyntöagentilla ei ole tiedossa olevaa vastuuhenkilöä.

**Seuraavaksi:**

- **Valmistui:** rekisterin luonnos neljän toiminnon vastauksista.
- **Auki:** neljä toimintoa ja tikettien käsittelyn käyttötilanne.
- **Seuraavan päätöksen tekee:** tuotetukipäällikkö.
- **Päivitettävä tiedosto:** 00-AGENT-REGISTER.md
- **Seuraava askel:** kysy puuttuvilta toiminnoilta samat kysymykset ja tee sitten kansion runko skillillä context-folder-setup.

## Mitä ihminen teki seuraavaksi

Kansion ylläpitäjä lähetti reittikysymykset neljälle puuttuvalle toiminnolle. Markkinoinnin vastauksesta löytyi kaksi agenttia lisää. Rekisteri vietiin johtoryhmään, ja ensimmäinen päätös koski tarjouspyyntöagentin vastuuhenkilöä.

## Mitä skilli jätti tekemättä

- Se ei arvannut tikettien käsittelyn käyttötilannetta, vaan kirjasi sen avoimeksi kysymykseksi.
- Se ei nimennyt vastuuhenkilöä tarjouspyyntöagentille.
- Se ei suositellut yhdenkään agentin poistamista.
- Se ei lukenut sähköposteja. Käyttäjä liitti vastaukset itse.
