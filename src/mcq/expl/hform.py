"""শর্ত থেকে মান নির্ণয় (সূত্র-ভিত্তিক) + সংখ্যার বর্গ/ঘন + সহগ।"""
import re
from xlib import *
from hcore import wrong_num, opts_expr, x
nz = lambda s: s.replace(' ', '').replace('−', '-')
def mul(c, lab):
    if lab == '': return N(c)
    if c == 1: return lab
    if c == -1: return '−' + lab
    return f'{N(c)}{lab}'
def show_terms(terms, valmode=False):
    out = ''
    for i, (c, lab, v) in enumerate(terms):
        neg = c < 0; ac = abs(c)
        t = (N(v) if lab == '' else (f"{N(ac)} × {N(v)}" if ac != 1 else N(v))) if valmode else mul(ac, lab)
        if valmode and lab == '': t = N(ac * v)
        out += (('−' if neg else '') + t) if i == 0 else ((' − ' if neg else ' + ') + t)
    return out
def total(terms, div=1): return sp.nsimplify(sum(c * v for c, lab, v in terms) / div)
def variants(terms, div):
    """ভুল প্রয়োগের সম্ভাব্য রূপ"""
    out = []
    for i, (c, lab, v) in enumerate(terms):
        if i == 0: continue
        t2 = list(terms); t2[i] = (-c, lab, v); out.append((t2, div, f"{mul(abs(c), lab) or N(abs(c))} এর আগে চিহ্ন উল্টো ধরলে"))
        for c2 in (1, 2, 3, 4, 6):
            if c2 != abs(c):
                t2 = list(terms); t2[i] = (c2 if c > 0 else -c2, lab, v); out.append((t2, div, f"{mul(abs(c), lab) or N(abs(c))} এর বদলে {mul(c2, lab) or N(c2)} ধরলে"))
        t2 = [t for j, t in enumerate(terms) if j != i]; out.append((t2, div, f"{mul(abs(c), lab) or N(abs(c))} পদটি বাদ দিলে"))
    if div != 1: out.append((terms, 1, f"শেষে {N(div)} দিয়ে ভাগ করতে ভুলে গেলে"))
    return out
def formula_answer(it, os_, terms, div, ftext, lhs_txt, pre='', extra=()):
    val = total(terms, div)
    assert same(os_[it['a']], val), ('form', it['n'], val, it['o'][it['a']])
    body = show_terms(terms)
    if div != 1: body = f"{{{body}}}/{N(div)}"
    sub = show_terms(terms, True)
    if div != 1: sub = f"({sub})/{N(div)}"
    if len(terms) == 1 and div == 1 and pre:
        steps = pre + f"∴ {lhs_txt} = {N(val)}"
    else:
        steps = (pre + f"সূত্র: {lhs_txt} = {body}\nমান বসিয়ে, {lhs_txt} = {sub}\n= {N(val)}")
    cand = list(extra) + [(total(t, d), f"{why} {N(total(t, d))} আসে — এটি ভুল প্রয়োগ।") for t, d, why in variants(terms, div)]
    return steps, wrong_num(it, os_, val, cand)
def conds(t):
    m = re.fullmatch(r'(.+?) হলে,? (.+?) = কত\?', t) or re.fullmatch(r'(.+?) হলে,? (.+?) এর মান (?:কত|নিচের কোনটি)\?', t)
    if not m: return None
    cs = [c.strip() for c in re.split(r' এবং |, (?=[a-z]+ = )', m.group(1))]
    d = {}
    for c in cs:
        if '=' not in c: return None
        l, r = c.split('=', 1); d[nz(l)] = S(r)
    return d, m.group(2).strip()
