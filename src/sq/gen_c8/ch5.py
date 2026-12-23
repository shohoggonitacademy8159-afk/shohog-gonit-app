import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/../../mcq/expl')
from lib8 import *
from xlib import P, N, sp
from hcore import fmtF
R = random.Random(85); ch = 5
x, y, a, b = sp.symbols('x y a b')
import re
SUPS = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def fx(e):
    e = sp.factor(e)
    if not e.free_symbols: return N(e)
    co, fs = e.as_coeff_mul()
    mono, poly = '', ''
    for f in sorted(fs, key=lambda t: str(t)):
        base, ex = (f.base, f.exp) if isinstance(f, sp.Pow) else (f, 1)
        es = '' if ex == 1 else str(ex).translate(SUPS)
        if isinstance(base, sp.Symbol): mono += str(base) + es
        else: poly += f"({P(base)})" + es
    c = '' if co == 1 else ('−' if co == -1 else N(co))
    return c + mono + poly
def atomic(s): return '(' not in s or re.fullmatch(r'\([^()]*\)[²³⁴]?', s) is not None
def wF(e):
    s = fx(e); return s if atomic(s) else '{' + s + '}'
def F_(nu, de):
    nu, de = sp.factor(nu), sp.factor(de)
    if de == 1: return fx(nu)
    return f"{wF(nu)}/{wF(de)}"
def Ex(nu, de):
    w = lambda e: P(sp.expand(e)) if len(sp.Add.make_args(sp.expand(e))) == 1 else '(' + P(sp.expand(e)) + ')'
    return f"{w(nu)}/{w(de)}"
def fa(e): return fx(e)
def term(nu, m):
    nu, m = sp.factor(nu), sp.factor(m)
    if m == 1: return fx(nu) if len(sp.Add.make_args(sp.expand(nu))) == 1 else '(' + P(sp.expand(nu)) + ')'
    if nu == 1: return fx(m)
    ns = fx(nu); ms = fx(m)
    if len(sp.Add.make_args(sp.expand(nu))) > 1 and not ns.startswith('('): ns = '(' + P(sp.expand(nu)) + ')'
    if ms.startswith('(') or not ns[-1:].isdigit(): return ns + ms if not ms[0].isdigit() else ms + ns
    return ms + ns
def addsub(fs, signs):
    L = sp.factor(sp.lcm_list([sp.factor(d) for _, d in fs])); tot = 0; parts = []
    for (nu, de), sg in zip(fs, signs):
        m = sp.factor(sp.cancel(L / de)); tot += sg * sp.expand(nu * m); parts.append((sg, term(nu, m)))
    res = sp.factor(sp.cancel(tot / L)); rn, rd = sp.fraction(res)
    nl = ' '.join(((('+ ' if sg > 0 else '− ') if k else ('' if sg > 0 else '−')) + t) for k, (sg, t) in enumerate(parts))
    tt = sp.expand(tot); tts = P(tt) if tt.free_symbols else N(tt)
    out = f"হরগুলোর ল.সা.গু. = {fx(L)}\n= {{{nl}}}/{wF(L)}\n= {('(' + tts + ')') if len(sp.Add.make_args(tt)) > 1 else tts}/{wF(L)}"
    fin = F_(rn, rd)
    if fin.replace(' ', '') != out.split('\n')[-1][2:].replace(' ', ''): out += f"\n= {fin}"
    return out, res
def show(fs, signs):
    return ' '.join(((('+ ' if sg > 0 else '− ') if k else ('' if sg > 0 else '−')) + Ex(nu, de)) for k, ((nu, de), sg) in enumerate(zip(fs, signs)))
# 5.1 SQ: লঘিষ্ঠকরণ
RED = [(x**2 - 9, x**2 + 3*x), (a**2 - 5*a + 6, a**2 - 4), (x**3 - 8, x**2 - 4), (2*x**2 + x - 3, x**2 - 1), (a**2 * b - a * b**2, a**2 - b**2),
       (x**2 + 7*x + 10, x**2 + 4*x - 5), (12*x**2*y, 18*x*y**3), (x**4 - 1, x**3 + x), (9*a**2 - 4, 3*a**2 - 2*a), (x**2 - 6*x + 9, x**2 - 9)]
