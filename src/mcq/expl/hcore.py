"""সাধারণ হ্যান্ডলার: বিস্তৃতি, অভেদ, উৎপাদক, ভাগশেষ উপপাদ্য, সূত্র-ভিত্তিক মান।"""
import re
from xlib import *
x, y, a, b, c, k, p, q = sp.symbols('x y a b c k p q')
nz_ = lambda t: t.replace(' ', '').replace('−', '-')
BN = re.compile(r'[\u0980-\u09FF]')
def opts_expr(o):
    if any(BN.search(t) for t in o): return None
    try: return [S(t) for t in o]
    except Exception: return None
def gens_of(*es):
    fs = set()
    for e in es: fs |= sp.sympify(e).free_symbols
    return sorted(fs, key=str)

# ---------- বিস্তৃতির ধাপ ----------
def two_terms(base):
    t = list(sp.Add.make_args(base))
    if len(t) != 2: return None
    t.sort(key=lambda u: (-sp.Poly(u, *gens_of(base)).total_degree() if gens_of(base) else 0, ''.join(sorted(map(str, u.free_symbols))) or 'z', str(u)))
    u, v = t
    if u.could_extract_minus_sign() and not v.could_extract_minus_sign(): u, v = v, u
    return u, v
def pz(e, g=None): return P(e, g) if sp.sympify(e).free_symbols else N(e)
def br(e, g=None):
    s = pz(e, g); return s if re.fullmatch(r'[a-z]|[0-9]+', s) else f'({s})'
def expand_steps(L):
    g = gens_of(L); R = sp.expand(L)
    if isinstance(L, sp.Pow) and L.exp in (2, 3) and isinstance(L.base, sp.Add):
        tt = list(sp.Add.make_args(L.base))
        if len(tt) == 2:
            u, v = two_terms(L.base); neg = v.could_extract_minus_sign(); vv = -v if neg else v
            U, V = br(u, g), br(vv, g)
            if L.exp == 2:
                f = '(p − q)² = p² − 2pq + q²' if neg else '(p + q)² = p² + 2pq + q²'
                mid = f"{U}² {'−' if neg else '+'} 2·{U}·{V} + {V}²"
            else:
                f = '(p − q)³ = p³ − 3p²q + 3pq² − q³' if neg else '(p + q)³ = p³ + 3p²q + 3pq² + q³'
                s1 = '−' if neg else '+'
                mid = f"{U}³ {s1} 3·{U}²·{V} + 3·{U}·{V}² {s1} {V}³"
            return f"সূত্র: {f}\nএখানে p = {pz(u, g)}, q = {pz(vv, g)} বসিয়ে,\n{pz(L.base, g).join('()')}{'²' if L.exp == 2 else '³'} = {mid}\n= {P(R, g)}"
        if len(tt) == 3 and L.exp == 2:
            return f"সূত্র: (p + q + r)² = p² + q² + r² + 2pq + 2qr + 2rp\nবিস্তার করে পাই, ({pz(L.base, g)})² = {P(R, g)}"
    if isinstance(L, sp.Mul):
        fs = [f for f in L.args if isinstance(f, sp.Add)]
        if len(fs) == 2 and len(g) == 1 and all(sp.Poly(f, *g).degree() == 1 and sp.Poly(f, *g).LC() == 1 for f in fs):
            v = g[0]; m = fs[0] - v; n = fs[1] - v
            return f"সূত্র: (x + m)(x + n) = x² + (m + n)x + mn\nএখানে m = {N(m)}, n = {N(n)}; m + n = {N(m + n)}, mn = {N(m * n)}\n∴ ({pz(fs[0], g)})({pz(fs[1], g)}) = {P(R, g)}"
        if len(fs) == 2:
            A, B = fs
            parts = [P(sp.expand(t * B), g) for t in sp.Add.make_args(A)]
            return f"গুণ করে পাই,\n({pz(A, g)})({pz(B, g)}) = " + ' + '.join(f'({t})' for t in parts) + f"\n= {P(R, g)}"
    if isinstance(L, sp.Add):
        ls, parts = [], []
        for t in sp.Add.make_args(L):
            co, rest = t.as_coeff_Mul()
            if isinstance(rest, sp.Pow) and isinstance(rest.base, sp.Add):
                ex = P(sp.expand(rest), g)
                ls.append(f"({pz(rest.base, g)}){str(rest.exp).translate(SUP)} = {ex}")
                parts.append(('−' if co < 0 else '+', (N(abs(co)) if abs(co) != 1 else '') + f"({ex})"))
            else:
                parts.append(('−' if t.could_extract_minus_sign() else '+', pz(-t if t.could_extract_minus_sign() else t, g)))
        if ls:
            comb = ' '.join((sg if i or sg == '−' else '') + (' ' if i else '') + v for i, (sg, v) in enumerate(parts)).strip()
            return 'বিস্তার করি:\n' + '\n'.join(ls) + f"\nএখন বসিয়ে, {comb}\n= {P(R, g)}"
    return f"বিস্তার করে পাই = {P(R, g)}"

