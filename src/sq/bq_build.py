# সব বোর্ড-প্রশ্নের ফাইল (gen_bq_*.py) মিলিয়ে cqb_c10_<ch>.json লেখে, তারপর www/sq.js বানায়
# চালাও: python3 src/sq/bq_build.py   (নতুন বোর্ডের প্রশ্ন: gen_bq_<বোর্ড><সাল>.py বানিয়ে নিচের তালিকায় যোগ করো)
import json, os, sys, glob, importlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
PAPERS=['gen_bq_my25','gen_bq_dn25','gen_bq_sy25','gen_bq_dh26','gen_bq_my26','gen_bq_rj26','gen_bq_dn26','gen_bq_cu26','gen_bq_ct26','gen_bq_sy26','gen_bq_je26','gen_bq_dh26h','gen_bq_p5mt1','gen_bq_ba26h','gen_bq_je26h','gen_bq_ct26h','gen_bq_sy26h','gen_bq_cu26h','gen_bq_dn26h','gen_bq_my26h','gen_bq_rj26h','gen_bq_dh25','gen_bq_rj25','gen_bq_ct25','gen_bq_je25','gen_bq_cu25','gen_bq_dh24','gen_bq_my24','gen_bq_rj24','gen_bq_dn24','gen_bq_cu24','gen_bq_ct24','gen_bq_sy24','gen_bq_je24','gen_bq_ba24','gen_bq_ba25','gen_bq_ba23','gen_bq_dn23','gen_bq_je23','gen_bq_rj23','gen_bq_sy23','gen_bq_dh23','gen_bq_my23','gen_bq_cu23','gen_bq_ct23','gen_bq_h11_1','gen_bq_h11c1','gen_bq_h11c2','gen_bq_h11c3','gen_bq_h11c4']
# যেসব সেটের লিখিত অংশ পরে যোগ হয়েছে (MCQ আগে থেকে ছিল): তাদের লিখিত প্রশ্ন অধ্যায়ের একদম শেষে, এই ক্রমে — আগের নম্বর বদলায় না
WLATE=['gen_bq_dn26h','gen_bq_cu26h','gen_bq_ct26h','gen_bq_sy26h','gen_bq_je26h','gen_bq_ba26h']
by={}; sby={}; mby={}; SETS=[]; _late={}
for mod in PAPERS:
    M=importlib.import_module(mod)
    _cid=M.SET['cid'] if hasattr(M,'SET') else getattr(M,'CID','c10')   # বিষয় (c10 সাধারণ, c10h উচ্চতর) → cqb_<cid>_<ch>.json / sqb_<cid>_<ch>.json
    if mod in WLATE: _late[mod]=(_cid,M)
    else:
        for ch,it in getattr(M,'ITEMS',[]): by.setdefault((_cid,ch),[]).append(it)
        for ch,it in getattr(M,'SITEMS',[]): sby.setdefault((_cid,ch),[]).append(it)   # বোর্ডের সংক্ষিপ্ত প্রশ্ন → sqb_<cid>_<ch>.json
    _lvo={'সহজ':0,'মধ্যম':1,'কঠিন':2}
    for ch,it in sorted(getattr(M,'MITEMS',[]),key=lambda t:_lvo.get(t[1]['lv'],1)): mby.setdefault((_cid,ch),[]).append(dict(it,ex=getattr(M,'MEX','বোর্ড')))   # প্রতিটি বোর্ড নিজের ভিতরে মান-ক্রমে, নতুন বোর্ড শেষে — আগের নম্বর বদলায় না   # বোর্ডের MCQ → src/mcq/ext/L3_<cid>_<ch>.json
    if hasattr(M,'SET'): SETS.append(M.SET)                                # প্রশ্নব্যাংকের পূর্ণ সেট → qb_sets.json
for mod in WLATE:
    _cid,M=_late[mod]
    for ch,it in getattr(M,'ITEMS',[]): by.setdefault((_cid,ch),[]).append(it)
    for ch,it in getattr(M,'SITEMS',[]): sby.setdefault((_cid,ch),[]).append(it)
_b10={ch:v for (c,ch),v in by.items() if c=='c10'}; import bq_c10_7_fig; bq_c10_7_fig.apply(_b10)   # অধ্যায় ৭ এর বোর্ড সৃজনশীলে অঙ্কনের চিত্র ও বইয়ের সম্পাদ্য নম্বর
for f in glob.glob(os.path.join(here,'cqb_*.json'))+glob.glob(os.path.join(here,'sqb_*.json')): os.remove(f)
for (cid,ch),items in sby.items():
    ns=[x['n'] for x in items]; assert len(ns)==len(set(ns)),ch
    json.dump(items,open(os.path.join(here,f'sqb_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
ext=os.path.join(os.path.dirname(here),'mcq','ext')
for f in glob.glob(os.path.join(ext,'L3_*.json')): os.remove(f)
for (cid,ch),items in mby.items(): json.dump(items,open(os.path.join(ext,f'L3_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
_LS=['dh25','my25','rj25','ct25','je25','cu25','dh24','my24','rj24','dn24','cu24','ct24','sy24','je24','ba24','ba25','ba23','dn23','je23','rj23','sy23','dh23','my23','cu23','ct23']   # ২০২৫ সাধারণ গণিতের সেট তালিকার শেষে (আগের সেটগুলোর ক্রম অপরিবর্তিত)
SETS.sort(key=lambda s_:_LS.index(s_['id'])+1 if s_['id'] in _LS else 0)
json.dump(SETS,open(os.path.join(here,'qb_sets.json'),'w'),ensure_ascii=False,indent=1)
for (cid,ch),items in by.items():
    ns=[x['n'] for x in items]; assert len(ns)==len(set(ns)),ch
    json.dump(items,open(os.path.join(here,f'cqb_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
print('বোর্ড প্রশ্ন:',{f'{c}:{ch}':len(v) for (c,ch),v in sorted(by.items())})
import subprocess; subprocess.run([sys.executable,os.path.join(os.path.dirname(here),'mcq','build_bank.py')],check=True,stdout=subprocess.DEVNULL)
exec(open(os.path.join(here,'build_sq.py')).read())
