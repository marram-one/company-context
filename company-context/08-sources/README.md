# 08-sources · lähdeaineisto

Ohje ihmiselle. Agentti löytää aineistot [index.md](index.md)-tiedostosta.

## Mitä tähän kansioon kuuluu

Isot aineistot, joista yrityksen tieto on peräisin: käyttö- ja huolto-ohjeet, kalibrointiohjeet, laiteohjelmiston julkaisutiedotteet, vanhat tietopankkiartikkelit ja laatukäsikirja. Ne kertovat, mitä yritys tietää. Kansion muut tiedostot kertovat, mitä yritys on päättänyt. Ristiriidassa päätös voittaa.

**Ei kuulu tänne.** Säännöt, lupaukset ja työtavat. Kun lähteestä löytyy sääntö, se kirjoitetaan oikeaan tiedostoon, ja lähde merkitään sen otsakkeen `sources`-kenttään.

## Miten lähde tallennetaan

Jokaisesta lähteestä pidetään kolme asiaa rinnakkain:

1. **Alkuperäinen** sellaisenaan, esimerkiksi PDF. Se voi olla kansiossa tai sen ulkopuolella, kuten SharePointissa tai laatujärjestelmässä.
2. **Markdown-versio koneelle.** Taulukot, kuvat ja kaksipalstainen teksti muutetaan muotoon, jonka agentti lukee oikein. Otsakkeessa on `type: Source`.
3. **Tarkistusmuistio** Markdown-version lopussa: mitä lähteestä poimittiin, mikä oli vanhentunutta tai ristiriidassa ja mihin tiedostoon tieto vietiin.

Esimerkki: [customer-support/kb-0142-e12-error.md](customer-support/kb-0142-e12-error.md) on vanha tietopankkiartikkeli, jonka tarkistuksessa löytyi vanhentunut raja-arvo.

## Mikä tässä on työlästä

Lähteiden valmistelu on kansion raskain työ. Käyttöohjeessa voi olla satoja sivuja, kaksipalstaisia taulukoita, kuvia ja saman ohjeen eri versioita eri malleille. Vanhoissa tietopankkiartikkeleissa on usein ohjeita, jotka eivät enää pidä paikkaansa. Jokainen lähde pitää tarkistaa alkuperäistä vasten, ja jokaisesta pitää merkitä, mitä mallia ja versiota se koskee. Merkinnät kootaan toiminnon lähdekarttaan, esimerkiksi [tuotetuen lähdekarttaan](../03-functions/customer-support/source-map.md).

## Kansiorakenne

Lähteet järjestetään toiminnon mukaan, koska toiminnon vetäjä tuntee omat lähteensä:

```
08-sources/
├── customer-support/    käyttöohjeet, tietopankkiartikkelit, julkaisutiedotteet
├── field-service/       kalibrointi- ja huolto-ohjeet
└── quality/             laatukäsikirja ja menettelyohjeet
```

## Valinnaiset lähteet

| Kansio | Milloin tarvitaan |
|---|---|
| `video-transcripts/` | Koulutusvideoiden ja webinaarien litteroinnit, jos niissä on ohjeita, joita ei ole kirjoitettu muualle |
| `regulatory/` | Standardit ja viranomaisohjeet, joihin säännöt perustuvat |
| `contracts/` | Sopimuspohjat, jos agentti tarvitsee niistä ehtoja |

## Miten kansio pysyy ajan tasalla

- Kun uusi versio lähteestä julkaistaan, Markdown-versio tehdään uudelleen ja tarkistetaan.
- Vanha versio merkitään tilaan `deprecated` ja siirretään arkistoon.
- Lähdekartta päivitetään samana päivänä.