def h_cond(it):
    cv = conds(it['q'].split('\n')[0] if '\n' not in it['q'] else it['q'])
    if not cv: return None
    d, T = cv; t = nz(T); os_ = opts_expr(it['o'])
    if not os_: return None
    K = set(d)
    g = lambda k: d[k]
    if K == {'a-b', 'ab'} and t == 'a²+b²': return formula_answer(it, os_, [(1, '(a − b)²', g('a-b')**2), (2, 'ab', g('ab'))], 1, '', 'a² + b²')
    if K == {'a+b', 'ab'} and t == 'a²+b²': return formula_answer(it, os_, [(1, '(a + b)²', g('a+b')**2), (-2, 'ab', g('ab'))], 1, '', 'a² + b²')
    if K == {'a+b+c', 'ab+bc+ca'} and t == 'a²+b²+c²': return formula_answer(it, os_, [(1, '(a + b + c)²', g('a+b+c')**2), (-2, '(ab + bc + ca)', g('ab+bc+ca'))], 1, '', 'a² + b² + c²')
    if K == {'a+b', 'a-b'} and t == 'a²+b²': return formula_answer(it, os_, [(1, '(a + b)²', g('a+b')**2), (1, '(a − b)²', g('a-b')**2)], 2, '', 'a² + b²')
    if K == {'a+b', 'a-b'} and t == 'ab': return formula_answer(it, os_, [(1, '(a + b)²', g('a+b')**2), (-1, '(a − b)²', g('a-b')**2)], 4, '', 'ab')
    if K == {'x-1/x'} and t == 'x²+1/x²': return formula_answer(it, os_, [(1, '(x − 1/x)²', g('x-1/x')**2), (2, '', 1)], 1, '', 'x² + 1/x²')
    if K == {'x+1/x'} and t == 'x²+1/x²': return formula_answer(it, os_, [(1, '(x + 1/x)²', g('x+1/x')**2), (-2, '', 1)], 1, '', 'x² + 1/x²')
    if K == {'a+b', 'ab'} and t == '(a-b)²': return formula_answer(it, os_, [(1, '(a + b)²', g('a+b')**2), (-4, 'ab', g('ab'))], 1, '', '(a − b)²')
    if K == {'a+b', 'a²+b²'} and t == 'ab': return formula_answer(it, os_, [(1, '(a + b)²', g('a+b')**2), (-1, '(a² + b²)', g('a²+b²'))], 2, '', 'ab', pre='(a + b)² = a² + b² + 2ab থেকে পাই,\n')
    if K == {'a+b+c', 'a²+b²+c²'} and t == 'ab+bc+ca': return formula_answer(it, os_, [(1, '(a + b + c)²', g('a+b+c')**2), (-1, '(a² + b² + c²)', g('a²+b²+c²'))], 2, '', 'ab + bc + ca', pre='(a + b + c)² = a² + b² + c² + 2(ab + bc + ca) থেকে পাই,\n')
    if K == {'a+b', 'ab'} and t == 'a³+b³': return formula_answer(it, os_, [(1, '(a + b)³', g('a+b')**3), (-3, 'ab(a + b)', g('ab') * g('a+b'))], 1, '', 'a³ + b³')
    if K == {'a+b', 'ab'} and t == 'a²-ab+b²': return formula_answer(it, os_, [(1, '(a + b)²', g('a+b')**2), (-3, 'ab', g('ab'))], 1, '', 'a² − ab + b²', pre='a² − ab + b² = (a² + 2ab + b²) − 3ab\n')
    if K == {'a-b', 'ab'} and t == 'a³-b³': return formula_answer(it, os_, [(1, '(a − b)³', g('a-b')**3), (3, 'ab(a − b)', g('ab') * g('a-b'))], 1, '', 'a³ − b³')
    if K == {'x+1/x'} and t == 'x³+1/x³': return formula_answer(it, os_, [(1, '(x + 1/x)³', g('x+1/x')**3), (-3, '(x + 1/x)', g('x+1/x'))], 1, '', 'x³ + 1/x³')
    if K == {'x-1/x'} and t == 'x³-1/x³': return formula_answer(it, os_, [(1, '(x − 1/x)³', g('x-1/x')**3), (3, '(x − 1/x)', g('x-1/x'))], 1, '', 'x³ − 1/x³')
    if K == {'a+b', 'a³+b³'} and t == 'ab':
        s, T3 = g('a+b'), g('a³+b³')
        return formula_answer(it, os_, [(1, '(a + b)³', s**3), (-1, '(a³ + b³)', T3)], 3 * s, '', 'ab', pre=f'a³ + b³ = (a + b)³ − 3ab(a + b) থেকে, 3ab(a + b) = (a + b)³ − (a³ + b³)\nএখানে 3(a + b) = {N(3*s)}\n')
    if K == {'a-b', 'a³-b³'} and t == 'ab':
        dd, T3 = g('a-b'), g('a³-b³')
        return formula_answer(it, os_, [(1, '(a³ − b³)', T3), (-1, '(a − b)³', dd**3)], 3 * dd, '', 'ab', pre=f'a³ − b³ = (a − b)³ + 3ab(a − b) থেকে, 3ab(a − b) = (a³ − b³) − (a − b)³\nএখানে 3(a − b) = {N(3*dd)}\n')
    if K == {'a+b+c', 'abc'} and t == 'a³+b³+c³' and g('a+b+c') == 0:
        r = g('abc'); return formula_answer(it, os_, [(3, 'abc', r)], 1, '', 'a³ + b³ + c³', pre='a + b + c = 0 হলে a³ + b³ + c³ = 3abc\n', extra=[(r, 'এটি শুধু abc এর মান; 3 দিয়ে গুণ করতে হবে।'), (r**3, 'abc এর ঘন নেওয়া ভুল।')])
    if K == {'a', 'b'} and t == 'a²+2ab+b²':
        A, B = g('a'), g('b')
        return formula_answer(it, os_, [(1, '(a + b)²', (A + B)**2)], 1, '', 'a² + 2ab + b²', pre=f'a² + 2ab + b² = (a + b)²; এখানে a + b = {N(A)} + ({N(B)}) = {N(A + B)}\n(a + b)² = ({N(A + B)})² = {N((A + B)**2)}\n',
                              extra=[((A - B)**2, '(a − b)² নিলে এই মান আসে — সূত্রে (a + b)² হবে।'), (A**2 + B**2, '2ab পদটি বাদ দিলে এই মান আসে।'), ((abs(A) + abs(B))**2, 'ঋণাত্মক চিহ্ন উপেক্ষা করলে এই মান আসে।')])
    if K == {'a', 'b'} and t == 'a³+b³':
        A, B = g('a'), g('b')
        return formula_answer(it, os_, [(1, 'a³', A**3), (1, 'b³', B**3)], 1, '', 'a³ + b³', extra=[((A + B)**3, '(a + b)³ নিলে এই মান আসে; a³ + b³ = (a + b)³ − 3ab(a + b)।')])
    if K == {'a', 'b', 'c'} and t == 'a³+b³+c³':
        A, B, C = g('a'), g('b'), g('c'); assert A + B + C == 0
        return formula_answer(it, os_, [(3, 'abc', A * B * C)], 1, '', 'a³ + b³ + c³', pre=f'এখানে a + b + c = {N(A)} + {N(B)} + ({N(C)}) = 0\na + b + c = 0 হলে a³ + b³ + c³ = 3abc\n', extra=[(A * B * C, 'এটি শুধু abc; 3 দিয়ে গুণ করতে হবে।'), (-3 * A * B * C, 'চিহ্নের ভুল।')])
    if K == {'x+1/x'} and t == 'x⁴+1/x⁴':
        k = g('x+1/x'); m = k**2 - 2; val = m**2 - 2; assert same(os_[it['a']], val)
        steps = f"ধাপ ১: x² + 1/x² = (x + 1/x)² − 2 = {N(k)}² − 2 = {N(m)}\nধাপ ২: x⁴ + 1/x⁴ = (x² + 1/x²)² − 2 = {N(m)}² − 2 = {N(val)}"
        return steps, wrong_num(it, os_, val, [(m**2 + 2, 'শেষ ধাপে −2 এর বদলে +2 নিলে এই মান আসে।'), (m**2, 'শেষ ধাপে 2 বিয়োগ করতে ভুলে গেলে এই মান আসে।'), (k**4 - 2, 'সরাসরি (x + 1/x)⁴ − 2 নেওয়া ভুল।'), ((k**2 + 2)**2 - 2, 'প্রথম ধাপে +2 নেওয়া ভুল।')])
    if K == {'x+1/x'} and t == 'x⁶+1/x⁶':
        k = g('x+1/x'); m = k**3 - 3 * k; val = m**2 - 2; assert same(os_[it['a']], val)
        steps = f"ধাপ ১: x³ + 1/x³ = (x + 1/x)³ − 3(x + 1/x) = {N(k)}³ − 3×{N(k)} = {N(m)}\nধাপ ২: x⁶ + 1/x⁶ = (x³ + 1/x³)² − 2 = {N(m)}² − 2 = {N(val)}"
        return steps, wrong_num(it, os_, val, [(m**2, '2 বিয়োগ করতে ভুলে গেলে এই মান আসে।'), (m**2 + 2, '−2 এর বদলে +2 নিলে এই মান আসে।'), (k**6 - 2, 'সরাসরি (x + 1/x)⁶ − 2 নেওয়া ভুল।')])
    if K == {'a+b', 'ab'} and t == 'a⁴+b⁴':
        s_, q_ = g('a+b'), g('ab'); m = s_**2 - 2 * q_; val = m**2 - 2 * q_**2; assert same(os_[it['a']], val)
        steps = f"ধাপ ১: a² + b² = (a + b)² − 2ab = {N(s_)}² − 2×{N(q_)} = {N(m)}\nধাপ ২: a⁴ + b⁴ = (a² + b²)² − 2a²b² = {N(m)}² − 2×{N(q_)}² = {N(m**2)} − {N(2*q_**2)} = {N(val)}"
        return steps, wrong_num(it, os_, val, [(m**2, '2a²b² বিয়োগ না করলে এই মান আসে।'), (m**2 - 2 * q_, '2a²b² এর বদলে 2ab বিয়োগ করলে এই মান আসে।'), (m**2 + 2 * q_**2, '2a²b² যোগ করলে (বিয়োগের বদলে) এই মান আসে।')])
    if len(K) == 1 and list(K)[0] == 'x' and t in ('x²+1/x²', 'x+1/x', 'x³+1/x³'):
        X = g('x'); c0, rest = X.as_coeff_add(); inv = sp.nsimplify(2 * c0 - X)
        assert sp.simplify(X * inv - 1) == 0
        k = 2 * c0
        pre = f"x = {N(X)} হলে 1/x = 1/({N(X)}) = {N(inv)} (কারণ ({N(X)})({N(inv)}) = {N(c0)}² − ({N(rest[0])})² = 1)\n∴ x + 1/x = {N(X)} + {N(inv)} = {N(k)}\n"
        if t == 'x+1/x':
            val = k; assert same(os_[it['a']], val)
            return pre.rstrip('\n'), wrong_num(it, os_, val, [(c0, 'এটি শুধু মূলদ অংশ; দুইবার যোগ হয়।'), (2 * rest[0], 'অমূলদ অংশ যোগ করলে কেটে যায়, তাই এটি হয় না।')])
        if t == 'x²+1/x²':
            val = k**2 - 2; assert same(os_[it['a']], val)
            return pre + f"x² + 1/x² = (x + 1/x)² − 2 = {N(k)}² − 2 = {N(val)}", wrong_num(it, os_, val, [(k**2 + 2, '−2 এর বদলে +2 নিলে এই মান আসে।'), (k**2, '2 বিয়োগ করতে ভুলে গেলে এই মান আসে।')])
        val = k**3 - 3 * k; assert same(os_[it['a']], val)
        return pre + f"x³ + 1/x³ = (x + 1/x)³ − 3(x + 1/x) = {N(k)}³ − 3×{N(k)} = {N(k**3)} − {N(3*k)} = {N(val)}", wrong_num(it, os_, val, [(k**3, '3(x + 1/x) বিয়োগ না করলে এই মান আসে।'), (k**3 + 3 * k, 'বিয়োগের বদলে যোগ করলে এই মান আসে।')])
    return None