def h_expand(it):
    """'<রাশি> = কত?' যেখানে অপশনগুলো বীজগাণিতিক রাশি"""
    m = re.fullmatch(r'(.+?) = কত\?', it['q'])
    if not m or 'হলে' in it['q'] or 'সূত্রের' in it['q'] or BN.search(m.group(1)): return None
    try: L = S(m.group(1))
    except Exception: return None
    os_ = opts_expr(it['o'])
    if not os_ or not L.free_symbols: return None
    C = sp.expand(L)
    if not same(C, os_[it['a']]): raise AssertionError(('expand', it['n']))
    ans = os_[it['a']]
    if sp.expand(ans) != ans and sp.count_ops(ans) > sp.count_ops(L) + 2:
        ls = []
        for t in sp.Add.make_args(ans):
            co, rest = t.as_coeff_Mul()
            if isinstance(rest, sp.Pow) and isinstance(rest.base, sp.Add):
                ls.append(f"({pz(rest.base)}){str(rest.exp).translate(SUP)} = {P(sp.expand(rest))}")
        steps = "অপশনটি বিস্তার করে সরল করি:\n" + ('\n'.join(ls) + '\n' if ls else '') + f"∴ {it['o'][it['a']]} = {P(C)}" + ('' if nz_(P(C)) == nz_(m.group(1)) else f" = {m.group(1)}")
    elif sp.expand(ans) != ans and len(sp.Add.make_args(L)) <= 2 and not isinstance(L, (sp.Pow, sp.Mul)):
        steps = f"ডানের রাশিটি গুণ করলে বামের রাশি ফিরে আসে:\n{it['o'][it['a']]} = {P(sp.expand(ans))}\n∴ {m.group(1)} = {it['o'][it['a']]}"
    else:
        steps = expand_steps(L)
    wr = []
    for i, (t, e) in enumerate(zip(it['o'], os_)):
        if i == it['a']: continue
        E = sp.expand(e)
        if E != e and not e.is_Number and sp.srepr(E) != sp.srepr(e):
            d = termdiff(C, E)
            wr.append((t, f"এটি বিস্তার করলে হয় {P(E) if E.free_symbols else N(E)}, যা {P(C)} এর সমান নয়" + (f" ({d})" if d else '')))
        else:
            d = termdiff(C, E) if E.free_symbols else None
            wr.append((t, (f"ভুল বিস্তৃতি: {d}।" if d else f"সঠিক মান {P(C)}, এটি নয়।")))
    return steps, wr

def h_identity_k(it):
    """'A = B ± কত?' ধরনের অভেদ"""
    m = re.fullmatch(r'(.+?) = (.+কত.*)\?', it['q'])
    if not m or 'হলে' in it['q'] or 'যোগ করলে' in it['q'] or BN.search(m.group(1)) or BN.search(m.group(2).replace('কত', '')): return None
    K = sp.Symbol('K')
    try:
        L = S(m.group(1)); R = S(m.group(2).replace('কত', '(K)'))
    except Exception: return None
    os_ = opts_expr(it['o'])
    if not os_: return None
    sol = sp.solve(sp.expand(L - R), K)
    if len(sol) != 1 or not same(sol[0], os_[it['a']]): raise AssertionError(('idk', it['n']))
    R0 = R.subs(K, 0)
    steps = f"{m.group(2).replace('কত', '').rstrip(' −+')} এর বিস্তৃতি = {P(sp.expand(R0 - R.coeff(K) * 0)) if False else P(sp.expand(R.subs(K, 0)))}\nবামপক্ষ {m.group(1)} = {P(sp.expand(L))}\nদুটি মেলাতে হলে ফাঁকা স্থানে বসাতে হবে {it['o'][it['a']]}।"
    wr = []
    for i, (t, e) in enumerate(zip(it['o'], os_)):
        if i == it['a']: continue
        Rv = sp.expand(R.subs(K, e))
        wr.append((t, f"এটি বসালে ডানপক্ষ হয় {P(Rv)}, যা বামপক্ষ {P(sp.expand(L))} এর সমান নয়।"))
    return steps, wr

