import pathlib,json,sys,threading,http.server,functools,hashlib,urllib.request
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2]
out=pathlib.Path('D:/Kandaka-builds/artwork-release-20261205');out.mkdir(exist_ok=True)
base=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8876'
if base.startswith('http://127'):
 server=http.server.ThreadingHTTPServer(('127.0.0.1',8876),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(out/'production')))
 threading.Thread(target=server.serve_forever,daemon=True).start()
en=json.loads((root/'data/artworks.json').read_text(encoding='utf-8'));ar=json.loads((root/'data/artworks_ar.json').read_text(encoding='utf-8'))
items=[x for x in en if x['source'].endswith(('561742','561743'))];results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(channel='chrome',headless=True)
 for lang in ['en','ar']:
  for section in ['', 'images/']:
   for width in [1280,390]:
    page=browser.new_page(viewport={'width':width,'height':900})
    url=base+('/ar/' if lang=='ar' else '/')+section
    page.goto(url,wait_until='domcontentloaded',timeout=60000)
    page.locator('#artwork-heading').scroll_into_view_if_needed()
    for item in items:
     x=item|ar[item['source']] if lang=='ar' else item
     card=page.locator('article[data-artwork-id="'+item['source']+'"]')
     assert card.count()==1 and card.is_visible(),(url,item['title'],'invisible')
     card.scroll_into_view_if_needed()
     for field in ['title','artist','date','genre','note','collection','rights']:
      assert x[field] in card.inner_text(),(url,field)
     im=card.locator('img'); assert im.get_attribute('alt')==x['alt']
     im.evaluate('(i)=>i.loading="eager"');page.wait_for_function('(s)=>{let i=document.querySelector(s);return i.complete&&i.naturalWidth>0}',arg='article[data-artwork-id="'+item['source']+'"] img')
     im.evaluate('(i)=>i.decode()'); assert im.evaluate('(i)=>getComputedStyle(i).objectFit')=='contain'
     assert card.locator('a[href="'+item['license_url']+'"]').count()==1
    if lang=='ar':assert page.locator('html').get_attribute('dir')=='rtl'
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(url,width,'overflow')
    page.locator('#artwork-heading').scroll_into_view_if_needed()
    label=f'{"local" if base.startswith("http://127") else "live"}-{lang}-{section.replace("/","") or "home"}-{width}'
    page.wait_for_timeout(500); page.screenshot(path=str(out/f'{label}.png'))
    results.append(dict(url=url,width=width,full_text=True,loaded_uncropped_images=True,rtl=lang=='ar',no_overflow=True))
    page.close()
 browser.close()
for item in items:
 data=urllib.request.urlopen(base+item['image'],timeout=30).read()
 assert hashlib.sha256(data).digest()==hashlib.sha256((root/'static'/item['image'].lstrip('/')).read_bytes()).digest()
(out/('local.json' if base.startswith('http://127') else 'live.json')).write_text(json.dumps(results,indent=2),encoding='utf-8')
print('PASS: eight desktop/mobile gallery/homepage checks; both images exact hash')
