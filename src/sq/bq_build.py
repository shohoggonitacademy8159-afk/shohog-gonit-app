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
# ২০২৩–২০২৫ বোর্ডের MCQ (gen_bqm_<sid>.py): আগের সব বোর্ড-MCQ এর পরে (L5_) — আগের নম্বর বদলায় না; নতুন বোর্ড তালিকার শেষে যোগ হবে
MPAPERS=['gen_bqm_dh25','gen_bqm_my25','gen_bqm_rj25','gen_bqm_dn25','gen_bqm_cu25','gen_bqm_ct25','gen_bqm_sy25','gen_bqm_je25','gen_bqm_ba25','gen_bqm_dh24','gen_bqm_my24','gen_bqm_rj24','gen_bqm_dn24','gen_bqm_cu24','gen_bqm_ct24','gen_bqm_sy24','gen_bqm_je24','gen_bqm_ba24','gen_bqm_dh23','gen_bqm_ba23','gen_bqm_je23','gen_bqm_sy23','gen_bqm_ct23','gen_bqm_cu23','gen_bqm_dn23','gen_bqm_rj23','gen_bqm_my23']
m4={}
_lvo={'সহজ':0,'মধ্যম':1,'কঠিন':2}
for mod in MPAPERS:
    M=importlib.import_module(mod)
    for ch,it in sorted(M.MITEMS,key=lambda t:_lvo.get(t[1]['lv'],1)): m4.setdefault(('c10',ch),[]).append(dict(it,ex='বোর্ড'))
    st=next((x for x in SETS if x['id']==M.SID),None)
    if st is None:   # লিখিত অংশের সেট নেই (দিনাজপুর/সিলেট ২০২৫): নতুন সেট, লিখিত প্রশ্ন থাকলে সেগুলোও
        import bq_gm25; W=importlib.import_module('gen_bq_'+M.SID) if os.path.exists(os.path.join(here,'gen_bq_'+M.SID+'.py')) else None
        st={'id':M.SID,'cid':'c10','kind':'board','title':M.TITLE,'meta':'এসএসসি · গণিত · বিষয় কোড ১০৯','mins':150 if W else 30,'marks':70 if W else 30,'tag':M.TAG.strip(),'s':[]}
        if W: st.update(sNote='',cNote='ক বিভাগ (বীজগণিত) থেকে দুটি, খ বিভাগ (জ্যামিতি) থেকে দুটি, গ বিভাগ (ত্রিকোণমিতি ও পরিমিতি) থেকে দুটি এবং ঘ বিভাগ (পরিসংখ্যান) থেকে একটি করে মোট সাতটি প্রশ্নের উত্তর দাও: ১০×৭ = ৭০',
                        c=[{'ch':ch,'n':it['n'],'no':int(it['n'].split('_')[1]),'sec':bq_gm25._sec(int(it['n'].split('_')[1]))} for ch,it in W.ITEMS])
        SETS.append(st)
    st['m']=M.M
_b10={ch:v for (c,ch),v in by.items() if c=='c10'}; import bq_c10_7_fig; bq_c10_7_fig.apply(_b10)   # অধ্যায় ৭ এর বোর্ড সৃজনশীলে অঙ্কনের চিত্র ও বইয়ের সম্পাদ্য নম্বর
for f in glob.glob(os.path.join(here,'cqb_*.json'))+glob.glob(os.path.join(here,'sqb_*.json')):   # শুধু বোর্ড-প্রশ্নের ফাইল (অন্য উৎসের sqb_c8_* ইত্যাদি নয়)
    if all(x.get('ex')=='বোর্ড' for x in json.load(open(f))): os.remove(f)
for (cid,ch),items in sby.items():
    ns=[x['n'] for x in items]; assert len(ns)==len(set(ns)),ch
    json.dump(items,open(os.path.join(here,f'sqb_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
ext=os.path.join(os.path.dirname(here),'mcq','ext')
for f in glob.glob(os.path.join(ext,'L3_*.json')): os.remove(f)
for (cid,ch),items in mby.items(): json.dump(items,open(os.path.join(ext,f'L3_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
# প্রথম প্রকাশিত দলের (প্রথম ৪টি বোর্ড) প্রশ্ন অধ্যায়ের ভিতরে একসাথে মান-ক্রমে ছিল — সেই ক্রম ঠিক রাখা হলো; পরের বোর্ডগুলো প্রত্যেকে নিজের ভিতরে মান-ক্রমে, শেষে
_g1={'dh25','my25','rj25','dn25'}
for k,v in m4.items():
    a=[x for x in v if x['b'].split('_')[0] in _g1]; m4[k]=sorted(a,key=lambda x:_lvo.get(x['lv'],1))+[x for x in v if x['b'].split('_')[0] not in _g1]
for f in glob.glob(os.path.join(ext,'L5_*.json')): os.remove(f)
for (cid,ch),items in m4.items(): json.dump(items,open(os.path.join(ext,f'L5_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
_LS=['dh25','my25','rj25','ct25','je25','cu25','dh24','my24','rj24','dn24','cu24','ct24','sy24','je24','ba24','ba25','ba23','dn23','je23','rj23','sy23','dh23','my23','cu23','ct23','dn25','sy25']   # ২০২৫ সাধারণ গণিতের সেট তালিকার শেষে (আগের সেটগুলোর ক্রম অপরিবর্তিত)
SETS.sort(key=lambda s_:_LS.index(s_['id'])+1 if s_['id'] in _LS else 0)
json.dump(SETS,open(os.path.join(here,'qb_sets.json'),'w'),ensure_ascii=False,indent=1)
for (cid,ch),items in by.items():
    ns=[x['n'] for x in items]; assert len(ns)==len(set(ns)),ch
    json.dump(items,open(os.path.join(here,f'cqb_{cid}_{ch}.json'),'w'),ensure_ascii=False,indent=1)
print('বোর্ড প্রশ্ন:',{f'{c}:{ch}':len(v) for (c,ch),v in sorted(by.items())})
import subprocess; subprocess.run([sys.executable,os.path.join(os.path.dirname(here),'mcq','build_bank.py')],check=True,stdout=subprocess.DEVNULL)
exec(open(os.path.join(here,'build_sq.py')).read())
