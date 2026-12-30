import json, urllib.request, datetime, xml.etree.ElementTree as ET
FEEDS = ['https://en.chessbase.com/feed', 'https://lichess.org/@/Lichess/blog.atom']
A = '{http://www.w3.org/2005/Atom}'

items = []
for url in FEEDS:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'satranc-haber'})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
        for e in (root.findall('.//item') or root.findall(A + 'entry'))[:4]:
            link = e.findtext('link') or e.find(A + 'link').get('href')
            title = e.findtext('title') or e.findtext(A + 'title')
            items.append({'tr_title': title, 'de_title': title, 'tr': '', 'de': '', 'link': link.strip()})
    except Exception as err:
        print('Kaynak okunamadi:', url, err)
if not items:
    raise SystemExit('Hic haber alinamadi')

with open('haberler.json', 'w', encoding='utf-8') as f:
    json.dump({'date': datetime.date.today().isoformat(), 'items': items}, f, ensure_ascii=False)

# AI ozeti yazisini sayfadan kaldir
page = open('index.html', encoding='utf-8').read()
page = page.replace(' • KI-Zusammenfassung', '').replace(' • Yapay zekâ özeti', '')
open('index.html', 'w', encoding='utf-8').write(page)
