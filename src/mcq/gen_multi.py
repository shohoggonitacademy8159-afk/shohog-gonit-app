#!/usr/bin/env python3
"""বহুপদী সমাপ্তিসূচক MCQ (i, ii, iii — "নিচের কোনটি সঠিক?") তৈরি — বোর্ড পরীক্ষার ধাঁচে।
উৎস: বর্তমান প্রশ্নব্যাংকের (www/mcq.js) যাচাই করা একক-উত্তর প্রশ্ন। "… = কত?", "… কোনটি?" ধরনের প্রশ্নকে বাক্যে রূপান্তর করা হয়:
সত্য বাক্যে সঠিক উত্তর, মিথ্যা বাক্যে ঐ প্রশ্নেরই একটি ভুল অপশন বসে — তাই প্রতিটি বাক্যের সত্য/মিথ্যা নিশ্চিত।
একই অনুশীলনীর তিনটি ভিন্ন ধাঁচের প্রশ্ন থেকে তিনটি বাক্য; সঠিক সমন্বয় (i ও ii / i ও iii / ii ও iii / i, ii ও iii) সমানভাবে ছড়ানো।
একটি বাক্য একবারই ব্যবহার হয়। লেখে: src/mcq/ext/L2_<cid>_<ch>.json (build_bank.py শেষে যোগ করে — আগের প্রশ্ন নম্বর অপরিবর্তিত)।
প্রশ্নে mp:1 চিহ্ন থাকে। চালাও: python3 src/mcq/gen_multi.py && python3 src/mcq/build_bank.py"""
import sys, re, json, random, pathlib, collections
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / 'src')); import encjs
OUTD = root / 'src/mcq/ext'
if list(OUTD.glob('L2_*.json')) and '--force' not in sys.argv:
    sys.exit('L2 ফাইল আগে থেকেই আছে — আবার তৈরি করলে প্রকাশিত প্রশ্নের নম্বর বদলে যাবে (পুরোনো খাতা ভুল দেখাবে)। নতুন প্রশ্ন লাগলে নতুন L3_* ফাইল বানাও।')
for f in OUTD.glob('L2_*.json'): f.unlink()
B = encjs.decode_file(root / 'www/mcq.js')['SOHOG_MCQ']
COURSES = ['c10', 'c10h', 'h11', 'h12', 'c8', 'c7', 'c6', 'p5']
OPS = ['i ও ii', 'i ও iii', 'ii ও iii', 'i, ii ও iii']
PAT = [(1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
tpl = lambda t: re.sub(r'√?[0-9০-৯]+([.][0-9০-৯]+)?(/[0-9০-৯]+)?°?', '#', re.sub(r'\s+', ' ', t))
BAD_Q = re.compile(r'নিচের|সঠিক|সত্য|ভুল|নয়|না\?|\n|চিত্র|\[\[|কোনগুলো|কয়টি|কতটি|কোন দুটি|উভয়|যথাক্রমে')
BAD_O = re.compile(r'সবগুলো|কোনোটিই|উভয়|নির্ণয় করা যায় না|অসংজ্ঞায়িত|\n')
def stmt(q, val):
    t = q['q'].strip()
    for a, b in ((r'=\s*কত\s*হবে\s*\?$', '= {v}'), (r'=\s*কত\s*\?$', '= {v}'), (r'=\s*\?$', '= {v}'), (r'\s*কত\s*হবে\s*\?$', ' {v} হবে'), (r'\s*কত\s*\?$', ' {v}'), (r'\s*কোনটি\s*\?$', ' {v}')):
        if re.search(a, t): return re.sub(a, b.format(v=val).replace('\\', r'\\'), t)
    return None
def cands(qs):
    out = []
    for q in qs:
        if q.get('del') or q.get('mp') or BAD_Q.search(q['q']) or len(q['q']) > 95: continue
        ans = q['o'][q['a']]
        if BAD_O.search(' '.join(q['o'])) or len(ans) > 28 or len(set(q['o'])) < 4: continue
        if stmt(q, ans) is None: continue
        wrong = [o for i, o in enumerate(q['o']) if i != q['a'] and len(o) <= 28]
        if not wrong: continue
        out.append(q)
    return out
LVR = {'সহজ': 0, 'মধ্যম': 1, 'কঠিন': 2}
total = collections.Counter()
for cid in COURSES:
    for ch, qs in B.get(cid, {}).items():
        live = [q for q in qs if not q.get('mp')]
        units = collections.defaultdict(list)
        for q in cands(live): units[q.get('ex') or ''].append(q)
        made = []
        for ex, cq in sorted(units.items()):
            rnd = random.Random(f'{cid}|{ch}|{ex}')
            by = collections.defaultdict(list)
            for q in cq: by[tpl(q['q'])].append(q)
            keys = list(by); rnd.shuffle(keys)
            if len(keys) < 3: continue
            k = min(15, len(keys) // 3)
            for j in range(k):
                trio = [rnd.choice(by[t]) for t in keys[3 * j:3 * j + 3]]
                pi = j % 4; pat = PAT[pi]
                rows, why = [], []
                for r, (q, ok) in enumerate(zip(trio, pat)):
                    ans = q['o'][q['a']]
                    val = ans if ok else rnd.choice([o for i, o in enumerate(q['o']) if i != q['a'] and len(o) <= 28])
                    rows.append(f"{['i', 'ii', 'iii'][r]}. {stmt(q, val)}")
                    why.append(f"{['i', 'ii', 'iii'][r]} {'সঠিক' if ok else 'ভুল (সঠিক: ' + ans + ')'}")
                lv = max((q.get('lv', 'মধ্যম') for q in trio), key=lambda x: LVR.get(x, 1))
                item = {'q': 'নিচের তথ্যগুলো লক্ষ কর:\n' + '\n'.join(rows) + '\nনিচের কোনটি সঠিক?', 'o': OPS[:], 'a': pi, 'e': '; '.join(why) + '।',
                        'lv': 'মধ্যম' if lv == 'সহজ' else lv, 'mp': 1}
                if ex: item['ex'] = ex
                made.append(item)
        if made:
            (OUTD / f'L2_{cid}_{ch}.json').write_text(json.dumps(made, ensure_ascii=False, indent=1), encoding='utf-8')
            total[cid] += len(made)
print(dict(total), sum(total.values()))
