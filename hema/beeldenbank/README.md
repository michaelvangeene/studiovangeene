# Beeldenbank — De mythe van het gewone

Onderdeel van de bestaande pagina `/hema/`. Geen aparte website of nieuwe hosting.

## Onderhouden

1. Voeg een gecontroleerd record toe aan `collection.json`. Gebruik een unieke `id`.
2. Bewaar de oorspronkelijke objectdata in `records/` en verwijs ernaar in `evidence`.
3. Gebruik `mode: "link"` zolang een herpubliceerbaar beeld en expliciete rechten ontbreken. Vul ontbrekende gegevens als onbekend in; neem geen datum of plaats van een ander beeld over.
4. Gebruik `mode: "image"` alleen bij vastgestelde reproductierechten. Voeg het echte beeld toe in `media/`, met de juiste breedte en hoogte. Bewaar de bron voor het oorspronkelijke beeld in `download` en vermeld wijzigingen. Voorvertoningen zijn uitsluitend proportioneel verkleind tot maximaal 1600 pixels, zonder uitsnede of retouche. Optioneel wijst `fullImage` naar een plaatselijk beeldbestand op oorspronkelijke resolutie voor de vergroting; de drie schuine luchtfoto's gebruiken dit.
5. Voer `python hema/beeldenbank/build.py` uit vanuit de repository. Dit vervangt uitsluitend het gemarkeerde beeldenbankgedeelte in `hema/index.html`.
6. Controleer filters, sortering, vergroting, bronvermelding en mobiele weergave vóór publicatie via de bestaande websiteworkflow.

De HTML bevat alle records ook zonder JavaScript. JavaScript voegt de filters toe; de bestaande `dossier.js` verzorgt de vergroting. CSS is beperkt tot `#beeldenbank`. Er worden geen externe archiefbeelden geladen in de beeldenbank: uitsluitend gecontroleerde lokale reproducties.

## Datums en indeling

`date` is de getoonde datering; `start` en `end` zijn ISO-grenzen voor sortering en overlappende periodefilters. Bij een jaar of decennium zijn dit zoekgrenzen, geen beweerde exacte opnamedatums. “Eind jaren 1920/1980” heeft voor het filter de grenzen 1927–1929/1987–1989. De precieze opnamedatum blijft onbekend. Objecttype en verkorte beeldtitels zijn redactionele zoekhulpen; `context` volgt de oorspronkelijke beschrijving.

`location: "Nederland · plaats onbekend"` betekent dat Nederland in het Rijksmuseum-record staat, maar de vestiging niet. `Niet vermeld` houdt ook het land open.

## Controle 5 december 2026

- 9 Utrechtse foto's uit de volledige Indebuurt-reeks: originele HUA-objectdata, makers, datumbereiken en rechten gecontroleerd; 2 publiek domein en 7 CC BY 4.0. De geciteerde rechtenhouders volgen het record, inclusief eventuele schrijfwijze van het archief.
- 10 oorspronkelijke Rijksmuseum-records uit de reeks van 13: 4 met een expliciet publiek-domeinbeeld, 6 als bronlink. De afzonderlijke records -3, -4 en -5 ontbreken nog. De institutionele objectdata in `records/` bevatten voor de 4 gereproduceerde foto's de beeld-URL en Public Domain Mark.
- 21 historische HEMA-bedrijfsfoto's als bronlink, inclusief de eerste winkel en het interieur van 4 november 1926. Makers en reproductietoestemming zijn niet vastgesteld. De assetnummers zijn digitale Presspage-identifiers, geen verzonnen historische archiefnummers.
- Nationaal Archief: secundaire aanknopingspunten voor de Eindhovense reeks uit 1937 (SFA002000460, SFA002002601, SFA001006435), nog geen geverifieerde originele objectrecords/rechten. Niet als collectie-items geteld.
- Stadsarchief Amsterdam: nog geen geverifieerd afzonderlijk record. Het eerder als Amsterdam aangeduide restaurant aan Beursplein 2 uit 1966 betreft volgens de gevonden beeldbeschrijvingen Rotterdam. Niet aan Amsterdam toegeschreven.
- Delpher: het originele advertentierecord `ddd:010564755:mpeg21:a0156` vermeldt De Telegraaf, 29-10-1926, avond, p. 12, en “Auteursrecht onbekend”. HEMA-identificatie en maker nog niet visueel bevestigd; geen reproductie en niet als collectie-item geteld.
- ReclameArsenaal: de institutionele collectiepagina verwijst naar IADDB. Nog geen afzonderlijk geverifieerd HEMA-record/reproductierecht.

Bekende bronafwijking: HUA 66965 noemt opgravingen in de winter 1977–1978; het bestaande bouwdossier noemt 1976–1977. Beide dateringen zijn zichtbaar gehouden in de recordnotitie, zonder het oorspronkelijke dossier te wijzigen.

## Aanvullende locatieserie — 5 december 2026

De collectie bevat na deze uitbreiding 68 records: 34 lokale foto's en 34 bronverwijzingen.

Toegevoegd zijn 21 originele HUA-foto's: 15 gevel- en steegbeelden, 3 schuine luchtfoto's uit 1985 en 1997 en 3 overzichten vanaf de Domtoren uit 1929, september 1953 en 1982. De opnamen zijn visueel op locatie en beeldinhoud gecontroleerd. De luchtfoto's tonen het HEMA-bouwblok in de ruimere binnenstad; de Domtorenfoto's zijn als `overzicht` ingedeeld, niet als `luchtfoto`.

De opname uit 1916–1917 toont manufacturenmagazijn Maseland, vóór HEMA, op het later naar Oudegracht 137 omgenummerde adres. De steegbeelden zijn opnamen van de directe omgeving; de recordnotities schrijven niet iedere zichtbare gevel automatisch aan HEMA toe.

De 21 foto's hebben 17 CC BY 4.0-, 2 CC0 1.0- en 2 publiek-domeinlicenties. De oorspronkelijke objectdata met licentie, maker, rechtenhouder, beschrijving, datumbereik, bronlink en downloadlink staan per item in `records/`. Alleen de nieuwe beelden zijn proportioneel verkleind; de bestaande beeldbestanden zijn ongewijzigd.

Zeven aanvullende gevelrecords uit 1980–1985 (402991 t/m 402997) staan als bronlink opgenomen. Het archief vermeldt `Licentie onbekend 1.0`; er zijn geen beeldbestanden of thumbnails van gedownload of gepubliceerd.

De typefilters `luchtfoto` en `overzicht` en de periode vóór 1920 zijn toegevoegd. Het datumfilter gebruikt bij onvolledige datums uit het archief alleen de vroegst/laatst mogelijke grens; de getoonde datering suggereert geen precieze opnamedag.

## Bronnen

- [Indebuurt-reeks](https://indebuurt.nl/utrecht/toen-in/hema-bestaat-95-jaar-zo-zag-het-warenhuis-in-utrecht-er-vroeger-uit~226604/)
- [Het Utrechts Archief](https://hetutrechtsarchief.nl/beeldmateriaal/)
- [Rijksmuseum: voorbeeld van de oorspronkelijke objectdata](https://id.rijksmuseum.nl/200504588)
- [HEMA bedrijfscollectie](https://corporate.hema.com/hema-100-jaar/)
- [Delpher-record](https://resolver.kb.nl/resolve?urn=ddd:010564755:mpeg21:a0156)
- [ReclameArsenaal](https://www.reclamearsenaal.nl/de-collecties/)
