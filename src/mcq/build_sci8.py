#!/usr/bin/env python3
"""বিজ্ঞান ও ইংরেজি (eng8/chN.txt → chyN.json, ৮ম শ্রেণি English grammar; প্রতি অধ্যায়ে সংখ্যা নির্দিষ্ট নয়): sci8/chN.txt → chsN.json (৮ম, প্রতি পাঠে 30); sci6/chN.txt → chtN.json (৬ষ্ঠ, প্রতি পাঠে 40)
ব্যবহার: python3 build_sci8.py [sci6]
ফরম্যাট: '## 1.1' দিয়ে পাঠ শুরু; প্রতিটি লাইন: স্তর|প্রশ্ন|সঠিক|ভুল১|ভুল২|ভুল৩  (স্তর: e/m/h)"""
import json, random, pathlib, re, collections, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'sci8'
PER, OUT = {'sci8': (30, 'chs'), 'sci6': (40, 'cht'), 'sci7': (40, 'chu'), 'sci5': (50, 'chx'), 'eng8': (None, 'chy'), 'ban9': (None, 'chz'), 'ban91': (None, 'chq'), 'ban8': (None, 'chg'), 'ban81': (None, 'chn'), 'ban7': (None, 'chb'), 'ban71': (None, 'cha'), 'ban6': (None, 'chp')}[SRC]
D = pathlib.Path(__file__).resolve().parent
LV = {'e': 'সহজ', 'm': 'মধ্যম', 'h': 'কঠিন'}
R = random.Random({'sci8': 8008, 'sci6': 6006, 'sci7': 7007, 'sci5': 5005, 'eng8': 8118, 'ban9': 9229, 'ban91': 9119, 'ban8': 8228, 'ban81': 8338, 'ban7': 7228, 'ban71': 7118, 'ban6': 6228}[SRC])
tot = 0
for f in sorted((D / SRC).glob('ch*.txt'), key=lambda p: int(p.stem[2:])):
    ch = int(f.stem[2:]); items = []; ex = None; cnt = collections.Counter(); grp = 0; R2 = random.Random(70000 + ch)
    for ln, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#!'): continue
        if line == '## +': grp += 1; continue   # পরে যোগ করা প্রশ্ন: আগের ক্রম/নম্বর অপরিবর্তিত থাকে, শেষে যুক্ত হয়
        if line.startswith('## '): ex = line[3:].strip(); continue
        p = [x.strip() for x in line.split('|')]
        if p[0].endswith('!'):   # বইয়ের ক্রম অপরিবর্তিত ('ক ও খ উভয়ই' ধরনের অপশন): স্তর!|প্রশ্ন|ক|খ|গ|ঘ|সঠিক-সূচক(0-3)
            assert len(p) == 7 and p[0][:-1] in LV and ex, (f.name, ln, line)
            o = p[2:6]; assert len(set(o)) == 4, (f.name, ln, line); c = o[int(p[6])]; p[0] = p[0][:-1]
        else:
            assert len(p) == 6 and p[0] in LV and ex, (f.name, ln, line)
            opts = p[2:]; assert len(set(opts)) == 4, (f.name, ln, line)
            c = opts[0]; o = opts[:]; (R2 if grp else R).shuffle(o)
        if SRC in ('ban91', 'ban8', 'ban9', 'ban81', 'ban7', 'ban71', 'ban6'): p[1] = p[1].replace(' // ', '\n')   # উদ্দীপকনির্ভর প্রশ্ন: উদ্দীপক // প্রশ্ন
        it = {'q': p[1], 'o': o, 'a': o.index(c), 'e': '', 'lv': LV[p[0]], 'ex': ex, '_g': grp}
        if ex == '-': it.pop('ex')   # অধ্যায়ভিত্তিক (পাঠ নেই)
        items.append(it); cnt[ex] += 1
    bad = {k: v for k, v in cnt.items() if PER and v != PER}
    assert not bad, (f.name, bad)
    qs = [x['q'] + '|' + x['o'][x['a']] for x in items]; dup = [q for q, n in collections.Counter(qs).items() if n > 1]
    assert not dup, (f.name, dup)
    order = {'সহজ': 0, 'মধ্যম': 1, 'কঠিন': 2}
    items.sort(key=lambda x: (x['_g'], [int(t) for t in x['ex'].split('.')] if x.get('ex') else [0], order[x['lv']]))
    for i, x in enumerate(items): x['n'] = i + 1; x.pop('_g')
    (D / f'{OUT}{ch}.json').write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding='utf-8')
    tot += len(items); print(f.name, len(items), dict(cnt))
print('total', tot)
