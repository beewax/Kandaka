from pathlib import Path
import json,hashlib
from html.parser import HTMLParser
r=Path(__file__).resolve().parents[1]
base=Path('D:/Kandaka-builds/animation-preflight-20261201')
images=['sudan-animation-studio-concept.png','animation-sintel-character.jpg','animation-sintel-environment.jpg']
result={'status':'protected draft; not deployed','images':{},'editions':{}}
result['images']={n:hashlib.sha256((r/'static/images/uploads'/n).read_bytes()).hexdigest() for n in images}
class P(HTMLParser):
    def __init__(self): super().__init__(); self.img=[]; self.h2=0
    def handle_starttag(self,t,a):
        if t=='img': self.img.append(dict(a))
        if t=='h2': self.h2+=1
for lang in ['en','ar']:
    path=base/'pair'/('ar' if lang=='ar' else '')/'development/sudan-animation-industry/index.html'
    html=path.read_text(encoding='utf-8'); p=P(); p.feed(html)
    found=[i for i in p.img if any(n in i.get('src','') for n in images)]
    assert len(found)==3 and p.h2==8,(lang,len(found),p.h2)
    assert all(i.get('alt') for i in found)
    assert all(sum(n in i.get('src','') for i in found)==1 for n in images)
    assert 'https://kandaka.com/ar/development/sudan-animation-industry/' in html
    assert 'https://kandaka.com/development/sudan-animation-industry/' in html
    if lang=='ar': assert 'dir=rtl' in html or 'dir="rtl"' in html
    draft=(r/f'content/development/sudan-animation-industry.{lang}.md').read_text(encoding='utf-8')
    assert 'draft: true' in draft
    result['editions'][lang]={'draft_sha256_lf':hashlib.sha256(draft.encode()).hexdigest(),'body_sha256_lf':hashlib.sha256(draft.split('---',2)[2].encode()).hexdigest(),'render':'8 sections; 3 unique images; localized alt; reciprocal links'}
(r/'docs/animation-preflight-2026-12-01.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
