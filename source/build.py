import json
lat=json.load(open('/home/claude/build/latin.json'))
ta=json.load(open('/home/claude/build/ta_auto.json'))
hi=json.load(open('/home/claude/build/hi_auto.json'))
play={k:[v] for k,v in json.load(open('/home/claude/build/play.json')).items()}
data={'play':play,'latin':lat,'ta':ta,'hi':hi}
js=json.dumps(data,ensure_ascii=False,separators=(',',':'))
t=open('/home/claude/build/template.html').read()
assert '/*STROKES*/{}' in t
out=t.replace('/*STROKES*/{}',js)
import os
os.makedirs('/home/claude/build/site',exist_ok=True)
open('/home/claude/build/site/index.html','w').write(out)
print(len(out)//1024,'KB')