# ---------- উৎপাদক ----------
def factor_steps(E):
    g = gens_of(E); v = g[0] if len(g) == 1 else None
    F = sp.factor(E)
    if v is not None:
        pl = sp.Poly(E, v); d = pl.degree(); co = pl.all_coeffs()
        if d == 2:
            A, B, C = co
            if B == 0 and A > 0 and C < 0 and sp.sqrt(A).is_Integer and sp.sqrt(-C).is_Integer:
                ra, rc = sp.sqrt(A), sp.sqrt(-C)
                return f"a² − b² = (a + b)(a − b) সূত্র ব্যবহার করি:\n{P(E)} = ({P(ra * v)})² − {N(rc)}² = ({P(ra * v + rc)})({P(ra * v - rc)})"
            if C == 0:
                gcd = sp.gcd(A, B)
                return f"সাধারণ উৎপাদক {P(gcd * v)} বের করে নিই:\n{P(E)} = {P(gcd * v)}({P(sp.expand(E / (gcd * v)))})"
            disc = B * B - 4 * A * C
            if disc == 0 and sp.sqrt(A).is_Integer:
                ra = sp.sqrt(A); rc = sp.sqrt(C); s = 1 if B > 0 else -1
                return f"এটি পূর্ণবর্গ রাশি:\n{P(E)} = ({P(ra * v)})² {'+' if s > 0 else '−'} 2·{P(ra * v)}·{N(rc)} + {N(rc)}² = ({P(ra * v + s * rc)})²"
            ac = A * C
            for m_ in range(-abs(ac) - abs(B) - 1, abs(ac) + abs(B) + 2):
                n_ = B - m_
                if m_ * n_ == ac and m_ <= n_:
                    return (f"মধ্যপদ বিভক্তি: ac = {N(A)} × {N(C) if C >= 0 else '(' + N(C) + ')'} = {N(ac)}; এমন দুটি সংখ্যা নিই যাদের গুণফল {N(ac)} ও যোগফল {N(B)} — সংখ্যা দুটি {N(m_)} ও {N(n_)}।\n"
                            f"{P(E)} = {P(A * v**2)} {'+' if m_ >= 0 else '−'} {P(abs(m_) * v)} {'+' if n_ >= 0 else '−'} {P(abs(n_) * v)} {'+' if C >= 0 else '−'} {N(abs(C))}\n= {fmtF(F)}")
        if d == 3 and len([t for t in co if t != 0]) == 2 and co[1] == 0 and co[2] == 0:
            A, D = co[0], co[3]; ra = sp.root(A, 3); rd = sp.root(abs(D), 3)
            if ra.is_Integer and rd.is_Integer:
                U, V = P(ra * v), N(rd)
                U = U if len(U) == 1 else U
                if D > 0: return f"a³ + b³ = (a + b)(a² − ab + b²) সূত্রে,\n{P(E)} = {U if len(U) == 1 else '(' + U + ')'}³ + {V}³ = ({U} + {V})({P((ra*v)**2)} − {P(ra*rd*v)} + {N(rd**2)})"
                return f"a³ − b³ = (a − b)(a² + ab + b²) সূত্রে,\n{P(E)} = {U if len(U) == 1 else '(' + U + ')'}³ − {V}³ = ({U} − {V})({P((ra*v)**2)} + {P(ra*rd*v)} + {N(rd**2)})"
        if d >= 3:
            roots = [r for r in range(-12, 13) if r != 0 and pl.eval(r) == 0]
            if roots:
                r = roots[0]
                return (f"উৎপাদক উপপাদ্য প্রয়োগ করি: P(x) = {P(E)}\nP({N(r)}) = {N(pl.eval(r))} ⇒ (x {'−' if r > 0 else '+'} {abs(r)}) একটি উৎপাদক।\n"
                        f"ভাগ করে বা একইভাবে অন্য মূল খুঁজে পাই, {P(E)} = {fmtF(F)}")
        if d == 4 and co[1] == 0 and co[3] == 0:
            A, B, C = co[0], co[2], co[4]
            ra, rc = sp.sqrt(A), sp.sqrt(C)
            if ra.is_Integer and rc.is_Integer:
                mid = 2 * ra * rc - B
                if mid > 0 and sp.sqrt(mid).is_Integer:
                    sm = sp.sqrt(mid)
                    return (f"রাশিটিকে দুটি বর্গের অন্তর আকারে লিখি:\n{P(E)} = ({P(ra * v**2)} + {N(rc)})² − {P(mid * v**2)}\n= ({P(ra * v**2 + rc)})² − ({P(sm * v)})²\n= {fmtF(F)}")
                if B == 0 and C < 0:
                    pass
            if B == 0 and C < 0:
                rc = sp.sqrt(-C)
                if ra.is_Integer and rc.is_Integer:
                    return f"a² − b² সূত্র দুবার প্রয়োগ করি:\n{P(E)} = ({P(ra * v**2)})² − {N(rc)}² = ({P(ra * v**2 + rc)})({P(ra * v**2 - rc)})\n= {fmtF(F)}"
    if len(g) == 2:
        for v in g:
            A2 = sp.expand(E).coeff(v, 2); rest = sp.expand(E - A2 * v**2)
            if A2 != 0 and v not in rest.free_symbols and sp.sqrt(A2).is_Integer:
                fr_ = sp.factor(-rest)
                if isinstance(fr_, sp.Pow) and fr_.exp == 2:
                    U = P(sp.sqrt(A2) * v); W = P(fr_.base)
                    return (f"শেষ তিনটি পদ একত্র করে পূর্ণবর্গ বানাই:\n{P(E)} = {P(A2 * v**2)} − ({P(-rest)})\n= ({U})² − ({W})²\n"
                            f"= ({U} + {W})({U} − ({W}))\n= {fmtF(F)}").replace('(' + U + ')²', U + '²' if U == str(v) else '(' + U + ')²')
    return f"উৎপাদকে বিশ্লেষণ করে পাই, {P(E)} = {fmtF(F)}"
