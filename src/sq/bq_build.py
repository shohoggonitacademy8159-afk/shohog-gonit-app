# সব বোর্ড-প্রশ্নের ফাইল (gen_bq_*.py) মিলিয়ে cqb_c10_<ch>.json লেখে, তারপর www/sq.js বানায়
# চালাও: python3 src/sq/bq_build.py   (নতুন বোর্ডের প্রশ্ন: gen_bq_<বোর্ড><সাল>.py বানিয়ে নিচের তালিকায় যোগ করো)
import json, os, sys, glob, importlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
PAPERS=['gen_bq_my25','gen_bq_dn25','gen_bq_sy25','gen_bq_dh26','gen_bq_my26','gen_bq_rj26','gen_bq_dn26','gen_bq_cu26','gen_bq_ct26','gen_bq_sy26','gen_bq_je26','gen_bq_dh26h','gen_bq_p5mt1','gen_bq_ba26h','gen_bq_je26h','gen_bq_ct26h','gen_bq_sy26h','gen_bq_cu26h','gen_bq_dn26h','gen_bq_my26h']
by={}; sby={}; mby={}; SETS=[]
for mod in PAPERS:
    M=importlib.import_module(mod)
    for ch,it in getattr(M,'ITEMS',[]): by.setdefault(ch,[]).append(it)
    for ch,it in getattr(M,'SITEMS',[]): sby.setdefault(ch,[]).append(it)   # বোর্ডের সংক্ষিপ্ত প্রশ্ন → sqb_c10_<ch>.json
    _lvo={'সহজ':0,'মধ্যম':1,'কঠিন':2}
    for ch,it in sorted(getattr(M,'MITEMS',[]),key=lambda t:_lvo.get(t[1]['lv'],1)): mby.setdefault((M.SET['cid'],ch),[]).append(dict(it,ex=getattr(M,'MEX','বোর্ড')))   # প্রতিটি বোর্ড নিজের ভিতরে মান-ক্রমে, নতুন বোর্ড শেষে — আগের নম্বর বদলায় না   # বোর্ডের MCQ → src/mcq/ext/L3_<cid>_<ch>.json
    if hasattr(M,'SET'): SETS.append(M.SET)                                # প্রশ্নব্যাংকের পূর্ণ সেট → qb_sets.json
import bq_c10_7_fig; bq_c10_7_fig.apply(by)   # অধ্যায় ৭ এর বোর্ড সৃজনশীলে অঙ্কনের চিত্র ও বইয়ের সম্পাদ্য নম্বর
for f in glob.glob(os.path.join(here,'cqb_c10_*.json'))+glob.glob(os.path.join(here,'sqb_c10_*.json')): os.remove(f)
for ch,items in sby.items():
    ns=[x['n'] for x in items]; assert len(ns)==len(set(ns)),ch
    json.dump(items,open(os.path.join(here,f'sqb_c10_{ch}.json'),'w'),ensure_ascii=False,indent=1)
ext=os.path.join(os.path.dirname(here),'mcq','ext')
for f in glob.glob(os.path.join(ext,'L3_*.json')): os.remove(f)
for (cid,ch),items in mby.items(): json.dump(items,open(os.path.join(ext,f'L3_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
json.dump(SETS,open(os.path.join(here,'qb_sets.json'),'w'),ensure_ascii=False,indent=1)
for ch,items in by.items():
    ns=[x['n'] for x in items]; assert len(ns)==len(set(ns)),ch
    json.dump(items,open(os.path.join(here,f'cqb_c10_{ch}.json'),'w'),ensure_ascii=False,indent=1)
print('বোর্ড প্রশ্ন:',{ch:len(v) for ch,v in sorted(by.items())})
import subprocess; subprocess.run([sys.executable,os.path.join(os.path.dirname(here),'mcq','build_bank.py')],check=True,stdout=subprocess.DEVNULL)
exec(open(os.path.join(here,'build_sq.py')).read())
