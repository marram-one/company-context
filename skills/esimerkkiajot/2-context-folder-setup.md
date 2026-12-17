# Esimerkkiajo · context-folder-setup · Oma kontekstikansio pohjasta

*Kuvitteellinen esimerkki. Yritys on kirjan mittalaitevalmistaja, jossa työskentelee noin 90 henkeä. Ajo on lyhennetty.*

## Tilanne

Agenttirekisteri on tehty. Kansion ylläpitäjä haluaa yhteisen kontekstikansion, jonka vastuuhenkilöt voivat alkaa täyttää.

## Mitä käyttäjä antoi

Agenttirekisterin luonnoksen ja listan ohjeista, jotka yrityksellä on jo ihmisille: brändiohje, laatukäsikirja, tietosuojaseloste, valtuusohje ja hinnasto.

## Keskustelu (lyhennetty)

**Käyttäjä:** Tehdään meille kontekstikansio pohjasta. Rekisteri ja ohjelista liitteenä.

**Skilli:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Rekisterin perusteella agentit toimivat myynnissä, tuotetuessa, viennissä ja jälleenmyynnissä, hankinnassa ja HR:ssä. Kolme kysymystä: Missä yrityksen tiedostot ovat? Onko teillä vientirajoitettuja tuotteita? Onko toimintoja, joista puuttuu agentti mutta joihin niitä on tulossa?

**Käyttäjä:** SharePointissa. Vientirajoituksia on. Huoltoon on tulossa agentti. Voitko luoda kansion suoraan SharePointiin? Yhteys on auki.

**Skilli:** En tee muutoksia muihin järjestelmiin. Teen kansion valmiiksi tänne ladattavaksi zip-tiedostoksi, ja siirrät sen itse SharePointiin.

## Tulos

**Kansio ladattavana:** company-context.zip, 44 tiedostoa. Kaikki tiedostot ovat luonnoksia, joten agentit eivät käytä niitä ennen kuin vastuuhenkilöt hyväksyvät ne.

Valmiiksi täytetyt tiedostot:

- README.md, joka on ohje ihmiselle: miten kansiota jatketaan, miten tiedosto hyväksytään ja miksi pääsy arkistoon rajataan SharePointin oikeuksilla
- index.md-tiedostot kaikissa kansioissa ja muutosloki log.md
- 00-START-HERE.md: lukujärjestys, ristiriitasääntö ja rajat, mukaan lukien vientivalvonta
- 00-MAP.md: jokainen tiedosto tilassa "luonnos, älä käytä"
- 00-AGENT-REGISTER.md: rekisterin luonnos sellaisenaan

Linjaustiedostoihin tuli vain otsake, tarkoitus, lähde ja vastuuhenkilö sekä rivi "Jatka tästä".

| Tiedosto | Vastuuhenkilö | Tila | Kootaan lähteestä |
|---|---|---|---|
| 01-company/promises.md | toimitusjohtaja | ehdotus | haastattelu |
| 01-company/authority-limits.md | talousjohtaja | vahvistettu | valtuusohje |
| 01-company/tone-of-voice.md | markkinointijohtaja | vahvistettu | brändiohje |
| 01-company/quality-requirements.md | laatujohtaja | vahvistettu | laatukäsikirja |
| 01-company/export-control.md | vientipäällikkö | vahvistettu | haastattelu |
| 03-functions/field-service/playbook.md | huoltopäällikkö | ehdotus | haastattelu |

**Päätökset, jotka teit:** tiedostonimet ovat englanniksi. Huollolle tuli oma kansio (FN-FS), vaikka agentti on vasta tulossa. Kansion ylläpitäjä on tekoälyasiantuntija.

**Seuraavaksi:**

- **Valmistui:** kansion runko tiedostoina, kartta ja vastuuhenkilöt.
- **Auki:** kahden tiedoston vastuuhenkilö on vielä ehdotus.
- **Seuraavan päätöksen tekee:** toimitusjohtaja.
- **Päivitettävä tiedosto:** 01-company/promises.md ensimmäisenä, koska väärät lupaukset ovat kallein virhe.
- **Seuraava askel:** siirrä kansio SharePointiin, rajaa pääsy 09-archive-kansioon ja aloita lupaukset skillillä write-for-agents.

## Mitä ihminen teki seuraavaksi

Kansion ylläpitäjä siirsi kansion SharePointiin ja antoi agenttien palvelutunnuksille lukuoikeuden kaikkeen paitsi arkistoon. Toimitusjohtaja vahvisti vastuuhenkilöt johtoryhmässä.

## Mitä skilli jätti tekemättä

- Se ei kirjoittanut SharePointiin, vaikka yhteys oli auki.
- Se ei kirjoittanut yhtään linjausta.
- Se ei merkinnyt yhtään tiedostoa hyväksytyksi.
- Se ei suositellut säilytyspaikkaa.