def h_numsq(it):
    m = re.fullmatch(r'সূত্রের সাহায্যে (\d+)([²³]) = কত\?', it['q'])
    if not m: return None
    n_, e = int(m.group(1)), m.group(2); os_ = opts_expr(it['o'])
    B = 10 ** len(str(n_)) if n_ > 10 ** (len(str(n_)) - 1) * 9 else 10 ** (len(str(n_)) - 1); d = n_ - B
    if abs(d) > B // 2: B = round(n_, -1) or 10; d = n_ - B
    sg = '+' if d > 0 else '−'; ad = abs(d)
    if e == '²':
        val = n_**2; assert same(os_[it['a']], val)
        steps = f"{n_}² = ({B} {sg} {ad})²\n= {B}² {sg} 2×{B}×{ad} + {ad}²\n= {B**2} {sg} {2*B*ad} + {ad**2}\n= {val}"
        cand = [(B**2 + ad**2, f'মধ্যপদ 2×{B}×{ad} বাদ পড়লে এই মান আসে।'), (B**2 - (2*B*ad if d > 0 else -2*B*ad) + ad**2, 'মধ্যপদের চিহ্ন উল্টো নিলে এই মান আসে।'), (B**2 + (B*ad if d > 0 else -B*ad) + ad**2, 'মধ্যপদে 2 দিয়ে গুণ না করলে এই মান আসে।')]
    else:
        val = n_**3; assert same(os_[it['a']], val)
        s3 = 1 if d > 0 else -1
        steps = f"{n_}³ = ({B} {sg} {ad})³\n= {B}³ {sg} 3×{B}²×{ad} + 3×{B}×{ad}² {sg} {ad}³\n= {B**3} {sg} {3*B*B*ad} + {3*B*ad*ad} {sg} {ad**3}\n= {val}"
        cand = [(B**3 + s3 * ad**3, 'মাঝের দুটি পদ বাদ দিলে এই মান আসে।')]
    return steps, wrong_num(it, os_, val, cand)
