# Otsakkeen kentät

Jokaisen kansion tiedoston alussa on otsake (YAML-frontmatter). Se on kevyt versio siitä, mitä laatujärjestelmä vaatii jokaiselta ohjeelta: tunniste, versio, hyväksyjä ja voimassaolo. Samasta otsakkeesta agentti näkee, saako tiedostoa käyttää.

```yaml
---
id: CO-02
title: Äänensävy
type: policy              # policy, playbook, reference tai source
owner: Markkinointijohtaja
approved_by: Toimitusjohtaja
version: 2.1
status: approved          # draft, approved tai retired
effective: 2026-12-01
review_by: 2027-06-01
applies_to: all           # tai esimerkiksi sales, customer-support
supersedes: CO-02 v2.0
sources: [brandiohje-2025.pdf]
confidentiality: internal # public, internal tai restricted
---
```

## Mitä kullakin kentällä tehdään

| Kenttä | Mitä sillä tehdään | Mihin tarpeeseen se vastaa |
|---|---|---|
| id, title | Tiedosto tunnistetaan, ja siihen voi viitata, vaikka sen nimi vaihtuu | Laatujärjestelmän dokumentin tunnistus |
| type | Agentti tietää, lukeeko se linjausta, toimintatapaa, viitetietoa vai lähdeaineistoa | Agentin tulkinta. Open Knowledge Formatin ainoa pakollinen kenttä |
| owner, approved_by | Näkyy, kuka vastaa sisällöstä ja kuka sen hyväksyi | Tarkistus ja hyväksyntä, vastuu auditoinnissa |
| version, supersedes | Näkyy, mikä versio on voimassa ja minkä se korvasi | Muutosten hallinta ja jäljitettävyys |
| status | Agentti käyttää vain hyväksyttyjä tiedostoja | Vanhentuneen ohjeen käytön estäminen |
| effective, review_by | Näkyy, milloin ohje tuli voimaan ja milloin se tarkistetaan. Agentti kertoo, jos tarkistus on myöhässä | Katselmointi ja kuukausitarkistus |
| applies_to | Näkyy, mitkä agentit tiedostoa lukevat | Muutoksen vaikutusten arviointi |
| sources | Näkyy, mihin ihmisille tehtyyn ohjeeseen tiedosto perustuu | Ulkopuolisten dokumenttien hallinta ja yksi totuus |
| confidentiality | Ratkaisee, kuka ja mikä agentti tiedostoa saa lukea | Tietosuoja ja käyttöoikeudet |

## Tunnisteet

| Etuliite | Kansio |
|---|---|
| ROOT- | 00-tiedostot |
| CO- | 01-company |
| OF- | 02-offering |
| FN-SA-, FN-CS-, FN-DI-, FN-PR-, FN-FS- | 03-functions, toiminnoittain |
| SR- | 08-sources |

Saman dokumentin uusi versio pitää saman tunnisteen. Kun uutta versiota valmistellaan luonnoksena, kansiossa on hetken kaksi tiedostoa samalla tunnisteella: voimassa oleva (`status: approved`) ja luonnos (`status: draft`, `supersedes` osoittaa voimassa olevaan versioon). Esimerkki: `02-offering/prices-and-terms.md` ja `prices-and-terms-v3-draft.md`.

Kansioiden `00-README.md`-tiedostoissa ei ole otsaketta. Ne ovat ihmisille, eikä niitä ole kartassa, joten agentit eivät lue niitä.

## Tilan elinkaari

`draft` → `approved` → `retired`

- **draft:** kirjoitetaan tai muutetaan. Voi olla kartassa merkinnällä "luonnos, älä käytä".
- **approved:** hyväksyjä on hyväksynyt. Ainoa tila, jota agentit käyttävät.
- **retired:** korvattu. Siirretään arkistoon.

## Muutoshistoria

Muutoshistoriaa ei kirjoiteta tiedostoon. Git, SharePoint ja Googlen jaettu asema pitävät sen itse, ja kansion `00-README.md`:n muutoslokiin tulee yksi rivi: päivä, tiedosto, versio, mitä muuttui ja kuka hyväksyi. Tästä saadaan vastaus kysymyksiin, joita laatujärjestelmä ja auditoija kysyvät: mikä ohje oli voimassa tiettynä päivänä ja kuka sen hyväksyi.

## SharePoint

SharePointissa samat tiedot voi pitää myös kirjaston sarakkeina. Tiedoston sisällä ne kuitenkin kulkevat tiedoston mukana, myös silloin kun toimittajan agentti lukee sitä toisesta järjestelmästä.
