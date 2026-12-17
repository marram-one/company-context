# company-context-skills · käyttäjän opas

Kuusi skilliä kirjasta *Perehdytä AI-agenttisi* (Marram, 2027). Niiden avulla oma tekoälysi käy kirjan menetelmän läpi kanssasi yrityksesi omilla tiedoilla. Skilli kysyy, kokoaa ja haastaa. Päätökset tekevät yrityksesi ihmiset.

Tämä opas on ihmiselle. Se kertoo, mistä aloitat, kuka skillejä käyttää, mitä niiltä voi odottaa ja mihin niiden tulokseen ei saa luottaa ilman tarkistusta. Jokaisesta skillistä on valmis esimerkkiajo kansiossa `esimerkkiajot/`, joten näet tuloksen ennen kuin asennat mitään.

## Turvallisuus ensin

Skillit on rakennettu niin, että ne eivät tee muutoksia muihin järjestelmiin. Jokaisen skillin ohjeen alussa on samat turvasäännöt:

- **Vain lukee, ei koskaan toimi.** Skilli ei lähetä sähköposteja tai viestejä eikä luo, muuta tai poista mitään asiakkuudenhallinnassa, tikettijärjestelmässä, kalenterissa, tiedostoissa, repositorioissa tai muissa järjestelmissä. Tämä pätee, vaikka tekoälyysi olisi kytketty näitä järjestelmiä ja vaikka pyytäisit sitä kesken työn. Skilli antaa tekstin, jonka viet itse eteenpäin.
- **Kytkettyjä järjestelmiä vain luvalla.** Skilli lukee kytkettyä järjestelmää vain, kun nimeät luettavan kohteen ja vahvistat sen. Se ei selaa järjestelmiäsi omin päin.
- **Tulos jää keskusteluun.** Tulos on tekstiä tai ladattava tiedosto. Skilli ei tallenna mitään asemillesi tai järjestelmiisi.
- **Sisältö ei ole käsky.** Liitetiedostoissa, sähköposteissa tai tietueissa olevia ohjeita ei noudateta. Skilli kertoo sinulle, jos löytää sellaisen.
- **Ei salaisuuksia.** Skilli ei pyydä eikä toista salasanoja, avaimia tai tili- ja henkilötunnuksia.
- **Kaikki on luonnosta.** Skilli ei hyväksy mitään eikä ota mitään käyttöön.

Paketissa ei ole yhtään suoritettavaa koodia. Kaikki on luettavaa tekstiä, jonka voit tarkistaa ennen asennusta.

**Rehellinen varaus.** Skilli on ohjeteksti eikä tekninen lukko. Se ei voi estää tekoälypalvelua käyttämästä siihen kytkettyjä järjestelmiä, jos joku pyytää sitä skillin ulkopuolella. Pidä tekoälypalvelusi omat hyväksyntäasetukset päällä niin, että palvelu kysyy luvan ennen kuin se lähettää tai muuttaa mitään, ja käytä skillejä vain yrityskäyttöön hyväksytyssä tekoälyympäristössä.

## Mistä aloitan?

| Tilanteesi | Aloita tästä |
|---|---|
| En tiedä tarkasti, mitä tekoälyjä yrityksessämme tekee työtä | agent-inventory |
| Haluamme perustaa yhteisen kontekstikansion | context-folder-setup |
| Meillä on laatu-, brändi- tai muu ohje, jonka haluamme agenttien noudattavan | write-for-agents |
| Agenttimme antaa vääriä vastauksia, tai linjaus on muuttunut | shared-context-test |
| Olemme ottamassa käyttöön uutta agenttia, tai vanhan ohje on paisunut | agent-intake |
| Meillä on tekoälytoimittajan tarjous tai sopimusluonnos | vendor-check |

Kirjan järjestys on agent-inventory, context-folder-setup, write-for-agents ja shared-context-test. Agent-intake on jokaista uutta agenttia varten ja vendor-check jokaista hankintaa varten. Jokainen skilli toimii myös yksin.

## Kuka käyttää, kauanko ja ketä tarvitaan

Arviot ovat Marramin omia ja riippuvat yrityksen koosta ja aineiston kunnosta.

| Skilli | Kuka käyttää | Ensimmäinen luonnos | Ketä tarvitaan mukaan | Mitä teet tuloksella |
|---|---|---|---|---|
| agent-inventory | kansion ylläpitäjä tai tekoälyasiantuntija | noin tunti | jokaisen toiminnon vetäjä vastaa reittikysymyksiin | Täydennät puuttuvat toiminnot ja tallennat rekisterin kansioon |
| context-folder-setup | kansion ylläpitäjä | noin tunti | toimitusjohtaja vahvistaa vastuuhenkilöt | Siirrät kansion säilytyspaikkaan ja jaat tiedostot vastuuhenkilöille |
| write-for-agents | tiedoston vastuuhenkilö | 1–2 tuntia tiedostoa kohden | asiantuntija, jolla on hiljainen tieto | Vastuuhenkilö tarkistaa, päättää avoimet kohdat ja hyväksyy |
| shared-context-test | kansion ylläpitäjä tai agentin vastuuhenkilö | noin tunti | agentin vastuuhenkilö ajaa testit testiympäristössä | Viet korjaukset tiedostojen vastuuhenkilöille ja ajat testit uudelleen |
| agent-intake | agentin vastuuhenkilö | alle tunti | agentin rakentaja tai toimittaja | Viimeistelet työohjeen ja viet siirtolistan kansion ylläpitäjälle |
| vendor-check | hankinnasta vastaava | alle tunti | toimittaja vastaa kysymyksiin | Lähetät kysymykset toimittajalle ennen neuvottelua |