def h_sqdiff(it):
    m = re.fullmatch(r'(\d+)² − (\d+)² = কত\?', it['q'])
    if not m: return None
    A, B = int(m.group(1)), int(m.group(2)); val = A*A - B*B; os_ = opts_expr(it['o']); assert same(os_[it['a']], val)
    steps = f"a² − b² = (a + b)(a − b) সূত্রে,\n{A}² − {B}² = ({A} + {B})({A} − {B}) = {A+B} × {A-B} = {val}"
    return steps, wrong_num(it, os_, val, [((A - B)**2, f'({A} − {B})² নিলে এই মান আসে; এটি a² − b² নয়।'), (A + B, f'শুধু ({A} + {B}) নিলে এই মান আসে; (a − b) দিয়ে গুণ করতে হবে।'), ((A + B) * (A - B) // 2 if (A + B) * (A - B) % 2 == 0 else None, 'এটি সঠিক মানের অর্ধেক।'), (val + 2 if False else None, '')])
def h_cubediff(it):
    m = re.fullmatch(r'\((\d+) \+ (\d+)\)³ − \(\1 − \2\)³ = কত\?', it['q'])
    if not m: return None
    A, B = int(m.group(1)), int(m.group(2)); val = (A+B)**3 - (A-B)**3; os_ = opts_expr(it['o']); assert same(os_[it['a']], val)
    steps = f"সরাসরি: ({A} + {B})³ − ({A} − {B})³ = {A+B}³ − {A-B}³ = {(A+B)**3} − {(A-B)**3} = {val}\nসূত্রে: (a + b)³ − (a − b)³ = 6a²b + 2b³ = 6×{A}²×{B} + 2×{B}³ = {6*A*A*B} + {2*B**3} = {val}"
    return steps, wrong_num(it, os_, val, [((A+B)**3 + (A-B)**3, 'বিয়োগের বদলে যোগ করলে এই মান আসে।'), (6*A*A*B, '2b³ পদটি বাদ দিলে এই মান আসে।'), ((2*B)**3, '(2b)³ নেওয়া ভুল।')])
def h_perfsq(it):
    m = re.fullmatch(r'x² \+ (\d+)x \+ কত যোগ করলে পূর্ণবর্গ হবে\?', it['q'])
    if not m: return None
    B = int(m.group(1)); h = sp.Rational(B, 2); val = h**2; os_ = opts_expr(it['o']); assert same(os_[it['a']], val)
    steps = f"x² + 2·x·m + m² = (x + m)²\nএখানে 2m = {B} ⇒ m = {N(h)}\n∴ যোগ করতে হবে m² = {N(h)}² = {N(val)}, তখন x² + {B}x + {N(val)} = (x + {N(h)})²"
    return steps, wrong_num(it, os_, val, [(B, 'x এর সহগ নিজে যোগ করলে পূর্ণবর্গ হয় না।'), (h, 'সহগের অর্ধেক নিতে হবে, তারপর তার বর্গ।'), (2 * B, 'এতে পূর্ণবর্গ হয় না।')])
def h_cubeof(it):
    m = re.fullmatch(r'(.+?) কোন রাশির ঘন\?', it['q'])
    if not m: return None
    E = S(m.group(1)); os_ = opts_expr(it['o'])
    assert same(sp.expand(os_[it['a']]**3), E)
    u = os_[it['a']]
    steps = f"(p + q)³ = p³ + 3p²q + 3pq² + q³ এর সাথে মিলিয়ে দেখি:\n({P(u)})³ = {P(sp.expand(u**3))}\nযা প্রদত্ত রাশির সমান।"
    wr = [(t, f"এর ঘন {P(sp.expand(e**3))}, যা প্রদত্ত রাশি নয়।") for i, (t, e) in enumerate(zip(it['o'], os_)) if i != it['a']]
    return steps, wr
def h_coef(it):
    m = re.fullmatch(r'\((.+?)\)³ এর বিস্তৃতিতে x²y এর সহগ কত\?', it['q'])
    if not m: return None
    B = S(m.group(1)); u = B.coeff(sp.Symbol('x')); v = B.coeff(sp.Symbol('y'))
    val = 3 * u**2 * v; os_ = opts_expr(it['o']); assert same(os_[it['a']], val)
    steps = f"(p + q)³ = p³ + 3p²q + 3pq² + q³; এখানে p = {P(u*sp.Symbol('x'))}, q = {P(v*sp.Symbol('y'))}\nx²y যুক্ত পদ = 3p²q = 3 × ({P(u*sp.Symbol('x'))})² × ({P(v*sp.Symbol('y'))}) = {P(val*sp.Symbol('x')**2*sp.Symbol('y'))}\n∴ সহগ = {N(val)}"
    return steps, wrong_num(it, os_, val, [(3 * u * v**2, 'এটি xy² এর সহগ (3pq²)।'), (u**2 * v, '3 দিয়ে গুণ করতে ভুলে গেলে এই মান আসে।'), (-val, 'চিহ্নের ভুল।'), (u**3, 'এটি x³ এর সহগ।'), (3 * u * v, 'p এর বর্গ নিতে ভুলে গেলে এই মান আসে।')])
def h_valab(it):
    m = re.fullmatch(r'\(a \+ b\)\(a² − ab \+ b²\) এর মান কত, যখন a = (-?\d+), b = (-?\d+)\?', it['q'])
    if not m: return None
    A, B = int(m.group(1)), int(m.group(2)); val = A**3 + B**3; os_ = opts_expr(it['o']); assert same(os_[it['a']], val)
    steps = f"(a + b)(a² − ab + b²) = a³ + b³\n= {A}³ + {B}³ = {A**3} + {B**3} = {val}"
    return steps, wrong_num(it, os_, val, [(A**3 - B**3, 'এটি a³ − b³।'), ((A + B)**3, '(a + b)³ নেওয়া ভুল।')])
