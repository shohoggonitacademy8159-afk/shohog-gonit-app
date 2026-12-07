# src/sq/<cid>_<ch>.json → সংক্ষিপ্ত, src/sq/cq_<cid>_<ch>.json → সৃজনশীল, cqb_<cid>_<ch>.json → বোর্ড সৃজনশীল (শেষে যোগ); www/sq.js লেখে (অ্যাপের ভেতরের প্রশ্নব্যাংক)
import json, glob, os, re, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from syllabus_hide import hidden
here=os.path.dirname(os.path.abspath(__file__)); SQ={}; CQ={}
for f in sorted(glob.glob(os.path.join(here,'*.json'))):
    m=re.match(r'(cqb_|cqs_|cq_|sqb_)?([a-z0-9]+?)_(\d+)\.json$',os.path.basename(f))
    if not m: continue
    d=(CQ if m.group(1) in ('cqb_','cqs_','cq_') else SQ).setdefault(m.group(2),{})
    if m.group(1) in ('cqb_','cqs_','sqb_'): d[m.group(3)]=d.get(m.group(3),[])+json.load(open(f))   # বোর্ড প্রশ্ন: অধ্যায়ের সৃজনশীলের শেষে
    else: d[m.group(3)]=json.load(open(f))
    if not m.group(1) or m.group(1)=='sqb_':   # সিলেবাস-বহির্ভূত সংক্ষিপ্ত প্রশ্ন বাদ (syllabus_hide.py)
        d[m.group(3)]=[x for x in d[m.group(3)] if not hidden(m.group(2),m.group(3),x.get('q',''),x.get('n'))]
js=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
sys.path.insert(0,os.path.join(here,'..')); import encjs
QB=json.load(open(os.path.join(here,'qb_sets.json'))) if os.path.exists(os.path.join(here,'qb_sets.json')) else []
encjs.write(os.path.join(here,'..','..','www','sq.js'),{'SOHOG_SQ':SQ,'SOHOG_CQ':CQ,'SOHOG_QB':QB},'সংক্ষিপ্ত ও সৃজনশীল প্রশ্ন (src/sq/build_sq.py থেকে তৈরি)')
print('SQ',{k:sum(map(len,d.values())) for k,d in SQ.items()},'CQ',{k:{c:len(v) for c,v in d.items()} for k,d in CQ.items()})