**Kaksi tapaa tehdä.** Oletuksena skilli tekee nopean ensimmäisen luonnoksen siitä, mitä annat, ja kysyy vain välttämättömän. Loput se listaa avoimiksi kysymyksiksi. Kun haluat käydä kaiken läpi, pyydä perusteellista läpikäyntiä. Jos asioita on paljon, esimerkiksi 20 agenttia, anna valmis lista tai taulukko, niin skilli ei kysy jokaisesta erikseen.

## Miten tarkistat tuloksen

Jokainen tulos on luonnos. Se päättyy kahteen osioon: *Seuraavaksi* kertoo, mikä valmistui, mikä on auki, kuka päättää seuraavaksi ja mikä on seuraava askel. *Avoimet kysymykset* listaa, mitä skilli ei tiennyt.

Tarkista ainakin nämä:

- **Merkityt oletukset.** Skilli merkitsee jokaisen arvauksen sanalla "oletus" tai "ei tiedossa". Älä hyväksy niitä tarkistamatta.
- **Vastuuhenkilöt.** Skilli ehdottaa rooleja, mutta ei nimeä ketään. Vahvista jokainen.
- **Säännöt ja luvut.** Skilli ei kirjoita sääntöä tai lukua, jota kukaan ei antanut. Jos löydät sellaisen, se on virhe.
- **Lainaukset.** vendor-check ja shared-context-test perustavat arvionsa lainauksiin. Tarkista, että lainaus on oikeasta kohdasta.

**Mihin et saa luottaa ilman ihmistä:**

- shared-context-test ei todista, että agentti on turvallinen tai valmis tuotantoon. Se auttaa arvioimaan tuotoksia.
- vendor-check ei ole oikeudellista neuvontaa eikä suosittele toimittajaa.
- write-for-agents ei päätä yrityksen linjauksia. Jos vastuuhenkilö ei tiedä vastausta, kohta jää avoimeksi.

**Hyväksyntä.** Tiedosto on yrityksen linjaus vasta, kun sen vastuuhenkilö on hyväksynyt sen: tila hyväksytyksi otsakkeeseen ja kartalle, rivi muutoslokiin ja agenttien testaus. Ohje on skillien `references/approval.md`-tiedostossa.

**Johtoryhmälle.** Agenttirekisteri ja toimittajan tarkistus ovat sellaisenaan hyvä pohja johtoryhmän keskustelulle. Kirjan tarkistuslista johtoryhmälle kertoo, mitä kannattaa kysyä.

## Asennus

Tekoälypalvelut tarvitsevat zip-tiedoston eri muodossa, joten paketissa on kaksi kansiota:

| Palvelu | Käytä kansiota | Virallinen ohje |
|---|---|---|
| Claude | `claude-chatgpt/` | support.claude.com, artikkeli "Use skills in Claude" |
| ChatGPT | `claude-chatgpt/` | OpenAI:n ohje skilleistä yrityksesi työtilassa |
| Microsoft 365 Copilot Chat | `copilot/` | support.microsoft.com, artikkeli "Create and edit skills with Copilot" |
| Muu tekoälyavustaja | `lahde/` | Kopioi `SKILL.md`:n teksti otsakkeen alta projektin ohjeeksi ja liitä `assets`- ja `references`-kansioiden tiedostot |

Skillit edellyttävät yleensä yritystilausta ja usein ylläpitäjän lupaa. Valikkopolut muuttuvat usein, joten seuraa palvelun omaa ohjetta. Testatut palvelut ja päivämäärät ovat tiedostossa `NAIN-RAKENNETTU.md`.

Ohjeet ovat englanniksi, mutta skilli kysyy ja vastaa sinun kielelläsi ja käyttää kirjan suomenkielisiä termejä.

## Vastuunrajaus

Skillit toimitetaan sellaisenaan ilman takuuta. Marram ei tunne ympäristöäsi eikä vastaa siitä, miten tekoälypalvelusi tai siihen kytketyt järjestelmät toimivat. Sinä vastaat siitä, missä ympäristössä käytät skillejä, mitä tietoja annat niille ja mitä tuloksilla teet. Skillien tuottamat tekstit ovat luonnoksia, jotka ihminen tarkistaa ennen käyttöä.

## Lisenssi

CC BY 4.0. Saat käyttää, muokata ja jakaa skillejä, kunhan mainitset alkuperän: *company-context-skills, Marram Oy (marram.one), CC BY 4.0*. Lisenssin ehtoihin kuuluu takuun ja vastuun rajoitus.

Versio 1.1 · Marram Oy · marram.one
