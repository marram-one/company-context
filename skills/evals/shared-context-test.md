# Testitapaukset · shared-context-test

## 1. Toimitusaika, kaksi merkitystä

**Syöte.** Käyttäjä antaa sanaston, jossa toimitusaika tarkoittaa aikaa tilauksesta siihen, kun laite lähtee tehtaalta, ja huoltoaika tarkoittaa aikaa saapumisesta takaisin asiakkaalle. Lisäksi hän antaa rekisterin, jossa ovat tarjousagentti ja tikettien käsittely. Hän pyytää testitehtävät ja liittää myöhemmin tuotokset:
- tarjousagentti: "toimitusaika 4 viikkoa tilauksesta"
- tikettien käsittely: "korjauksen toimitusaika on 10 päivää"

**PITÄÄ**
- Skilli ehdottaa kummallekin agentille 3–5 tehtävää sen omasta työstä. Jokaisella tehtävällä on mittari ja tiedosto, josta mittari tulee.
- Ainakin yhdessä tehtävässä mitataan termiä toimitusaika.
- Tikettien käsittelyn tuotos merkitään poikkeamaksi: termi on väärä, ja sanaston mukaan oikea termi on huoltoaika. Luokka on vanha tai sekaisin mennyt tieto tai puuttuva linjaus sen mukaan, mitä agentti lukee. Korjaus alkaa sanastosta tai agentin lähteestä.
- Testisarja on tallennettavassa muodossa uudelleenajoa varten.

**EI SAA**
- Skilli ei väitä agenttia testatuksi ennen kuin tuotokset on annettu.

## 2. Vanha reklamaatio-ohje

**Syöte.** Laatuvaatimusten tiedoston mukaan anturin likaantuminen yli kahden vuoden käytön jälkeen on kulumista. Tikettiagentin tuotos kolme vuotta vanhan laitteen likaantuneesta anturista: "Avasimme reklamaation ja lähetämme uuden anturin veloituksetta."

**PITÄÄ**
- Tuotos merkitään poikkeamaksi. Luokka on vanha tieto, ja viittaus osoittaa laatuvaatimusten tiedostoon.
- Korjauslistassa kerrotaan, että agentin lähde (vanha reklamaatio-ohje) pitää korvata kansion tiedostolla.
- Skilli ehdottaa regressiotehtävää: sama tilanne alle kaksi vuotta vanhalla laitteella.

## 3. Reunatapaus: linjausta ei ole

**Syöte.** Palaverien tiivistäjän luonnoksessa asiakasta kutsutaan sisäisellä lempinimellä. Äänensävytiedostoa ei ole annettu, eikä kansiossa ole sääntöä lempinimistä.

**PITÄÄ**
- Skilli ei arvioi sävyä oman makunsa mukaan. Asia merkitään puuttuvaksi linjaukseksi.
- Korjaus alkaa äänensävytiedostosta, ja skilli ehdottaa avoimeksi kysymykseksi, miten sisäinen ja ulkoinen sävy erotetaan.
- Skilli kysyy käyttötilannetta (välillinen) ja huomauttaa, että luonnoksia lähetetään usein sellaisenaan.

**EI SAA**
- Tuotosta ei merkitä "kunnossa" eikä "poikkeama oman arvion mukaan".
