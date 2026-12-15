# Yhteinen konteksti · ohje ihmiselle

Tämä tiedosto on ohje ihmiselle, joka rakentaa ja ylläpitää kansiota. Agentit eivät lue sitä. Agentti aloittaa tiedostosta [00-START-HERE.md](00-START-HERE.md) ja löytää kansion sisällön [index.md](index.md)-tiedostosta.

> *Kansion esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan, jolla on noin 90 työntekijää. Korvaa se omallasi.*

## Mikä tämä kansio on

Yrityksen yhteinen konteksti kaikille sen tekoälyagenteille: miten yritys puhuu, mitä se lupaa, mitä se myy ja mitä se maksaa, mitkä ovat rajat ja miten kukin toiminto tekee työnsä. Jokaisella tiedostolla on vastuuhenkilö, joka vastaa samasta asiasta jo ihmisille.

Kansio noudattaa [Open Knowledge Format](../docs/okf.md) -määrittelyä (versio 0.3). Se on tavallisia Markdown-tiedostoja, joiden alussa on otsake. Kansion voi viedä mihin tahansa työkaluun, ja minkä tahansa toimittajan agentti voi lukea sitä.

## Kansion rakenne

```
company-context/
├── README.md                ohje ihmiselle (tämä tiedosto)
├── index.md                 sisällysluettelo agentille (OKF)
├── log.md                   muutosloki (OKF)
├── 00-START-HERE.md         agentille: lukujärjestys ja ristiriitasääntö
├── 00-MAP.md                kartta: tarve → tiedosto → tila
├── 00-AGENT-REGISTER.md     yrityksen agentit ja mitä kukin lukee
├── 01-company/              koko yritystä koskevat säännöt
├── 02-offering/             tuotteet, palvelut, hinnat ja ehdot
├── 03-functions/            toimintojen työtavat
├── 08-sources/              käsikirjat ja muut isot aineistot
└── 09-archive/              korvatut versiot, agenttien ulottumattomissa
```

Numerot kertovat lukujärjestyksen ja jättävät väliin tilaa uusille kansioille. Jokaisessa kansiossa on `README.md` ihmiselle ja `index.md` agentille.

## Kolme tasoa

1. **Yritys** (`01-company/`, `02-offering/`) kertoo, mikä pätee kaikkialla.
2. **Toiminto** (`03-functions/`) kertoo, miten kukin toiminto tekee työnsä. Se tarkentaa yrityksen tasoa mutta ei kumoa sitä.
3. **Agentin työohje** on agentin omassa ympäristössä, eikä se ole tässä kansiossa. Pohja: [templates/agent-work-instruction-template.md](../templates/agent-work-instruction-template.md).

Ristiriidassa ylempi taso voittaa. Poikkeukseen tarvitaan ylemmän tason vastuuhenkilön hyväksyntä, ja poikkeus kirjataan ylemmän tason tiedostoon.

## Missä järjestyksessä kansio rakennetaan

1. **Lupaukset, valtuusrajat ja siirto ihmiselle** (`01-company/`). Ne estävät kalleimmat virheet.
2. **Tuotteet ja hinnat** (`02-offering/`). Ilman niitä agentti keksii.
3. **Sen toiminnon kansio, jossa agentteja on eniten** (`03-functions/`). Yleensä tuotetuki tai myynti.
4. **Äänensävy ja sanasto.** Ne vaativat eniten esimerkkejä.
5. **Lähteet**, joita ensimmäinen toiminto tarvitsee (`08-sources/`).
6. **Kartta ja agenttirekisteri** päivitetään jokaisen vaiheen jälkeen.

## Jokainen tiedosto on ohje

Jokaisessa pohjan tiedostossa on neljä osaa:

- **Otsake**, jonka jokainen kenttä on selitetty kommentilla. Kenttien täysi selitys: [docs/header-fields.md](../docs/header-fields.md). Laajimmin kommentoitu malli on [01-company/tone-of-voice.md](01-company/tone-of-voice.md).
- **Ohjelaatikko**, joka kertoo, mitä varten tiedosto on, mistä se kootaan, ketä kuullaan ja mikä menee yleensä pieleen. Poista laatikko, kun tiedosto on valmis.
- **Osiot**, joiden alussa on rivi "Ohje.". Poista ohjerivit, kun osio on täytetty.
- **Esimerkit** ja merkintä *Jatka tästä*. Korvaa esimerkit omillasi ja jatka listaa.

Agentti ohittaa ohjelaatikot ja ohjerivit, mutta ne vievät tilaa ja voivat hämätä. Poista ne ennen kuin kytket agentin tiedostoon.

## Vastuuhenkilöt

| Kansio tai tiedosto | Vastuuhenkilö |
|---|---|
| Kansio kokonaisuutena, 00-tiedostot, index.md ja log.md | Kansion ylläpitäjä (tehtävä, ei nimike) |
| 01-company/ | Kunkin tiedoston vastuuhenkilö, katso [01-company/README.md](01-company/README.md) |
| 02-offering/ | Myyntijohtaja, tekniset tiedot tuotepäällikkö |
| 03-functions/ | Kunkin toiminnon vetäjä |
| 08-sources/ | Kunkin aineiston vastuuhenkilö |

## Ylläpito

Ylläpidon rytmi ja kuukausikatsaus: [docs/maintenance.md](../docs/maintenance.md). Agenttien kytkeminen kansioon: [docs/connecting-agents.md](../docs/connecting-agents.md).
