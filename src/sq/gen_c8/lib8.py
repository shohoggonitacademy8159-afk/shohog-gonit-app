"""৮ম গণিত (c8): নতুন সংক্ষিপ্ত (sqb_c8_N.json) ও সৃজনশীল (cqn_c8_N.json) — n = 'x1_k', আগের প্রশ্নের পরে বসে।"""
import json, os, random, math
from fractions import Fraction as F
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SQ, CQ, SEEN = {}, {}, set()
def S(ch, lv, q, a, ex=None):
    if q in SEEN: return False
    SEEN.add(q); d = {"n": f"x1_{len(SQ.setdefault(ch, [])) + 1}", "q": q, "a": a, "lv": lv}
    if ex: d['ex'] = ex
    SQ[ch].append(d); return True
def Q(ch, lv, stem, p, a, ex=None):
    if stem in SEEN: return False
    assert len(p) == 3 and a.startswith('ক)') and '\nখ)' in a and '\nগ)' in a, stem[:50]
    SEEN.add(stem); d = {"n": f"x1_{len(CQ.setdefault(ch, [])) + 1}", "stem": stem, "p": p, "a": a, "lv": lv}
    if ex: d['ex'] = ex
    CQ[ch].append(d); return True
def write(ch, ns, nc):
    s, c = SQ[ch][:ns], CQ[ch][:nc]
    assert len(s) == ns and len(c) == nc, (ch, len(SQ[ch]), len(CQ[ch]))
    for nm, L in ((f'sqb_c8_{ch}.json', s), (f'cqn_c8_{ch}.json', c)):
        json.dump(L, open(D + nm, 'w'), ensure_ascii=False, indent=1)
    print(ch, 'SQ', ns, 'CQ', nc)
def nf(x):
    x = F(x)
    if x.denominator == 1: return ('−' if x < 0 else '') + f"{abs(x.numerator)}"
    return ('−' if x < 0 else '') + f"{abs(x.numerator)}/{x.denominator}"
def dec(x, k=2):
    x = float(x); s = f"{x:.{k}f}".rstrip('0').rstrip('.'); return s.replace('-', '−')
def tk(v): return dec(v) + ' টাকা'
def lv3(i): return ['সহজ', 'মধ্যম', 'মধ্যম', 'কঠিন'][i % 4]
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def sup(n): return str(n).translate(SUP)
