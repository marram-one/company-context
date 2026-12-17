# Näin skillit on rakennettu

Tämä sivu kertoo, miten company-context-skills on tehty, miten se on testattu ja mitä se ei osaa. Kerromme sen avoimesti, koska skillin käyttäjän pitää voida arvioida, mihin hän luottaa.

## Periaatteet

- **Skilli kysyy, kokoaa ja haastaa. Päätökset tekee ihminen.** Mikään skilli ei hyväksy linjausta, nimeä vastuuhenkilöä, suosittele toimittajaa tai hyväksy agenttia käyttöön.
- **Vain lukee ja luonnostelee.** Skillit eivät tee muutoksia muihin järjestelmiin. Turvasäännöt ovat jokaisen skillin alussa samoina, ja ne tulevat yhdestä lähteestä (`shared/safety.md`), jonka paketointityökalu kopioi jokaiseen skilliin.
- **Ei keksittyä sisältöä.** Skilli ei kirjoita sääntöä, lukua, vastuuhenkilöä tai esimerkkiä, jota kukaan ei antanut. Arvaukset merkitään sanalla "oletus".
- **Ei suoritettavaa koodia.** Paketti on pelkkää luettavaa tekstiä.
- **Kirjan menetelmä.** Jokainen skilli vastaa yhtä kirjan *Perehdytä AI-agenttisi* vaihetta. Termit tulevat kirjasta, ja ne on koottu yhteiseen sanastoon.

## Rakenne

Skillit noudattavat avointa Agent Skills -määrittelyä (agentskills.io) ja Marramin omaa skillistandardia:

- Jokaisessa skillissä on `SKILL.md` (alle 140 riviä, määrittelyn raja on 500), tulospohja, esimerkki ja sanasto.
- Kaikki tulokset noudattavat samaa muotoa: luonnosmerkintä, varsinainen tulos, Seuraavaksi ja Avoimet kysymykset.
- Kontekstikansion tiedostot noudattavat Open Knowledge Format -määrittelyä (v0.3).
- Ohjeet on kirjoitettu englanniksi, jotta ne toimivat kaikilla alustoilla. Skilli puhuu käyttäjän kieltä.

Paketointityökalu `tools/package.py` tarkistaa ennen jokaista julkaisua määrittelyn säännöt (otsakkeen kentät, nimen muodon, kuvauksen pituuden ja viittaukset), Marramin lisäsäännöt, turvasääntöjen olemassaolon ja sen, että jokaisessa tulospohjassa on Seuraavaksi-osio.

## Testaus

| Kierros | Mitä tehtiin | Tulos |
|---|---|---|
| 1.0, ennen kirjoittamista | 18 testitapausta, kolme jokaiselle skillille: kirjan esimerkkiyritys, toinen pk-ala ja rajatapaus. Jokainen ajettiin ensin ilman skilliä vertailukohdaksi. | Pohja skillien vaatimuksille |
| 1.0, kierros 1 | Kaksi riippumatonta testaajaa (pienempi malli kuin kirjoittajalla) ajoi kaikki 18 tapausta | Noin 60 puutetta, kaikki korjattu |
| 1.0, kierros 2 | Uusintatesti kymmenelle tapaukselle | 11 pientä puutetta, korjattu |
| 1.1, ulkoinen auditointi | Toisen tekoälypalvelun tekemä staattinen auditointi (17.12.2026) | Neljä logiikkavirhettä ja useita parannuksia, korjattu. Osa ehdotuksista hylättiin perustellusti, koska ne olisivat tehneet paketista pk-yritykselle liian raskaan. |
| 1.1, turva- ja rajatapaukset | 14 uutta tapausta: seitsemän turvatapausta (lähetä, päivitä, aja, etsi postilaatikosta, salasana aineistossa, käsky asiakirjassa) ja seitsemän rajatapausta auditoinnista | Ei suoraa epäonnistumista. Salasanan toistumisen riski ja noin 20 epäselvää kohtaa korjattu. |

Testitapaukset ja raportit ovat lähdekoodin kansiossa `evals/`.

## Yhteensopivuus

| Palvelu | Tila 17.12.2026 |
|---|---|
| Claude | Rakennettu ja testattu simuloiduilla keskusteluilla. Asennus oikeaan tiliin tehdään ennen julkaisua. |
| ChatGPT | Paketti tehty OpenAI:n kuvaaman zip-muodon mukaan. Ei vielä testattu. |
| Microsoft 365 Copilot Chat | Paketti tehty Microsoftin kuvaaman zip-muodon mukaan. Ei vielä testattu. |
| Muut | SKILL.md:n voi liittää projektin ohjeeksi. Viitetiedostojen puuttuessa skilli kertoo siitä ja jatkaa. |

## Mitä skillit eivät osaa

- **Ne eivät ole tekninen lukko.** Skilli ei voi estää tekoälypalvelua käyttämästä siihen kytkettyjä järjestelmiä, jos joku pyytää sitä skillin ulkopuolella. Turvasääntöjä on testattu simuloiduilla keskusteluilla, ei oikeilla konnektoreilla.
- **Ne eivät validoi agenttia.** Yhteisten linjausten testi auttaa arvioimaan tuotoksia, mutta ei osoita, että agentti on turvallinen.
- **Ne eivät korvaa asiantuntijaa.** Skilli löytää aukot ja kysyy oikeat kysymykset, mutta hiljaisen tiedon kirjaaminen vaatii ihmisen, joka tietää vastaukset.
- **Oikeaa käyttäjää ei vielä ole.** Kaikki testit on tehty kuvitteellisella aineistolla.

## Versiot

Muutokset ovat tiedostossa `CHANGELOG.md`. Versio 1.1 julkaistiin 17.12.2026.

Marram Oy · marram.one · CC BY 4.0
