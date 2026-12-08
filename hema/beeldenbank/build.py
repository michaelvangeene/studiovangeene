"""Rebuild only the marked image-bank section of ../index.html; no dependencies."""
import json,html,pathlib,re
ROOT=pathlib.Path(__file__).resolve().parent
def esc(v):return html.escape(str(v),quote=True)
def link(url,label):return f'<a href="{esc(url)}">{esc(label)} ↗</a>'
def render(item):
 attrs=f'data-bank-item data-start="{esc(item["start"])}" data-end="{esc(item["end"])}" data-location="{esc(item["location"])}" data-types="{esc(" ".join(item["types"]))}" data-mode="{item["mode"]}"'
 image=''
 if item['mode']=='image':
  assert item['rightsUrl'].startswith(('https://creativecommons.org/publicdomain/mark/','https://creativecommons.org/publicdomain/zero/','https://creativecommons.org/licenses/by/4.0/'))
  path=ROOT/item['image'];assert path.is_file(),path
  full_image=item.get('fullImage',item['image']);assert (ROOT/full_image).is_file()
  image=f'<a class="media" data-image href="./beeldenbank/{esc(full_image)}" aria-label="Vergroot {esc(item["title"])}"><img src="./beeldenbank/{esc(item["image"])}" alt="{esc(item["context"])}" width="{item["width"]}" height="{item["height"]}" loading="lazy" decoding="async"><span class="zoom" aria-hidden="true">⤢</span></a>'
 rights=link(item['rightsUrl'],item['rights']) if item['rightsUrl'] else esc(item['rights'])
 caption=f'<figcaption class="caption"><strong>{esc(item["title"])}</strong><span>{esc(item["date"])} · {esc(item["place"])}</span><span>{esc(item["maker"])} / {esc(item["archive"])} · {esc(item["number"])}</span><span>{rights} · {link(item["source"],"Origineel record")}</span></figcaption>'
 details=f'<details class="bank-details"><summary>Context en brongegevens</summary><p>{esc(item["context"])}</p><dl><dt>Reeks</dt><dd>{esc(item["series"])}</dd><dt>Maker</dt><dd>{esc(item["maker"])}</dd><dt>Rechthebbende</dt><dd>{esc(item["holder"] or "Niet vermeld")}</dd><dt>Gecontroleerd</dt><dd>{esc(item["verified"])}</dd></dl>'
 if item.get('note'):details+=f'<p>{esc(item["note"])}</p>'
 if item.get('download'):details+=f'<p>{link(item["download"],"Beeld bij de bron")}</p>'
 details+='</details>'
 if item['mode']=='link':details=f'<p class="bank-link-note">Alleen bij de bron te bekijken.</p>'+details
 return f'<article class="bank-item" id="{esc(item["id"])}" {attrs}><figure>{image}{caption}</figure>{details}</article>'
data=json.loads((ROOT/'collection.json').read_text(encoding='utf-8'));items=data['items']
assert len({i['id'] for i in items})==len(items)
for i in items:
 assert i['mode'] in ['image','link'] and i['source'].startswith('https://')
 assert i['start']<=i['end']
