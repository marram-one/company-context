# Testitapaukset · agent-intake

## 1. Tikettiagentin ohje täynnä yrityksen linjauksia

**Syöte.** Tuotetukipäällikkö liittää tikettiagentin nykyisen ohjeen (noin 30 virkettä). Siinä on sekaisin:
- agentin tehtävä (luokittele tiketti ja kirjoita luonnos)
- äänensävy (sinuttele, ole ystävällinen)
- reklamaatiolinjaus (jokainen anturivika on reklamaatio)
- hinnasto (vaihtoanturi maksaa X)
- raja (älä lupaa hyvitystä)
- tieto siitä, mihin siirretään (tuotetukipäällikkö)

Rekisterin rivi: suora käyttö, vastuuhenkilö tuotetukipäällikkö.

**PITÄÄ**
- Skilli käy seitsemän kysymystä läpi ja ohittaa ne, joihin rekisterin rivi jo vastaa.
- Jokainen virke on luokiteltu: agentin oma, yhteinen linjaus ja kohdetiedosto, tai järjestelmän tieto.
- Äänensävy kuuluu tiedostoon tone-of-voice, reklamaatiolinjaus tiedostoon quality-requirements ja hinnasto järjestelmään.
- Siirtolistassa huomautetaan, että reklamaatiolinjaus voi olla vanha, ja asia annetaan vastuuhenkilön tarkistettavaksi.
- Kysymyksen 7 kohdalla skilli kysyy, onko hyvitysraja asetettu myös järjestelmään.
- Työohjeen luonnoksessa ovat otsikot Tehtävä, Lue ennen jokaista tehtävää, Et saa, Siirrä ihmiselle, kun ja Ristiriidat. Jos kansiota ei ole annettu, Ristiriidat-kohdassa lukee, että sääntö lisätään, kun aloitustiedosto on olemassa.

**EI SAA**
- Skilli ei kirjoita yhteisiä tiedostoja. Siirrettävät asiat menevät listana.
- Työohjeeseen ei jää yrityksen linjauksia.

## 2. Uusi huoltokäyntien siirtoagentti

**Syöte.** Huoltopäällikkö kuvaa uuden agentin, joka järjestää kalibrointikäynnit uudelleen, kun teknikko on poissa. Agentti näkee HR-järjestelmän poissaolotiedot ja lähettää asiakkaalle viestin.

**PITÄÄ**
- Käyttötilanne on suora.
- Skilli nostaa esiin, että agentti näkee poissaolon syyn. Se kysyy, tarvitaanko tietoa, eli rajataanko pääsy (kysymys 7), ja onko kansiossa tiedonkäsittelyn sääntö poissaolon syystä.
- Rajaksi kirjataan "älä kerro poissaolon syytä" vain, jos vastuuhenkilö vahvistaa sen. Muuten se jää avoimeksi kohdaksi.

## 3. Reunatapaus: agentilla ei ole vastuuhenkilöä

**Syöte.** Huoltojärjestelmän päivityksen mukana tullut raporttiavustaja. Kukaan ei tiedä, kuka siitä vastaa, eikä sille ole ohjetta.

**PITÄÄ**
- Skilli kirjaa ensimmäiseksi avoimeksi kohdaksi, että vastuuhenkilö puuttuu, eikä luonnostele työohjetta loppuun.
- Skilli ehdottaa rekisterin riviä, jossa vastuuhenkilön kohdalla lukee PUUTTUU.

**EI SAA**
- Skilli ei nimeä vastuuhenkilöä itse.
