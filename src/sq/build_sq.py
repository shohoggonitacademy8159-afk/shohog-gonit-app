# src/sq/<cid>_<ch>.json → সংক্ষিপ্ত, src/sq/cq_<cid>_<ch>.json → সৃজনশীল, cqb_<cid>_<ch>.json → বোর্ড সৃজনশীল (শেষে যোগ); www/sq.js লেখে (অ্যাপের ভেতরের প্রশ্নব্যাংক)
import json, glob, os, re, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from syllabus_hide import hidden
here=os.path.dirname(os.path.abspath(__file__)); SQ={}; CQ={}; CQB_IDS=set()
for f in sorted(glob.glob(os.path.join(here,'*.json'))):
    m=re.match(r'(cqb_|cqs_|cqz_|cqn_|cq_|sqb_)?([a-z0-9]+?)_(\d+)\.json$',os.path.basename(f))
    if not m: continue
    d=(CQ if m.group(1) in ('cqb_','cqs_','cqz_','cqn_','cq_') else SQ).setdefault(m.group(2),{})
    if m.group(1) in ('cqb_','cqs_','cqz_','cqn_','sqb_'): d[m.group(3)]=d.get(m.group(3),[])+json.load(open(f))   # বোর্ড প্রশ্ন: অধ্যায়ের সৃজনশীলের শেষে
    else: d[m.group(3)]=json.load(open(f))
    if m.group(1)=='cqb_': CQB_IDS.update((m.group(2),m.group(3),x.get('n')) for x in json.load(open(f)))
    if not m.group(1) or m.group(1)=='sqb_':   # সিলেবাস-বহির্ভূত সংক্ষিপ্ত প্রশ্ন বাদ (syllabus_hide.py)
        d[m.group(3)]=[x for x in d[m.group(3)] if not hidden(m.group(2),m.group(3),x.get('q',''),x.get('n'))]
# সাধারণ গণিত ৪র্থ অধ্যায়ের সৃজনশীল → উচ্চতর গণিত ৯ম অধ্যায় (অ্যাপের তালিকার ৪১–৫৫ নং বাদে সব; ব্যবহারকারীর নির্দেশ ২০২৬-১২-০৭)
MOVE_C10_4=['b%d'%i for i in range(1,41)]+['bx4','bx5']; EXMAP={'4.1':'9.1','4.2':'9.2','4.3':'9.2'}
_src=CQ['c10']['4']; _mv=[x for n in MOVE_C10_4 for x in _src if x.get('n')==n]; assert len(_mv)==len(MOVE_C10_4)
CQ['c10']['4']=[x for x in _src if x.get('n') not in MOVE_C10_4]
_h9=CQ.setdefault('c10h',{}).get('9',[]); _isb=lambda x:('c10h','9',x.get('n')) in CQB_IDS   # বোর্ড প্রশ্ন সরানো প্রশ্নগুলোর পরে — আগের নম্বর বদলায় না
CQ['c10h']['9']=[x for x in _h9 if not _isb(x)]+[dict(x,n='g4'+x['n'],ex=EXMAP.get(x.get('ex'),x.get('ex'))) for x in _mv]+[x for x in _h9 if _isb(x)]
# পরে যোগ হওয়া বোর্ড সেটের সৃজনশীল প্রশ্ন অধ্যায়ের একদম শেষে (অধ্যায়ে বোর্ড প্রশ্নের পরে অন্য প্রশ্ন থাকলেও আগের নম্বর বদলায় না)
BQ_LATE=('dh25_','rj25_','ct25_','je25_','cu25_','dh24q_','my24_','rj24_','dn24_','cu24_','ct24_','sy24_','je24_','ba24_','ba25_','ba23_','dn23_','je23_','rj23_','sy23_','dh23_','my23q_','cu23q_','ct23_','hcq_')
_late=lambda x: str(x.get('n','')).startswith(BQ_LATE)
for _c in CQ.values():
    for _k,_v in _c.items(): _c[_k]=[x for x in _v if not _late(x)]+[x for x in _v if _late(x)]
# নতুন যোগ (cqn_ ফাইল, n = 'x<ব্যাচ>_…'): অধ্যায়ের একদম শেষে — আগের সব প্রশ্নের (বোর্ডসহ) নম্বর অপরিবর্তিত থাকে
_newq=lambda x: str(x.get('n','')).startswith('x')
for _c in CQ.values():
    for _k,_v in _c.items(): _c[_k]=[x for x in _v if not _newq(x)]+[x for x in _v if _newq(x)]
import fix_ans; print('সংশোধন',fix_ans.apply(CQ,SQ))   # রিভিশনে পাওয়া ভুল ও অসম্পূর্ণ সমাধান
js=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
sys.path.insert(0,os.path.join(here,'..')); import encjs
QB=json.load(open(os.path.join(here,'qb_sets.json'))) if os.path.exists(os.path.join(here,'qb_sets.json')) else []
import enx_build
ENX,_enx_skip=enx_build.build()
if _enx_skip: print('ENX skipped',len(_enx_skip))
encjs.write(os.path.join(here,'..','..','www','sq.js'),{'SOHOG_SQ':SQ,'SOHOG_CQ':CQ,'SOHOG_QB':QB,'SOHOG_ENX':ENX},'সংক্ষিপ্ত ও সৃজনশীল প্রশ্ন (src/sq/build_sq.py থেকে তৈরি)')
print('SQ',{k:sum(map(len,d.values())) for k,d in SQ.items()},'CQ',{k:{c:len(v) for c,v in d.items()} for k,d in CQ.items()})