def fmtF(F):
    co, fs = F.as_coeff_mul()
    out = '' if co == 1 else ('−' if co == -1 else N(co))
    for f in fs:
        if isinstance(f, sp.Pow): out += f"({P(f.base)})" + str(f.exp).translate(SUP)
        elif f.free_symbols: out += f"({P(f)})" if len(sp.Add.make_args(f)) > 1 else P(f)
        else: out += N(f)
    return out
def h_factor(it):
    m = re.fullmatch(r'(.+?) এর উৎপাদক (কোনটি|নিচের কোনটি)\?', it['q']) or re.fullmatch(r'(.+?) এর উৎপাদকে বিশ্লেষণ নিচের কোনটি\?.*', it['q'])
    if not m: return None
    E = S(m.group(1)); os_ = opts_expr(it['o'])
    if not os_ or not same(sp.expand(os_[it['a']]), E): raise AssertionError(('factor', it['n']))
    steps = factor_steps(sp.expand(E)) + f"\nযাচাই: {it['o'][it['a']]} গুণ করলে {P(E)} পাওয়া যায়।"
    wr = []
    for i, (t, e) in enumerate(zip(it['o'], os_)):
        if i == it['a']: continue
        Ee = sp.expand(e); d = termdiff(sp.expand(E), Ee)
        wr.append((t, f"গুণ করলে হয় {P(Ee)}, যা প্রদত্ত রাশি নয়" + (f" ({d})।" if d else '।')))
    return steps, wr