items.sort(key=lambda i:(i['start'],i['end'],i['id']))
images=[i for i in items if i['mode']=='image'];links=[i for i in items if i['mode']=='link']
locations=sorted({i['location'] for i in items})
location_series=[i for i in items if i['series'] in ['Utrecht · gevelaanzichten','Utrecht · stegen langs het HEMA-bouwblok','Utrecht · schuine luchtfoto’s van de binnenstad','Utrecht · overzichten vanaf de Domtoren']]
location_images=[i for i in location_series if i['mode']=='image']
location_note=f'<p>De aanvullende locatieserie bevat {len(location_images)} foto’s en {len(location_series)-len(location_images)} bronverwijzingen van het HEMA-bouwblok tussen Oudegracht en Steenweg en de aangrenzende stegen. Daaronder zijn {sum("luchtfoto" in i["types"] for i in location_images)} schuine luchtfoto’s en {sum("overzicht" in i["types"] for i in location_images)} overzichten vanaf de Domtoren. Deze zijn afzonderlijk gefilterd: een foto vanaf een toren wordt niet als luchtfoto aangeduid. Het beeld van 1916–1917 toont het pand als manufacturenmagazijn Maseland, vóór de komst van HEMA. De zeven aanvullende bronverwijzingen zijn gevelopnamen uit 1980–1985 met een onbekende licentie; er worden geen thumbnails van overgenomen.</p>' if location_series else ''
section=f'''<!-- BEGIN HEMA BEELDENBANK (generated; edit beeldenbank/collection.json) -->
<section id="beeldenbank" aria-labelledby="titel-beeldenbank">
  <header class="section-head"><div><p class="kicker">De mythe van het gewone · groeiende collectie</p><h2 id="titel-beeldenbank">Beeldenbank</h2></div><p>HEMA door de tijd: de winkel, de dingen en de mensen. Bekijk {len(images)} vrij te publiceren foto’s en {len(links)} verwijzingen naar oorspronkelijke beelden. Onbekende gegevens blijven als zodanig vermeld.</p></header>
  <form class="bank-tools" hidden role="search" aria-label="Beeldenbank filteren">
    <label>Zoeken<input name="query" type="search" placeholder="Jaartal, straat, maker of archiefnummer"></label>
    <label>Periode<select name="period"><option value="">Alle perioden</option><option value="1/1919">Vóór 1920</option><option value="1920/1939">1920–1939</option><option value="1940/1959">1940–1959</option><option value="1960/1979">1960–1979</option><option value="1980/1999">1980–1999</option><option value="2000/2019">2000–2019</option><option value="2020/2039">2020–heden</option></select></label>
    <label>Locatie<select name="location"><option value="">Alle locaties</option>{''.join(f'<option>{esc(l)}</option>' for l in locations)}</select></label>
    <label>Type<select name="type"><option value="">Alle typen</option>{''.join(f'<option value="{t}">{label}</option>' for t,label in [('gevel','Gevel'),('tekening','Kaart of tekening'),('luchtfoto','Luchtfoto'),('overzicht','Overzicht vanaf hoog standpunt'),('interieur','Interieur'),('product','Product'),('reclame','Reclame'),('gebruiker','Gebruiker')])}</select></label>
    <label>Volgorde<select name="sort"><option value="asc">Oud naar nieuw</option><option value="desc">Nieuw naar oud</option></select></label>
    <button type="reset">Wis filters</button>
  </form>
  <p class="bank-status" role="status" aria-live="polite">{len(images)} beelden · {len(links)} bronverwijzingen</p>
  <p class="bank-empty" hidden>Geen beelden gevonden. Kies een ruimere periode of wis de filters.</p>
  <div class="bank-grid" data-bank-images>{''.join(render(i) for i in images)}</div>
  <div class="bank-links"><h3>Verder kijken bij de bron</h3><p class="note">Deze records zijn wel beschreven, maar het geraadpleegde record geeft geen vrij te gebruiken beeld of geen vastgestelde reproductietoestemming. Daarom tonen we hier alleen de verwijzing.</p><div class="bank-source-grid" data-bank-links>{''.join(render(i) for i in links)}</div></div>
  <details class="bank-coverage"><summary>Over de collectie en nog te onderzoeken bronnen</summary>{location_note}<p>De negen foto’s uit de <a href="https://indebuurt.nl/utrecht/toen-in/hema-bestaat-95-jaar-zo-zag-het-warenhuis-in-utrecht-er-vroeger-uit~226604/">Indebuurt-reeks</a> zijn vergeleken met de oorspronkelijke records van Het Utrechts Archief. Hun dateringen, makers en rechten volgen het archief. De foto uit “1933” is daar gedateerd op 1931–1933. CC BY-beelden worden hier verkleind, zonder uitsnede of inhoudelijke bewerking.</p><p>Van de dertien Rijksmuseum-foto’s in reeks NG-2009-19 zijn tien afzonderlijke objectrecords teruggevonden. Vier daarvan hebben een publiek-domeinbeeld in de geraadpleegde objectdata. De overige zes staan als bronlink vermeld. De records -3, -4 en -5 ontbreken nog. De exacte vestiging is in de teruggevonden records niet vermeld.</p><ul><li><a href="https://corporate.hema.com/hema-100-jaar/">HEMA bedrijfscollectie</a>: 21 historische fotoverwijzingen; publicatietoestemming en ontbrekende makers nog vast te stellen.</li><li><a href="https://www.nationaalarchief.nl/onderzoeken/fotos">Nationaal Archief</a>: de Eindhovense reeks uit 1937 is in secundaire bronnen aangeduid als SFA002000460, SFA002002601 en SFA001006435 (Het Leven / Spaarnestad). Oorspronkelijke records en rechten moeten nog worden bevestigd; deze zijn nog niet als collectie-item opgenomen.</li><li><a href="https://www.amsterdam.nl/stadsarchief/praktische/beeldbank/">Stadsarchief Amsterdam</a>: nog geen geverifieerd afzonderlijk record. Let op: het eerder genoemde zelfbedieningsrestaurant aan Beursplein 2 uit 1966 betreft Rotterdam; deze zoekrichting is geen bewijs voor een Amsterdamse vestiging.</li><li><a href="https://resolver.kb.nl/resolve?urn=ddd:010564755:mpeg21:a0156">Delpher · De Telegraaf, 29 oktober 1926, p. 12</a>: advertentierecord gevonden, maar de inhoudelijke HEMA-identificatie en maker moeten nog worden bevestigd. Delpher vermeldt “Auteursrecht onbekend”; geen reproductie opgenomen.</li><li><a href="https://www.reclamearsenaal.nl/de-collecties/">ReclameArsenaal</a> verwijst voor zijn collecties naar <a href="https://iaddb.org/">IADDB</a>. Een afzonderlijk HEMA-record met vastgestelde beeldrechten ontbreekt nog.</li></ul><p>Controle: {esc(data['checked'])}. Een foto van een oud product is niet automatisch een historische opname. De collectie wordt per geverifieerd record uitgebreid. <a href="./beeldenbank/collection.json">Download collectiegegevens (JSON)</a>.</p></details>
</section>
<!-- END HEMA BEELDENBANK -->'''
path=ROOT.parent/'index.html';page=path.read_text(encoding='utf-8')
start='<!-- BEGIN HEMA BEELDENBANK';end='<!-- END HEMA BEELDENBANK -->'
if start in page:page=re.sub(r'<!-- BEGIN HEMA BEELDENBANK.*?<!-- END HEMA BEELDENBANK -->',lambda _:section,page,flags=re.S)
else:page=page.replace('<section id="archief"',section+'\n<section id="archief"',1)
path.write_text(page,encoding='utf-8')
print(f'Built {len(images)} images and {len(links)} source links into {path}')