for k, (nu, de) in enumerate(RED):
    r = sp.factor(sp.cancel(nu / de)); n2, d2 = sp.fraction(r)
    S(ch, 'সহজ' if k < 3 else 'মধ্যম', f"লঘিষ্ঠ আকারে প্রকাশ করো: {Ex(nu, de)}",
      f"লব ও হরকে উৎপাদকে বিশ্লেষণ করি:\n= {F_(nu, de)}\nসাধারণ উৎপাদক বাদ দিয়ে = {F_(n2, d2)}", '5.1')
for fs in (((1, x - 2), (x, x + 3)), ((a, a**2 - 1), (1, a + 1)), ((2, x**2 - x), (3, x**2 - 1))):
    dens = [sp.factor(d) for _, d in fs]; L = sp.factor(sp.lcm_list([d for _, d in fs]))
    lines = []
    for nu, de in fs:
        m = sp.factor(sp.cancel(L / de)); lines.append(f"{Ex(nu, de)} = {wF(sp.expand(nu * m)) if False else term(nu, m)}/{wF(L)}")
    S(ch, 'মধ্যম', "সাধারণ হরবিশিষ্ট ভগ্নাংশে প্রকাশ করো: " + ', '.join(Ex(nu, de) for nu, de in fs), f"হরগুলোর ল.সা.গু. = {fa(L)}\n" + '\n'.join(lines), '5.1')
# 5.2 SQ
ADD = [(((1, x + 1), (1, x - 1)), (1, 1)), (((a, a - b), (b, a + b)), (1, -1)), (((1, x**2 - 5*x + 6), (1, x**2 - 4*x + 3)), (1, -1)),
       (((x, x - y), (y, y - x)), (1, 1)), (((2, x + 2), (3, x - 2), (12, x**2 - 4)), (1, 1, -1)), (((1, a - 1), (1, a + 1), (2*a, a**2 + 1)), (1, 1, 1))]
for k, (fs, sg) in enumerate(ADD):
    st, res = addsub(fs, sg); S(ch, 'মধ্যম' if k < 4 else 'কঠিন', f"সরল করো: {show(fs, sg)}", f"{show(fs, sg)}\n" + st, '5.2')
MUL = [((x**2 - 4, x + 3), (x**2 + 3*x, x - 2), '×'), ((a**2 - b**2, a * b), (a + b, a**2), '÷'), ((x**2 + 5*x + 6, x**2 - 9), (x + 2, x - 3), '÷'),
       ((x**3 - 1, x + 1), (x**2 - 1, x**2 + x + 1), '×'), ((4*a**2 - 1, a**2), (2*a + 1, a), '÷'), ((x**2 - x - 6, x**2 + x), (x**2 + 3*x + 2, x**2 - 9), '×')]
for (n1, d1), (n2, d2), op in MUL:
    if op == '×': r = sp.factor(sp.cancel(n1 * n2 / (d1 * d2))); mid = f"= {F_(n1, d1)} × {F_(n2, d2)}"
    else: r = sp.factor(sp.cancel(n1 * d2 / (d1 * n2))); mid = f"= {F_(n1, d1)} × {F_(d2, n2)} (ভাজককে উল্টে গুণ)"
    rn, rd = sp.fraction(r)
    S(ch, 'মধ্যম', f"সরল করো: {Ex(n1, d1)} {op} {Ex(n2, d2)}",
      f"{mid}\nসাধারণ উৎপাদক কেটে = {F_(rn, rd)}", '5.2')
# CQ
i = 0
CQS = [((x**2 - 9, x**2 - x - 6), (1, x + 3), (1, x - 3)), ((a**2 - 4, a**2 + a - 6), (a, a - 2), (2, a + 2)), ((x**2 - 1, x**2 + 2*x + 1), (1, x - 1), (2, x**2 - 1)),
       ((x**2 + 4*x + 4, x**2 - 4), (x, x + 2), (4, x**2 - 4)), ((a**3 - b**3, a**2 - b**2), (a, a - b), (b, a + b)), ((x**2 - 5*x + 6, x**2 - 4), (1, x - 2), (1, x - 3)),
       ((x**3 + 1, x**2 - 1), (1, x + 1), (x, x**2 - 1)), ((2*x**2 - 5*x + 2, 4*x**2 - 1), (1, 2*x - 1), (1, 2*x + 1)), ((a**2 - 3*a, a**2 - 9), (3, a + 3), (a, a - 3)),
       ((x**2 + 3*x + 2, x**2 + 5*x + 6), (1, x + 1), (1, x + 2)), ((x**4 - 16, x**2 + 4), (2, x - 2), (3, x + 2)), ((a**2 + a*b, a**2 - b**2), (1, a - b), (1, a + b))]