def h_onefactor(it):
    """'… এর একটি উৎপাদক কোনটি?' — অপশনগুলো রৈখিক"""
    m = re.fullmatch(r'(?:নিচের কোনটি )?(.+?) এর (?:একটি উৎপাদক|উৎপাদক) (?:কোনটি|নিচের কোনটি)?\??', it['q']) or re.fullmatch(r'নিচের কোনটি (.+?) এর একটি উৎপাদক\?', it['q'])
    if not m: return None
    E = S(m.group(1)); os_ = opts_expr(it['o'])
    if not os_ or any(sp.Poly(e, x).degree() != 1 for e in os_ if e.free_symbols) : return None
    def root(e): return sp.solve(e, x)[0]
    r = root(os_[it['a']]); assert sp.simplify(E.subs(x, r)) == 0, ('onef', it['n'])
    Es = P(E)
    steps = (f"উৎপাদক উপপাদ্য: P(r) = 0 হলে (x − r) রাশিটি P(x) এর একটি উৎপাদক।\nP(x) = {Es} ধরি।\n"
             f"{it['o'][it['a']]} = 0 ⇒ x = {N(r)}\nP({N(r)}) = {sub_show(Es, 'x', r)} = {N(E.subs(x, r))}\n∴ {it['o'][it['a']]} একটি উৎপাদক।")
    wr = []
    for i, (t, e) in enumerate(zip(it['o'], os_)):
        if i == it['a']: continue
        rr = root(e); val = sp.simplify(E.subs(x, rr))
        wr.append((t, f"x = {N(rr)} বসালে P({N(rr)}) = {N(val)} ≠ 0, তাই এটি উৎপাদক নয়।"))
    return steps, wr

# ---------- ভাগশেষ ----------
def show_eval(Es, v, val):
    """P(v) এর হিসাব একাধিক ধাপে"""
    E = S(Es); terms = sp.Add.make_args(sp.expand(E))
    E2 = sp.Poly(E, x)
    vals = []
    for (mon,), co in E2.terms():
        vals.append(sp.Integer(co) * sp.nsimplify(v) ** mon if mon else sp.Integer(co))
    line2 = ' '.join(((('+ ' if i else '') + N(t)) if t >= 0 else (('− ' if i else '−') + N(-t))) for i, t in enumerate(vals))
    return f"{sub_show(Es, 'x', v)}\n= {line2}\n= {N(val)}"
def divisor_root(Ds):
    D = S(Ds); r = sp.solve(D, x)[0]; return D, r
def h_remainder(it):
    m = re.fullmatch(r'(.+?) কে (?:\((.+?)\)|(x)) দ্বারা ভাগ করলে ভাগশেষ কত\?', it['q'])
    if not m: return None
    Es = m.group(1); Ds = m.group(2) or m.group(3)
    E = S(Es); D, r = divisor_root(Ds); val = sp.nsimplify(E.subs(x, r))
    os_ = opts_expr(it['o']); assert same(os_[it['a']], val), ('rem', it['n'], val)
    steps = (f"ভাগশেষ উপপাদ্য: P(x) কে (x − r) দ্বারা ভাগ করলে ভাগশেষ P(r)।\n" + (f"ভাজক x, অর্থাৎ x − 0; তাই x = 0 বসাই\n" if Ds == 'x' else f"ভাজক {Ds} = 0 ⇒ x = {N(r)}\n") +
             f"∴ ভাগশেষ = P({N(r)}) = {show_eval(P(E), r, val)}")
    if D.free_symbols and sp.Poly(D, x).LC() != 1: steps = steps.replace('(x − r) দ্বারা', '(ax − b) দ্বারা').replace('ভাগশেষ P(r)।', 'ভাগশেষ P(b/a)।')
    cand = [(sp.nsimplify(E.subs(x, -r)), f"ভাজকের চিহ্ন উল্টো নিয়ে P({N(-r)}) হিসাব করলে এই মান আসে; কিন্তু {Ds} = 0 থেকে x = {N(r)}।"),
            (sp.nsimplify(E.subs(x, 0)), "এটি শুধু ধ্রুবক পদ, অর্থাৎ P(0); ভাজক x না হলে এটি ভাগশেষ নয়।"),
            (sp.nsimplify(E.subs(x, 1)), "এটি সহগগুলোর যোগফল, অর্থাৎ P(1); এখানে তা প্রযোজ্য নয়।"),
            (-val, "সঠিক মানের চিহ্ন উল্টো — হিসাবে চিহ্নের ভুল।")]
    return steps, wrong_num(it, os_, val, cand)
