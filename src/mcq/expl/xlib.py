"""MCQ ব্যাখ্যা তৈরির সাধারণ সরঞ্জাম (sympy দিয়ে যাচাই)।"""
import re, sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
TR = standard_transformations + (implicit_multiplication_application, convert_xor)
SUPD = {'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','ⁿ':'n'}
SYM = {c: sp.Symbol(c) for c in 'abcdefghijklmnopqrstuvwxyz'}
def S(t):
    t = str(t).strip().replace('−', '-').replace('–', '-').replace('×', '*').replace('÷', '/').replace('·', '*')
    t = re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ]+)', lambda m: '^(' + ''.join(SUPD[c] for c in m.group(1)) + ')', t)
    t = re.sub(r'√\(', 'sqrt(', t); t = re.sub(r'√(\d+)', r'sqrt(\1)', t); t = re.sub(r'√([a-z])', r'sqrt(\1)', t)
    return parse_expr(t, local_dict=dict(SYM, sqrt=sp.sqrt), transformations=TR)
SUP = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def N(v):
    """সংখ্যা সুন্দর করে"""
    v = sp.nsimplify(v) if not isinstance(v, (int,)) else sp.Integer(v)
    if v.is_Integer: return ('−' + str(-v)) if v < 0 else str(v)
    if v.is_Rational: return ('−' if v < 0 else '') + f'{abs(v.p)}/{v.q}'
    v = sp.nsimplify(v); c, r = v.as_coeff_add()
    if len(r) == 1 and c.is_Rational:
        k, sq = r[0].as_coeff_Mul()
        if isinstance(sq, sp.Pow) and sq.exp == sp.Rational(1, 2) and sq.base.is_Integer:
            ak = abs(k); body = (('' if ak.p == 1 else str(ak.p)) + f'√{sq.base}' + (f'/{ak.q}' if ak.q != 1 else ''))
            if c == 0: return ('−' if k < 0 else '') + body
            return f"{N(c)} {'−' if k < 0 else '+'} {body}"
    return sp.sstr(v).replace('sqrt', '√').replace('*', '').replace('-', '−')
def P(e, gens=None):
    """বহুপদী সুন্দর করে (ঘাতের অধঃক্রমে)"""
    e = sp.expand(e)
    if e == 0: return '0'
    fs = sorted(e.free_symbols, key=str)
    if not fs: return N(e)
    gens = gens or fs
    pl = sp.Poly(e, *gens); out = []
    den = __import__('functools').reduce(sp.ilcm, [sp.nsimplify(c).q for c in pl.coeffs()], 1) if all(sp.nsimplify(c).is_Rational for c in pl.coeffs()) else 1
    if den != 1 and len(pl.coeffs()) > 1: return f"({P(e * den, gens)})/{den}"
    for mon, co in pl.terms():
        t = ''.join(str(g) + (str(k).translate(SUP) if k > 1 else '') for g, k in zip(gens, mon) if k)
        co = sp.nsimplify(co); neg = co < 0; ac = abs(co)
        if t and ac == 1: cs = ''
        elif ac.is_Integer: cs = str(ac)
        elif ac.is_Rational: cs = f'({ac.p}/{ac.q})' if t else f'{ac.p}/{ac.q}'
        else: cs = N(ac)
        out.append((neg, cs + t))
    r = ''
    for i, (neg, v) in enumerate(out):
        r += ('−' if neg else '') + v if i == 0 else (' − ' if neg else ' + ') + v
    return r
def same(u, v):
    try: return sp.simplify(sp.expand(u - v)) == 0
    except Exception: return False
def termdiff(C, D):
    """C সঠিক, D ভুল বিস্তৃতি — কোথায় ভুল তার বর্ণনা"""
    C, D = sp.expand(C), sp.expand(D)
    fs = sorted((C.free_symbols | D.free_symbols), key=str)
    if not fs: return None
    pc = dict(sp.Poly(C, *fs).terms()); pd = dict(sp.Poly(D, *fs).terms())
    mono = lambda m: ''.join(str(g) + (str(k).translate(SUP) if k > 1 else '') for g, k in zip(fs, m) if k) or 'ধ্রুবক'
    trm = lambda m, c: P(c * sp.Mul(*[g ** k for g, k in zip(fs, m)]), fs)
    msgs = []
    for m in sorted(set(pc) | set(pd), reverse=True):
        c, d = pc.get(m, 0), pd.get(m, 0)
        if c == d: continue
        if d == 0: msgs.append(f'{trm(m, c)} পদটি বাদ পড়েছে')
        elif c == 0: msgs.append(f'{trm(m, d)} পদটি থাকার কথা নয়')
        elif c == -d: msgs.append(f'{trm(m, c)} পদের চিহ্ন ভুল')
        else: msgs.append(f'{mono(m)} এর সহগ {N(d)} লেখা হয়েছে, হওয়া উচিত {N(c)}')
    return '; '.join(msgs[:3])
def fmt(head, correct, steps, wrong):
    """head: সঠিক অপশনের লেখা; steps: বিস্তারিত; wrong: [(অপশন, কারণ)]"""
    s = f'✅ সঠিক উত্তর: {correct}\n{steps.strip()}'
    if wrong:
        s += '\n\n❌ অন্য অপশনগুলো কেন ভুল:\n' + '\n'.join(f'• {o} — {w}' for o, w in wrong)
    return s
def sub_show(expr_str, var, val):
    """'x³ − 2x² + 3' এ x এর জায়গায় (val) বসানো লেখা"""
    v = N(val); v = f'({v})'
    return expr_str.replace(var, v)