for (n0, d0), f1, f2 in CQS:
    i += 1; r = sp.factor(sp.cancel(n0 / d0)); rn, rd = sp.fraction(r)
    st1, res1 = addsub([f1, f2], [1, 1]); st2, res2 = addsub([f1, f2], [1, -1])
    prod = sp.factor(sp.cancel(res1 * res2)); pn, pd = sp.fraction(prod)
    Q(ch, lv3(i), f"{Ex(n0, d0)} একটি বীজগাণিতিক ভগ্নাংশ এবং A = {Ex(*f1)}, B = {Ex(*f2)}",
      ["প্রদত্ত ভগ্নাংশটিকে লঘিষ্ঠ আকারে প্রকাশ করো।", "A + B এবং A − B নির্ণয় করো।", "(A + B) × (A − B) নির্ণয় করো।"],
      f"ক) লব ও হরকে উৎপাদকে বিশ্লেষণ করে = {F_(n0, d0)}\n= {F_(rn, rd)}\nখ) A + B = {show([f1, f2], [1, 1])}\n{st1}\nA − B = {show([f1, f2], [1, -1])}\n{st2}\n"
      f"গ) (A + B)(A − B) = {F_(*sp.fraction(sp.factor(res1)))} × {F_(*sp.fraction(sp.factor(res2)))}\n= {F_(pn, pd)}", '5.2')
CQ2 = [((x, x**2 - 1), (x**2 + 2*x + 1, x**2 + x)), ((a + 2, a - 2), (a**2 - 4, a**2 + 4*a + 4)), ((x**2 - y**2, x * y), (x * y, x + y)), ((x + 3, x - 3), (x**2 - 9, x**2 + 6*x + 9)),
       ((1, a**2 - a), (a**2 - 1, a + 1)), ((x**2 - 4, x**2 + 2*x), (x, x - 2)), ((2*x - 1, x + 1), (x**2 - 1, 4*x**2 - 1)), ((a**2 - 9, a), (a, a + 3)),
       ((x**2 + x - 2, x**2 - 1), (x + 1, x + 2)), ((x**3 - 8, x**2 + 2*x + 4), (1, x - 2)), ((a, a + b), (a**2 - b**2, a**2)), ((x**2 - 5*x, x**2 - 25), (x + 5, x))]
for (n1, d1), (n2, d2) in CQ2:
    i += 1; P1 = sp.factor(sp.cancel(n1 / d1)); P2 = sp.factor(sp.cancel(n2 / d2))
    pr = sp.factor(sp.cancel(n1 * n2 / (d1 * d2))); qu = sp.factor(sp.cancel(n1 * d2 / (d1 * n2))); sm = sp.factor(sp.cancel(n1 / d1 + n2 / d2))
    a1, b1 = sp.fraction(pr); a2, b2 = sp.fraction(qu); a3, b3 = sp.fraction(sm)
    st, _ = addsub([(n1, d1), (n2, d2)], [1, 1])
    Q(ch, lv3(i), f"M = {Ex(n1, d1)} এবং N = {Ex(n2, d2)} দুটি বীজগাণিতিক ভগ্নাংশ।",
      ["M × N নির্ণয় করো।", "M ÷ N নির্ণয় করো।", "M + N নির্ণয় করো।"],
      f"ক) M × N = {F_(n1, d1)} × {F_(n2, d2)}\n= {F_(a1, b1)}\nখ) M ÷ N = {F_(n1, d1)} × {F_(d2, n2)}\n= {F_(a2, b2)}\nগ) M + N = {show([(n1, d1), (n2, d2)], [1, 1])}\n{st}", '5.2')
write(ch, 25, 24)
