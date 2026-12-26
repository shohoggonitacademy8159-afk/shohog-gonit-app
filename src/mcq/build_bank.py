#!/usr/bin/env python3
"""প্রশ্নব্যাংক জোড়া লাগানো: src/mcq/mcq.json-এর আগের অধ্যায়গুলো অপরিবর্তিত রেখে
নতুন অধ্যায়ের ফাইল (যেমন ch2.json) যোগ করে www/mcq.js লেখে।
(gen.py আবার চালালে অপশনের ক্রম বদলে যেতে পারে, আর প্রকাশিত PDF-এর সাথে মিলবে না; তাই সেটি আর চালানো হয় না।)"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
bank = json.loads((root / 'src/mcq/mcq.json').read_text(encoding='utf-8'))
for ch in ('2', '3', '4', '5', '6', '7', '9', '10', '11', '12', '13', '14', '15', '16', '17'):
    f = root / f'src/mcq/ch{ch}.json'
    if f.exists(): bank['c10'][ch] = json.loads(f.read_text(encoding='utf-8'))
# অধ্যায় ৯ (ত্রিকোণমিতিক অনুপাত): নিজস্ব অতিরিক্ত প্রশ্ন (gen_trig9.py → ch9b.json), অনুশীলনী 9.1, নম্বর 201 থেকে
f9b = root / 'src/mcq/ch9b.json'
if f9b.exists():
    base = [x for x in bank['c10']['9'] if x['n'] <= 200]
    extra = json.loads(f9b.read_text(encoding='utf-8'))
    for i, x in enumerate(extra): x['n'] = 201 + i
    f9c = root / 'src/mcq/ch9c.json'   # ২য় সেট (অভেদ ও মান নির্ণয়), gen_trig9c.py
    if f9c.exists():
        more = json.loads(f9c.read_text(encoding='utf-8'))
        for i, x in enumerate(more): x['n'] = 201 + len(extra) + i
        extra = extra + more
    bank['c10']['9'] = base + extra
# অধ্যায় ১৭ (পরিসংখ্যান): নিজস্ব অতিরিক্ত প্রশ্ন (gen_stat17.py → ch17b.json), নম্বর আগের প্রশ্নের পর থেকে
f17 = root / 'src/mcq/ch17b.json'
if f17.exists():
    base = [x for x in bank['c10']['17'] if x['n'] <= 200]
    extra = json.loads(f17.read_text(encoding='utf-8'))
    for i, x in enumerate(extra): x['n'] = 201 + i
    bank['c10']['17'] = base + extra
# অধ্যায় 8: আগের 100টি (অনুশীলনী-ট্যাগ ছাড়া, PDF-এর সাথে মেলানো) অপরিবর্তিত রেখে অনুশীলনীভিত্তিক প্রশ্ন যোগ
f8 = root / 'src/mcq/ch8x.json'
if f8.exists():
    old8 = [x for x in bank['c10']['8'] if not x.get('ex')]
    new8 = json.loads(f8.read_text(encoding='utf-8'))
    for i, x in enumerate(new8): x['n'] = len(old8) + 1 + i   # প্রশ্ন নম্বর অধ্যায়ের ভিতরে অনন্য রাখতে হবে (পরীক্ষা n দিয়ে প্রশ্ন খোঁজে)
    bank['c10']['8'] = old8 + new8
# উচ্চতর গণিত (দশম, c10h): chh1.json … chh14.json
bank['c10h'] = {}
for ch in range(1, 15):
    f = root / f'src/mcq/chh{ch}.json'
    if f.exists(): bank['c10h'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['h11'] = {}
for ch in range(1, 11):
    f = root / f'src/mcq/chi{ch}.json'
    if f.exists(): bank['h11'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
# একাদশ অধ্যায় ১ (ম্যাট্রিক্স): নিজস্ব অতিরিক্ত প্রশ্ন (gen_mat11.py → chi1b.json), অনুশীলনী 1.A, নম্বর 201 থেকে
fi1 = root / 'src/mcq/chi1b.json'
if fi1.exists():
    base = [x for x in bank['h11']['1'] if x['n'] <= 200]
    extra = json.loads(fi1.read_text(encoding='utf-8'))
    for i, x in enumerate(extra): x['n'] = 201 + i
    bank['h11']['1'] = base + extra
bank['h12'] = {}
for ch in range(1, 11):
    f = root / f'src/mcq/chj{ch}.json'
    if f.exists(): bank['h12'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c8'] = {}
for ch in range(1, 12):
    f = root / f'src/mcq/chk{ch}.json'
    if f.exists(): bank['c8'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c6'] = {}   # ৬ষ্ঠ শ্রেণি গণিত (gen_m.py)
for ch in range(1, 9):
    f = root / f'src/mcq/chm{ch}.json'
    if f.exists(): bank['c6'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c8s'] = {}   # ৮ম শ্রেণি বিজ্ঞান: প্রতি পাঠে 30টি (sci8/*.txt → build_sci8.py)
for ch in range(1, 15):
    f = root / f'src/mcq/chs{ch}.json'
    if f.exists(): bank['c8s'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c6s'] = {}   # ৬ষ্ঠ শ্রেণি বিজ্ঞান: প্রতি পাঠে 40টি (sci6/*.txt → build_sci8.py sci6)
for ch in range(1, 15):
    f = root / f'src/mcq/cht{ch}.json'
    if f.exists(): bank['c6s'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c7s'] = {}   # ৭ম শ্রেণি বিজ্ঞান: প্রতি পাঠে 40টি (sci7/*.txt → build_sci8.py sci7)
for ch in range(1, 15):
    f = root / f'src/mcq/chu{ch}.json'
    if f.exists(): bank['c7s'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c8e'] = {}   # ৮ম শ্রেণি ইংরেজি ২য় পত্র (grammar): eng8/*.txt → build_sci8.py eng8 → chyN.json; শুধু কাস্টম প্রশ্নে
for ch in range(1, 20):
    f = root / f'src/mcq/chy{ch}.json'
    if f.exists(): bank['c8e'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c7b1'] = {}   # ৭ম বাংলা ১ম পত্র: ban71/chN.txt → build_sci8.py ban71 → chaN.json (সপ্তবর্ণা গদ্য ১–৯, কবিতা ১০–১৮; আনন্দপাঠ ১৯–২৭)
for ch in range(1, 28):
    f = root / f'src/mcq/cha{ch}.json'
    if f.exists(): bank['c7b1'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c6b'] = {}   # ৬ষ্ঠ বাংলা ২য় পত্র: ban6/chN.txt → build_sci8.py ban6 → chpN.json (অধ্যায় ১–৮ ব্যাকরণ; ৯–১৪ নির্মিতি রচনামূলক cq_c6b_N)
for ch in range(1, 9):
    f = root / f'src/mcq/chp{ch}.json'
    if f.exists(): bank['c6b'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c7b'] = {}   # ৭ম বাংলা ২য় পত্র: ban7/chN.txt → build_sci8.py ban7 → chbN.json (পাঠ ১–১৯ ব্যাকরণ; ২০–২৪ নির্মিতি রচনামূলক cq_c7b_N)
for ch in range(1, 20):
    f = root / f'src/mcq/chb{ch}.json'
    if f.exists(): bank['c7b'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c8b'] = {}   # ৮ম বাংলা ২য় পত্র: ban8/chN.txt → build_sci8.py ban8 → chgN.json (পাঠ ১–৩০)
for ch in range(1, 31):
    f = root / f'src/mcq/chg{ch}.json'
    if f.exists(): bank['c8b'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c8b1'] = {}   # ৮ম বাংলা ১ম পত্র: ban81/chN.txt → build_sci8.py ban81 → chnN.json (সাহিত্য-কণিকা গদ্য ১–১১, কবিতা ১২–২৪; আনন্দপাঠ ২৫–৩৩)
for ch in range(1, 34):
    f = root / f'src/mcq/chn{ch}.json'
    if f.exists(): bank['c8b1'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c9b1'] = {}   # ৯ম-১০ম বাংলা ১ম পত্র: ban91/chN.txt → build_sci8.py ban91 → chqN.json (গদ্য ১–২৫, কবিতা ২৬–৫৩, উপন্যাস ৫৪, নাটক ৫৫); শুধু কাস্টম প্রশ্নে
for ch in range(1, 56):
    f = root / f'src/mcq/chq{ch}.json'
    if f.exists(): bank['c9b1'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c9b'] = {}   # ৯ম-১০ম বাংলা ২য় পত্র: ban9/chN.txt → build_sci8.py ban9 → chzN.json (পরিচ্ছেদ ১–৪৩, ৫০–৫১); শুধু কাস্টম প্রশ্নে
for ch in range(1, 52):
    f = root / f'src/mcq/chz{ch}.json'
    if f.exists(): bank['c9b'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['c7'] = {}   # ৭ম শ্রেণি গণিত: প্রতি অনুশীলনীতে 150টি, অনুশীলনী-বিহীন অধ্যায়ে 250টি (gen_v.py)
for ch in range(1, 12):
    f = root / f'src/mcq/chv{ch}.json'
    if f.exists(): bank['c7'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['p5'] = {}   # ৫ম শ্রেণি গণিত: প্রতি অধ্যায়ে 150টি (gen_w.py)
for ch in range(1, 11):
    f = root / f'src/mcq/chw{ch}.json'
    if f.exists(): bank['p5'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
bank['p5s'] = {}   # ৫ম শ্রেণি বিজ্ঞান: প্রতি অধ্যায়ে 50টি (sci5/*.txt → build_sci8.py sci5)
for ch in range(1, 14):
    f = root / f'src/mcq/chx{ch}.json'
    if f.exists(): bank['p5s'][str(ch)] = json.loads(f.read_text(encoding='utf-8'))
# ৬ষ্ঠ–৮ম শ্রেণি গণিতের পাটিগণিত অংশে সংখ্যা বাংলা অঙ্কে (৫ম শ্রেণির উৎস-ফাইলেই বাংলা)
BN_ARITH = {'c6': ['1', '2', '3'], 'c7': ['1', '2', '3'], 'c8': ['1', '2', '3']}
_BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
def _bnq(t):   # চিত্রের ফাইলনাম [[…]] অপরিবর্তিত
    import re
    return ''.join(p if p.startswith('[[') else p.translate(_BN) for p in re.split(r'(\[\[.*?\]\])', t))
def bn_arith(bank):
    for c, chs in BN_ARITH.items():
        for ch in chs:
            for x in bank.get(c, {}).get(ch, []):
                x['q'] = _bnq(x['q']); x['o'] = [o.translate(_BN) for o in x['o']]
                if x.get('e'): x['e'] = x['e'].translate(_BN)
                assert len(set(x['o'])) == len(x['o']), (c, ch, x['q'])
bn_arith(bank)

def drop_repeats(qs, keep=2):
    """একই ধাঁচের প্রশ্ন (শুধু সংখ্যা আলাদা) একটি অনুশীলনীতে সর্বোচ্চ `keep`টি; বাকিগুলো del=1
    (মুছে না ফেলে লুকানো — পুরোনো পরীক্ষার খাতায় প্রশ্ন n দিয়ে খুঁজে পাওয়া যায়)।
    উল্টো ক্রমে লেখা একই প্রশ্ন (cos 60° − sin 30° / sin 30° − cos 60°) এবং একই উত্তরের পুনরাবৃত্তিও বাদ।"""
    import re
    tpl = lambda t: re.sub(r'√?\d+(\.\d+)?(/\d+)?°?', '#', re.sub(r'\s+', ' ', t))
    ana = lambda q: (''.join(sorted(re.sub(r'\s+', '', q['q']))), q['o'][q['a']])
    seen, kept, gone = {}, set(), 0
    for q in sorted(qs, key=lambda x: x['n']):
        q.pop('del', None)
        if q.get('b'): continue   # বোর্ড প্রশ্ন কখনো লুকানো হয় না
        k = (q.get('ex'), tpl(q['q'])); g = seen.setdefault(k, [])
        if ana(q) in kept or len(g) >= keep or any(x['o'][x['a']] == q['o'][q['a']] for x in g):
            q['del'] = 1; gone += 1; continue
        g.append(q); kept.add(ana(q))
    return gone

print('ch9 repeats hidden:', drop_repeats(bank['c10']['9']))   # নবম ও দশম (c9 একই ব্যাংক ব্যবহার করে)
import sys as _sys; _sys.path.insert(0, str(root / 'src/sq')); from syllabus_hide import hide_mcq
print('syllabus hidden (base):', hide_mcq(bank))
(root / 'src/mcq/mcq.json').write_text(json.dumps(bank, ensure_ascii=False, indent=1), encoding='utf-8')   # মূল ব্যাংক (PDF এটি থেকে)
# বর্ধিত প্রশ্ন (ext/*.json): প্রতি অংশে আরও 100টি (সহজ 40, মধ্যম 50, কঠিন 10); আগের প্রশ্ন ও নম্বর অপরিবর্তিত
import re as _re
def _cc(lbl):
    m = _re.match(r'[SL]\d*_(\w+?)_(\d+)$', lbl)
    if m: return m.group(1), m.group(2)
    if lbl == '8x': return 'c10', '8'
    if lbl[0] in 'hij': return {'h': 'c10h', 'i': 'h11', 'j': 'h12'}[lbl[0]], lbl[1:]
    return 'c10', lbl
_add = {}
for f in sorted((root / 'src/mcq/ext').glob('*.json')):
    if f.stem.startswith('need') or f.stem.startswith('L'): continue
    c, ch = _cc(f.stem)
    _add.setdefault((c, ch), []).extend(json.loads(f.read_text(encoding='utf-8')))
# L*_<cid>_<ch>.json: পরে যোগ হওয়া প্রশ্ন — আগের সব প্রশ্নের নম্বর না বদলে একেবারে শেষে বসে (ফাইলের ক্রমে)
_late = [(f, _cc(f.stem)) for f in sorted((root / 'src/mcq/ext').glob('L*.json'), key=lambda f: int(_re.match(r'L(\d+)', f.stem).group(1)))]
for (c, ch), items in sorted(_add.items()):
    cur = bank[c][ch]; n0 = max(x['n'] for x in cur)
    order = {lv: i for i, lv in enumerate(('সহজ', 'মধ্যম', 'কঠিন'))}
    items = sorted(items, key=lambda x: (str(x.get('ex') or ''), order[x['lv']]))
    for i, x in enumerate(items):
        x = dict(x); x['n'] = n0 + 1 + i
        if not x.get('ex'): x.pop('ex', None)
        cur.append(x)
for f, (c, ch) in _late:
    cur = bank[c][ch]; n0 = max(x['n'] for x in cur)
    order = {lv: i for i, lv in enumerate(('সহজ', 'মধ্যম', 'কঠিন'))}
    items = json.loads(f.read_text(encoding='utf-8'))
    if not f.stem.startswith(('L3_', 'L5_')): items = sorted(items, key=lambda x: (str(x.get('ex') or ''), order[x['lv']]))   # L3/L5 (বোর্ড MCQ): bq_build.py যে ক্রমে লেখে সেটিই — নতুন বোর্ড শেষে
    for i, x in enumerate(items):
        x = dict(x); x['n'] = n0 + 1 + i
        if not x.get('ex'): x.pop('ex', None)
        cur.append(x)
print('syllabus hidden (ext):', hide_mcq(bank))
bn_arith(bank)

def hide_same(bank, keep=2, floor=40):
    """একই ধরনের প্রশ্ন কমানো: প্রতিটি অনুশীলনীতে (অনুশীলনী না থাকলে অধ্যায়ে) একই ছাঁচের প্রশ্ন সর্বোচ্চ `keep`টি দেখানো হয়।
    ছাঁচ = সংখ্যা ও একক-অক্ষরের চলক (x, y, a …) বাদ দিলে যে লেখা থাকে। আগের (কম নম্বরের, PDF-এর সাথে মেলানো) প্রশ্ন আগে রাখা হয়।
    কোনো অনুশীলনীতে প্রশ্ন `floor` এর নিচে নেমে গেলে keep বাড়িয়ে নেওয়া হয়। বাকিগুলো del=1 — মুছে ফেলা নয়, তাই পুরোনো খাতা/প্রিয় প্রশ্ন ঠিক থাকে।
    বহুপদী (mp) প্রশ্ন বাদ পড়ে না। mcq.json (PDF-এর উৎস) এ এটা প্রয়োগ হয় না, শুধু অ্যাপের mcq.js এ।"""
    import re, collections
    def tpl(t):
        t = re.sub(r'√?[0-9০-৯]+([.][0-9০-৯]+)?(/[0-9০-৯]+)?°?', '#', re.sub(r'\s+', ' ', t))
        return re.sub(r'(?<![A-Za-z])[A-Za-z](?![A-Za-z])', '@', t)
    gone = 0
    for c, chs in bank.items():
        for ch, qs in chs.items():
            units = collections.defaultdict(list)
            for q in sorted(qs, key=lambda x: x['n']):
                if not q.get('del'): units[q.get('ex')].append(q)
            for uq in units.values():
                uq = [q for q in uq if not q.get('bk')]   # বইয়ের প্রশ্ন গোনায় ধরলে floor বদলে আগের দেখানো প্রশ্ন লুকিয়ে যেত
                for k in range(keep, 50):
                    g = collections.Counter(); hide = []
                    for q in uq:
                        if q.get('mp') or q.get('b') or q.get('bk'): continue
                        key = tpl(q['q']); g[key] += 1
                        if g[key] > k: hide.append(q)
                    if len(uq) - len(hide) >= min(floor, len(uq)): break
                for q in hide: q['del'] = 1
                gone += len(hide)
    return gone
print('same-type hidden:', hide_same(bank, keep=3))   # একই ছাঁচ সর্বোচ্চ ৩টি (ব্যবহারকারীর নির্দেশ: ২-৩টি)
# বিস্তারিত ব্যাখ্যা (src/mcq/expl/<cid>_<ch>.json, gen_expl.py থেকে): n → ব্যাখ্যা; শুধু 'e' বদলায়, প্রশ্ন/অপশন/উত্তর/নম্বর নয়
for _f in sorted((root / 'src/mcq/expl').glob('*_*.json')):
    _c, _ch = _f.stem.rsplit('_', 1); _E = json.loads(_f.read_text(encoding='utf-8'))
    for _q in bank.get(_c, {}).get(_ch, []):
        if str(_q['n']) in _E: _q['e'] = _E[str(_q['n'])]
# রিভিশনে পাওয়া লেখার ভুল (ভগ্নাংশের ভগ্নাংশে বন্ধনী ছিল না): (শ্রেণি, অধ্যায়, n, পুরোনো, নতুন)
_FX = [('c10', 3, 469, '25/2/100', '(25/2)/100'), ('c10', 3, 469, '100/25/2', '100/(25/2)'), ('c10h', 5, 141, '3/4/3', '3/(4/3)'), ('c10h', 5, 871, '5/3/8/3', '(5/3)/(8/3)'), ('c10h', 5, 863, '5/2/3', '(5/2)/3'), ('c10h', 5, 492, '−11² −', '(−11)² −'), ('c10h', 7, 9, '5/4/5', '(5/4)/5'), ('c10h', 7, 11, '7/2/7', '(7/2)/7'), ('c10h', 7, 16, '9/4/9', '(9/4)/9'), ('c10h', 7, 30, '14/3/7', '(14/3)/7'), ('c10h', 7, 49, '7/28/3', '7/(28/3)'), ('c10h', 7, 52, '10/50/3', '10/(50/3)'), ('c10h', 7, 58, '1/5/2', '1/(5/2)'), ('c10h', 7, 72, '5/20/3', '5/(20/3)'), ('c10h', 7, 114, '26/3/13', '(26/3)/13'), ('c10h', 7, 117, '13/3/13', '(13/3)/13'), ('c10h', 7, 127, '40/3/20', '(40/3)/20'), ('c10h', 7, 140, '20/3/10', '(20/3)/10'), ('c10h', 7, 147, '4/16/3', '4/(16/3)'), ('c10h', 7, 182, '8/32/3', '8/(32/3)')]
for _c, _ch, _n, _o, _w in _FX:
    _q = next(x for x in bank[_c][str(_ch)] if x['n'] == _n); assert _q['e'].count(_o) == 1, (_c, _ch, _n); _q['e'] = _q['e'].replace(_o, _w)
import sys as _s; _s.path.insert(0, str(root / 'src')); import encjs
encjs.write(root / 'www/mcq.js', {'SOHOG_MCQ': bank}, 'সহগ গণিত একাডেমি — MCQ প্রশ্নব্যাংক (src/mcq/build_bank.py থেকে তৈরি)')
print({k: len(v) for k, v in bank['c10'].items()}); print('c10h', {k: len(v) for k, v in bank['c10h'].items()}); print('h11', {k: len(v) for k, v in bank['h11'].items()}); print('h12', {k: len(v) for k, v in bank['h12'].items()})

