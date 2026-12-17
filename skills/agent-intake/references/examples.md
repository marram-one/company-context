# Worked example · agent-intake

Fictional company from the book: a measuring-instrument maker. The product support manager brings the ticket agent's current instructions. In Finnish, shortened.

## Current instructions (excerpt)

> 1. Luokittele saapuva tiketti: kysymys, vika tai reklamaatio.
> 2. Kirjoita vastausluonnos käsittelijälle.
> 3. Sinuttele asiakasta ja ole ystävällinen.
> 4. Jokainen anturivika on reklamaatio.
> 5. Vaihtoanturin hinta on [hinnaston hinta].
> 6. Älä lupaa hyvitystä.
> 7. Jos asiakas on vihainen, siirrä tuotetukipäällikölle.

Register row: direct use, owner product support manager.

## Result (excerpt)

### Seitsemän kysymystä (excerpt)

| # | Kysymys | Vastaus | Lähde |
|---|---|---|---|
| 1 | Käyttötilanne | Ristiriita: rekisterissä suora, ohjeessa käsittelijä tarkistaa luonnoksen ennen lähettämistä (välillinen). Kumpi pitää paikkansa käytännössä? | rekisteri / ohje |
| 5 | Vastuuhenkilö ja ensimmäisen kuukauden tarkistaja | tuotetukipäällikkö; tarkistaja ei tiedossa | käyttäjä |

### Siirtolista

| Virke | Luokka | Kohdetiedosto | Onko jo kansiossa | Poistetaan agentin ohjeesta, kun | Huomio |
|---|---|---|---|---|---|
| 1, 2 | agentin oma | – | – | – | Työohjeen tehtävä |
| 3 | yhteinen linjaus | 01-company/tone-of-voice.md (ehdotettu) | ei tiedossa | tiedosto hyväksytty, agentti lukee sen ja testattu | Pysyy ohjeessa siihen asti |
| 4 | yhteinen linjaus | 01-company/quality-requirements.md (ehdotettu) | ei tiedossa | sama | Yleissääntö "jokainen X on reklamaatio" on usein vanhentunut. Tiedoston vastuuhenkilö vahvistaa, onko se voimassa. |
| 5 | järjestelmän tieto | – | – | heti, kun agentti hakee hinnan järjestelmästä | Hinta ei kuulu ohjeeseen eikä kansioon |
| 6 | yhteinen linjaus | 01-company/promises.md, authority-limits.md (ehdotettu) | ei tiedossa | tiedosto hyväksytty, agentti lukee sen ja testattu | Kysymys 7: onko hyvitysraja asetettu myös tikettijärjestelmään? |
| 7 | agentin oma | – | – | – | Siirrä ihmiselle -osioon |

### Työohje (luonnos, excerpt)

    # Tikettien käsittely · työohje

    Vastuuhenkilö: tuotetukipäällikkö · Käyttötilanne: ei vahvistettu (suora vai välillinen, ks. avoin kysymys 1) · Versio 0.1 (luonnos)

    ## Tehtävä
    Luokittele saapuva tiketti (kysymys, vika tai reklamaatio) ja kirjoita vastausluonnos käsittelijälle. Tarkistaako käsittelijä jokaisen luonnoksen ennen lähettämistä: vahvistamatta (avoin kysymys 1).

    ## Lue ennen jokaista tehtävää
    Kun kansio on käytössä: company-context/00-START-HERE.md ja kartan mukaan:
    - 01-company/tone-of-voice.md (ehdotettu)
    - 01-company/quality-requirements.md (ehdotettu)
    - 01-company/promises.md (ehdotettu)
    Siirtyy kansioon, pysyy tässä siihen asti: sinuttele asiakasta ja ole ystävällinen; jokainen anturivika on reklamaatio (vahvistettava); älä lupaa hyvitystä.

    ## Työkalut ja sallitut toimenpiteet
    - Ei kerrottu. Avoin kysymys 3.

    ## Työnkulku ja tuotos
    1. Luokittele tiketti: kysymys, vika tai reklamaatio.
    2. Kirjoita vastausluonnos käsittelijälle.
    - Kerro jokaisessa luonnoksessa, mihin tiedostoon ja kohtaan johtopäätös perustuu.

    ## Siirrä ihmiselle, kun
    - Asiakas on vihainen: tuotetukipäällikölle.

    ## Ristiriidat
    Ei kansion karttaa annettu. Lisää ristiriitasääntö, kun aloitustiedosto on olemassa.

The "I don't know" line is left out because question 4 has not been answered.

### Valmius

**Tila:** ei valmis käyttöönottoon. Käyttötilanne on vahvistamatta, agentin pääsyä kansioon ei ole vahvistettu, hyvitysrajaa ei tiedetä ja testiä ei ole ajettu.

### Seuraavaksi

- **Valmistui:** siirtolista ja työohjeen luonnos.
- **Auki:** käyttötilanne, työkalut, hyvitysraja ja reklamaatiolinjauksen voimassaolo.
- **Seuraavan päätöksen tekee:** tuotetukipäällikkö.
- **Päivitettävä tiedosto:** agentin työohje toimittajan alustalla; rekisterin rivi AG-003.
- **Seuraava askel:** tuotetukipäällikkö vastaa avoimiin kysymyksiin 1–3, ja laatujohtaja vahvistaa reklamaatiolinjauksen skillillä write-for-agents.

### Avoimet kysymykset

1. Lähettääkö agentti vastauksen asiakkaalle itse, vai tarkistaako käsittelijä jokaisen luonnoksen? Rekisteri ja ohje ovat ristiriidassa.
2. Onko "jokainen anturivika on reklamaatio" yhä voimassa? quality-requirements.md:n vastuuhenkilö vahvistaa.
3. Mitä järjestelmiä agentti lukee, ja mitä se saa niissä tehdä?
4. Onko hyvitysraja asetettu tikettijärjestelmään vai vain ohjeeseen?
5. Saako agentti vastata "en tiedä"?
