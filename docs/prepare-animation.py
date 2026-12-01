from pathlib import Path
import json, re, shutil
R=Path(__file__).resolve().parents[1]
review=R/'docs/animation-review-2026-12-01'
heads_ar=['البداية بالأشخاص والبرنامج','ماذا يفعل الاستوديو فعلياً؟','ثلاثة أشكال للدعم العام','أمثلة تستحق الاقتباس المدروس','ابنِ طريقاً إلى الجمهور','موّل العمل كاملاً','من الفيلم القصير إلى السينما','الثقافة تحتاج إلى مساحة للتنفّس']
names=['animation-sintel-character.jpg','animation-sintel-environment.jpg']
originals=['character_Sintel-model-sheet.jpg','environments-06-Ishtar-2.jpg']
for src,dst in zip(originals,names): shutil.copyfile(review/'images'/src,R/'static/images/uploads'/dst)
for lang in ['en','ar']:
    ar=lang=='ar'
    lines=(review/f'article.{lang}.txt').read_text(encoding='utf-8-sig').splitlines()
    title=lines[0] if ar else 'Sudan on Screen: Building an Animation Industry, One Good Production at a Time'
    alt='رسم تخيلي لفنانين سودانيين يعملون على تصميم الشخصيات واللوحات القصصية في استوديو مستوحى من أم درمان' if ar else 'Concept illustration of Sudanese artists developing characters and storyboards in an Omdurman-inspired animation studio'
    desc='كيف يمكن للتكليفات العامة والتدريب المدفوع والإنتاج المحلي أن تدعم الرسوم المتحركة للتعليم والتلفزيون والسينما في السودان.' if ar else 'How public commissions, paid training and local productions could support Sudanese animation for schools, television and film.'
    fm={'title':title,'author':'كنداكة' if ar else 'Kandaka','category':'Development','description':desc,'tags':['Sudan','animation','culture','education','development'],'draft':True,'date':'2026-12-01T17:40:00Z','cover':{'image':'/images/uploads/sudan-animation-studio-concept.png','alt':alt,'relative':False}}
    intro='*الغلاف: رسم تصوّري أصلي مولّد بالذكاء الاصطناعي باستخدام OpenAI لصالح كنداكة، مستوحى من أم درمان. ليس صورة فوتوغرافية ولا توثيقاً لاستوديو قائم.*' if ar else '*Cover: original AI-generated concept illustration made with OpenAI for Kandaka, inspired by Omdurman. It is neither a photograph nor documentation of an existing studio.*'
    out=[intro,'']; n=0
    for line in lines[2:]:
        if line.startswith('[Image:') or line.startswith('[الصورة:'):
            alt2=(['لوحة تصميم شخصية سينتل من إعداد ديفيد ريفوي، تعرض الشخصية من زوايا متعددة','تصميم ديفيد ريفوي لبيئة مدينة خيالية في فيلم سينتل'] if ar else ['David Revoy character model sheet for Sintel, showing the character from multiple angles','David Revoy environment concept for the fictional city in Sintel'])[n]
            cap=('مثال تقني من فيلم أجنبي خيالي، وليس تصويراً للسودان. ديفيد ريفوي / سينتل. دون تعديل.' if ar else 'Technical example from a foreign fantasy film, not a depiction of Sudan. David Revoy / Sintel. Unmodified.')
            out += [f'![{alt2}](/images/uploads/{names[n]})','',f'*{cap} [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). ['+('صفحة الفنان والمصدر' if ar else 'Artist and source')+'](https://www.davidrevoy.com/article45/sintel-art-direction).*']; n+=1
        elif line.startswith('Source: ') or line.startswith('المصدر: '):
            url=line.split(' ',1)[1]; out+=['',f'['+('المصدر' if ar else 'Source')+f']({url})']
        elif line in heads_ar or (not ar and line and line.isupper()): out.append('## '+line)
        else: out.append(line)
    assert n==2
    body='\n'.join(out).strip()+'\n'
    yaml=[]
    for key,value in fm.items():
        if key=='cover':
            yaml.append('cover:')
            yaml.extend('  '+k+': '+json.dumps(v,ensure_ascii=False) for k,v in value.items())
        else: yaml.append(key+': '+json.dumps(value,ensure_ascii=False))
    text='---\n'+'\n'.join(yaml)+'\n---\n\n'+body
    dest=R/f'content/development/sudan-animation-industry.{lang}.md'; dest.write_text(text,encoding='utf-8')
    isolated=Path('D:/Kandaka-builds/animation-preflight-20261201/content/development'); isolated.mkdir(parents=True,exist_ok=True)
    (isolated/dest.name).write_text(text.replace('draft: true','draft: false',1),encoding='utf-8')
print('Prepared protected bilingual pair and isolated render copies; approved prose retained.')

