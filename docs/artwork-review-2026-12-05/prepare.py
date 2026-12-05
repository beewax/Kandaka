import json, pathlib, hashlib, html
from PIL import Image
p=pathlib.Path(__file__).parent
root=p.parent.parent
en=json.loads((root/'data/artworks.json').read_text(encoding='utf-8-sig'))
ar=json.loads((root/'data/artworks_ar.json').read_text(encoding='utf-8-sig'))
cards=[]; receipt=[]
for oid,title_ar,kind,kind_ar,alt,alt_ar in [
 (561742,'زوج من الأساور أو الخلاخيل','bracelets or anklets','أساور أو خلاخيل','Two dark, open-ended metal rings on a pale background.','حلقتان معدنيتان داكنتان مفتوحتا الطرفين على خلفية فاتحة.'),
 (561743,'زوج من الأقراط','earrings','أقراط','Two dark metal earrings, one with a coiled fastening, on a pale background.','قرطان معدنيان داكنان، أحدهما ذو جزء ملفوف عند الإغلاق، على خلفية فاتحة.')]:
 d=json.loads((p/f'{oid}.json').read_text(encoding='utf-8'))
 assert d['isPublicDomain'] and d['country']=='Nubia (Sudan)'
 source=d['objectURL']; assert not any(x['source']==source for x in en)
 note=f"These copper-alloy {kind} come from Faras in Nubia, in present-day Sudan. The Met dates them to the Meroitic period, 270 BCE–320 CE, and records Cemetery 1, Grave 489 as their findspot. Their maker is unrecorded."
 anote=f"هذه القطع من سبائك النحاس، ويصنفها المتحف بأنها {kind_ar}، من فرس في النوبة، في السودان الحالي. يؤرخها المتروبوليتان بالعصر المروي، ٢٧٠ قبل الميلاد–٣٢٠ ميلادية، ويسجل المقبرة ١، المدفن ٤٨٩ موضعاً لاكتشافها. اسم الصانع غير موثّق. العنوان العربي ترجمة تحريرية."
 credit=f"The Metropolitan Museum of Art · Gift of Oxford University Expedition to Nubia, 1926 · Object {d['accessionNumber']} · Photographer unrecorded"
 acredit=f"متحف المتروبوليتان للفنون · هدية بعثة جامعة أكسفورد إلى النوبة، ١٩٢٦ · القطعة {d['accessionNumber']} · اسم المصور غير موثّق"
 e=dict(title=d['title'],artist='Maker unrecorded',date='270 BCE–320 CE',genre='Metalwork / jewellery · Sudan / Nubia',source=source,image=f'/images/artworks/faras-{oid}.jpg',alt=alt,collection=credit,rights='Public domain · CC0 · Met Open Access',license_url='https://creativecommons.org/publicdomain/zero/1.0/',homepage_group='sudan-nubia',note=note)
 a=dict(title=title_ar,artist='اسم الصانع غير موثّق',date='٢٧٠ قبل الميلاد–٣٢٠ ميلادية',genre='أشغال معدنية / حُلي · السودان / النوبة',alt=alt_ar,collection=acredit,rights='ملك عام · CC0 · الإتاحة المفتوحة لمتحف المتروبوليتان',note=anote)
 en.insert(0,e); ar[source]=a
 im=p/f'{oid}.jpg'
 receipt.append(dict(object_id=oid,source=source,image_url=d['primaryImage'],dimensions=Image.open(im).size,sha256=hashlib.sha256(im.read_bytes()).hexdigest(),object_dimensions=d['dimensions'],image_capture_date='Unspecified',pixels_inspected=True,approval='PENDING',commit=None,deployment=None,publication=None))
 cards.append(f'<article><h2>{html.escape(e["title"])}</h2><img src="{oid}.jpg" alt="{alt}"><p>{note}</p><p>Maker unrecorded · 270 BCE–320 CE</p><p>{credit}</p><p>Public domain · CC0</p><div lang="ar" dir="rtl"><h2>{title_ar}</h2><p>{anote}</p><p>{a["artist"]} · {a["date"]}</p><p>{acredit}</p><p>{a["rights"]}</p></div><a href="{source}">Museum record / سجل المتحف</a></article>')
(p/'data').mkdir(exist_ok=True)
for name,obj in [('artworks.json',en),('artworks_ar.json',ar)]: (p/'data'/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(p/'receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(p/'REVIEW.html').write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Faras jewellery — owner review</title><style>body{max-width:950px;margin:30px auto;padding:16px;font:18px/1.6 sans-serif}img{width:100%;height:auto}article{margin-bottom:50px}</style><h1>Proposed artworks / أعمال مقترحة</h1><p>Owner review only — not published. Arabic titles are editorial translations. Exact original photographs, uncropped.</p>'+''.join(cards),encoding='utf-8')
(p/'STATUS.txt').write_text('5 December 2026: LOCAL pictured review only. Two nonduplicate Faras metalwork objects; original Met images and public-domain object records checked. API records, dimensions, exact hashes and bilingual proposed data retained here. Production data unchanged; no homepage_since assigned before actual approved release. Latest origin/main 231acba adds news and one unrelated draft photo; gallery data unchanged. Compared catalogue source identities and photo-stream object IDs/accession numbers: no duplicates found. Contemporary Sudan Art Archive investigated: copyright remains with artists/estates/institutions; no general reproduction permission established, so no modern artwork copied. Owner visual approval pending for each candidate. No commit, deployment or publication. Existing rotation not tested in this review.\n',encoding='utf-8')
print('Prepared two bilingual pictured review candidates; production files unchanged.')