def h_peval(it):
    m = re.fullmatch(r'(?:P|f)\(x\) = (.+?)(?:,)? হলে,? (?:P|f)\((.+?)\) = কত\?.*', it['q'])
    if not m: return None
    E = S(m.group(1)); v = S(m.group(2)); val = sp.nsimplify(E.subs(x, v))
    os_ = opts_expr(it['o']); assert same(os_[it['a']], val), ('peval', it['n'])
    fn = 'f' if it['q'].startswith('f') else 'P'
    steps = f"{fn}(x) এ x এর জায়গায় {N(v)} বসাই:\n{fn}({N(v)}) = {show_eval(P(E), v, val)}"
    cand = [(sp.nsimplify(E.subs(x, -v)), f"x = {N(-v)} বসালে এই মান আসে (চিহ্নের ভুল)।"), (-val, "চিহ্নের ভুল — সঠিক মানের বিপরীত।")]
    return steps, wrong_num(it, os_, val, cand)
def wrong_num(it, os_, val, cand, correct_txt=None):
    wr = []
    for i, (t, e) in enumerate(zip(it['o'], os_)):
        if i == it['a']: continue
        why = next((w for cv, w in cand if cv is not None and same(cv, e) and not same(cv, val)), None)
        wr.append((t, why or f"সঠিক হিসাবে মান {correct_txt or N(val)} হয়; {t} কোনো সঠিক ধাপ থেকে আসে না (গণনার ভুল)।"))
    return wr
def h_kval(it):
    """k বা a এর মান: ভাগশেষ/উৎপাদক শর্ত থেকে"""
    m = (re.fullmatch(r'(.+?) কে \((.+?)\) দ্বারা ভাগ করলে ভাগশেষ (.+?) হলে ([a-z]) = কত\?', it['q'])
         or re.fullmatch(r'\((.+?)\) রাশিটি (.+?) এর উৎপাদক হলে ([a-z]) = কত\?', it['q']))
    if not m: return None
    if 'রাশিটি' in it['q']: Ds, Es, rv, kv = m.group(1), m.group(2), '0', m.group(3)
    else: Es, Ds, rv, kv = m.groups()
    K = sp.Symbol(kv); E = S(Es); D, r = divisor_root(Ds); R = S(rv)
    eq = sp.expand(E.subs(x, r)); sol = sp.solve(eq - R, K); assert len(sol) == 1
    os_ = opts_expr(it['o']); assert same(os_[it['a']], sol[0]), ('kval', it['n'])
    steps = (f"{'উৎপাদক' if rv == '0' else 'ভাগশেষ'} উপপাদ্য অনুযায়ী {Ds} = 0 ⇒ x = {N(r)} বসালে মান {N(R)} হবে।\n"
             f"P({N(r)}) = {sub_show(Es, 'x', r)} = {P(eq)}\nশর্ত: {P(eq)} = {N(R)} ⇒ {kv} = {N(sol[0])}")
    wr = []
    for i, (t, e) in enumerate(zip(it['o'], os_)):
        if i == it['a']: continue
        got = sp.nsimplify(eq.subs(K, e))
        wr.append((t, f"{kv} = {t} নিলে P({N(r)}) = {N(got)} হয়, যা {N(R)} নয়।"))
    return steps, wr
def h_pq(it):
    m = re.fullmatch(r'\((.+?)\) ও \((.+?)\) উভয়ই (.+?) এর উৎপাদক হলে p \+ q = কত\?', it['q'])
    if not m: return None
    E = S(m.group(3)); r1 = sp.solve(S(m.group(1)), x)[0]; r2 = sp.solve(S(m.group(2)), x)[0]
    e1, e2 = sp.expand(E.subs(x, r1)), sp.expand(E.subs(x, r2)); sol = sp.solve([e1, e2], [p, q])
    val = sol[p] + sol[q]; os_ = opts_expr(it['o']); assert same(os_[it['a']], val), ('pq', it['n'])
    steps = (f"উৎপাদক উপপাদ্য অনুযায়ী P({N(r1)}) = 0 এবং P({N(r2)}) = 0।\nP({N(r1)}) = {P(e1, [p, q])} = 0\nP({N(r2)}) = {P(e2, [p, q])} = 0\n"
             f"সমীকরণ দুটি সমাধান করে p = {N(sol[p])}, q = {N(sol[q])}\n∴ p + q = {N(val)}")
    cand = [(sol[p] - sol[q], 'এটি p − q এর মান, p + q নয়।'), (sol[q] - sol[p], 'এটি q − p এর মান।'), (sol[p], 'এটি শুধু p এর মান।'), (sol[q], 'এটি শুধু q এর মান।'), (-val, 'চিহ্নের ভুল।')]
    return steps, wrong_num(it, os_, val, cand)
