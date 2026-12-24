# ৮ম বাংলা ১ম পত্র সৃজনশীল: src/sq/ban81cq/chN.txt → cq_c8b1_N.json (N ≤ 5 এ আগের e1–e6 প্রশ্নের পরে যোগ)
# রূপ: '@স|ম|ক' স্তর + উদ্দীপক; পরের ৪ লাইন 'প্রশ্ন || উত্তর' (উত্তরে // = নতুন অনুচ্ছেদ); {T} = পাঠের নাম
import json, os, sys, re
here = os.path.dirname(os.path.abspath(__file__)); LV = {'স': 'সহজ', 'ম': 'মধ্যম', 'ক': 'কঠিন'}
for a in sys.argv[1:]:
    L = [x.strip() for x in open(f'{here}/ban81cq/ch{a}.txt', encoding='utf-8') if x.strip()]
    T = L[0].lstrip('#').strip(); out = []; i = 1
    while i < len(L):
        m = re.match(r'@([সমক]) (.+)', L[i]); assert m, (a, L[i][:80])
        ps = [x.split(' || ') for x in L[i+1:i+5]]; assert len(ps) == 4 and all(len(p) == 2 for p in ps), (a, L[i][:80])
        f = lambda s: s.replace('{T}', f"'{T}'").strip()
        q = [f(p[0]) for p in ps]; an = [f(p[1]).replace(' // ', '\n') for p in ps]
        assert all(x[-1] in '?।' for x in q), (a, q)
        assert not any(re.match(r'[কখগঘ][ )]', x) for x in q), (a, 'বাড়তি ক/খ উপসর্গ', q)
        assert len(an[2]) > 250 and len(an[3]) > 330, (a, len(out) + 1, len(an[2]), len(an[3]))
        out.append({'lv': LV[m[1]], 'stem': f(m[2]).replace(' // ', '\n'), 'p': q, 'a': '\n'.join(f'{k}) {t}' for k, t in zip('কখগঘ', an))}); i += 5
    out.sort(key=lambda x: list(LV.values()).index(x['lv']))
    p = f'{here}/cq_c8b1_{a}.json'; old = [x for x in (json.load(open(p)) if os.path.exists(p) else []) if x['n'][0] == 'e']
    new = [{'n': f'k{k}', **x} for k, x in enumerate(out, 1)]; al = old + new
    assert len({x['stem'] for x in al}) == len(al) and len({x['p'][0] for x in al}) == len(al), (a, 'ডুপ্লিকেট', [x['p'][0] for x in al if sum(y['p'][0] == x['p'][0] for y in al) > 1])
    assert '{' not in json.dumps([list(x.values()) for x in al], ensure_ascii=False)
    json.dump(al, open(p, 'w'), ensure_ascii=False, indent=1); print(a, T, len(old), '+', len(new), 'গড় অক্ষর', sum(len(x['a']) for x in new)//len(new))
