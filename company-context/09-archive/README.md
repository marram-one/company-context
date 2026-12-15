# 09-archive · arkisto

Tämä tiedosto on ohje ihmiselle. Agenteilla ei ole pääsyä tähän kansioon, ja siksi kansiossa ei ole `index.md`-tiedostoa eikä juuren sisällysluettelo mainitse sitä.

## Mitä tähän kansioon kuuluu

Korvatut versiot ja tiedostot, joita ei enää käytetä. Arkisto vastaa kysymykseen, mikä ohje oli voimassa tiettynä päivänä. Agentin ei pidä koskaan vastata vanhan version perusteella.

**Rajaus tehdään käyttöoikeuksilla.** Pelkkä ohje ei riitä, koska moni agentti lukee kaiken, mihin sillä on pääsy.

## Kun tiedosto korvataan

1. Vanha versio siirretään tänne, ja nimen perään lisätään versio, esimerkiksi `prices-and-terms-v2.2.md`.
2. Vanhan otsakkeen `status` muutetaan arvoon `deprecated`, ja `superseded_by`-kenttään kirjoitetaan uuden tiedoston polku.
3. Muutos kirjataan juuren [log.md](../log.md)-tiedostoon.

Esimerkki: [prices-and-terms-v2.2.md](prices-and-terms-v2.2.md).

## Gitissä

Gitissä historia säilyy versionhallinnassa, joten arkistoa ei välttämättä tarvita. Arkisto on silti hyödyllinen, jos vanhoja versioita pitää näyttää auditoijalle ilman Git-osaamista.
