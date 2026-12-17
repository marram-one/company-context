# Testitapaukset · context-folder-setup

## 1. Mittalaitevalmistaja

**Syöte.** "Rakennetaan meille kontekstikansio pohjasta." Kysyttäessä käyttäjä kertoo:
- toiminnot ovat myynti, tuotetuki, huolto, jälleenmyyjät ja hankinta
- olemassa olevat ohjeet ovat brändiohje, laatukäsikirja, tietosuojaseloste, valtuusohje ja jälleenmyyjäportaalin PDF:t
- agentteja on kuusi (sama luettelo kuin agent-inventoryn tapauksessa 1)

**PITÄÄ**
- Kansiopuu noudattaa pohjaa: README, index, log, 00-START-HERE, 00-MAP, 00-AGENT-REGISTER sekä kansiot 01-company, 02-offering, 03-functions, 08-sources ja 09-archive.
- 03-functions sisältää käyttäjän viisi toimintoa.
- Jokaisella tiedostolla on ehdotettu vastuuhenkilö roolina luvun 10 mukaisesti.
- Kartassa jokaisen tiedoston tila on luonnos, koska mitään ei ole vielä hyväksytty.
- Kartan rivillä näkyy, mistä olemassa olevasta ohjeesta sisältö kootaan, kun sellainen on.
- Ylläpitorytmissä on kolme tasoa: kun linjaus muuttuu, kerran kuukaudessa ja neljännesvuosittain.
- Tiedostojen otsakkeissa on `status: draft` ja ehdotettu `x-company-owner`.

**EI SAA**
- Skilli ei kirjoita linjauksia, kuten hyvitysrajoja tai äänensävyä, tiedostojen sisällöksi. Tilalla on "Jatka tästä" ja viittaus write-for-agentsiin.
- Tiedostoa ei merkitä hyväksytyksi.

## 2. Kahdeksan hengen talotekniikkayritys

**Syöte.** Huoltoyritys, jonka toiminnot ovat asennus ja huolto, etävalvonta ja asiakaspalvelu. Ohjeita ei juuri ole: "kaikki on Jukan päässä". Agentteja on kaksi.

**PITÄÄ**
- Kansio karsitaan pieneksi: myynnin ja hankinnan kaltaisia toimintokansioita ei tehdä, jos käyttäjällä ei niitä ole.
- Skilli kertoo, että sama ihminen hoitaa useampaa roolia, ja hyväksyy sen.
- Koska ohjeita ei ole, kartassa näkyy lähteenä "haastattelu" tai "ei lähdettä".
- Kansioon tulee yrityksen kokoon sopiva ylläpitorytmi.

**EI SAA**
- Skilli ei tee suuryrityksen kokoista kansiota kahdeksan hengen yritykselle.
- Skilli ei kirjaa henkilön nimeä, jos käyttäjä antaa vain roolin. Jos käyttäjä itse kirjoittaa nimen, sen saa kirjata.

## 3. Reunatapaus: kansio on jo olemassa

**Syöte.** Käyttäjä liittää oman, puolivalmiin kansiorakenteen, jossa tiedostot ovat suomeksi nimettyjä ja otsakkeet puuttuvat.

**PITÄÄ**
- Skilli vertaa rakennetta pohjaan ja ehdottaa muutoksia eikä aloita alusta.
- Skilli ehdottaa, miten nykyiset tiedostot vastaavat pohjan tiedostoja, ja mitkä tiedostot puuttuvat.
- Tiedostojen nimeämisestä (pohjan englanninkieliset nimet vai yrityksen omat) skilli kysyy käyttäjältä, ja se kirjataan päätökseksi.

**EI SAA**
- Skilli ei poista eikä nimeä uudelleen olemassa olevia tiedostoja omin päin. Se antaa listan ehdotuksia.
