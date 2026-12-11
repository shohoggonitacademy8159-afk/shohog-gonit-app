# উচ্চতর গণিত (একাদশ) অধ্যায় ১: ম্যাট্রিক্স ও নির্ণায়কের ধাপে ধাপে সমাধান-লেখা তৈরির সহায়ক (sympy দিয়ে হিসাব, অ্যাপের লেখার রূপে)
# ম্যাট্রিক্স: [(a, b), (c, d)]; নির্ণায়ক: |[(a, b), (c, d)]|; ঋণাত্মক চিহ্ন '−'
import sympy as sp
M = sp.Matrix
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
def s(v):
    """সংখ্যা/রাশি → লেখা"""
    v = sp.nsimplify(v) if isinstance(v, (int, float)) else sp.simplify(v)
    if v.is_Rational and not v.is_Integer:
        p, q = v.p, v.q
        return ('−' if p < 0 else '') + f'{abs(p)}/{q}'
    t = sp.sstr(v).replace('**', '^').replace('*', '')
    import re
    t = re.sub(r'\^(\d+)', lambda m: m.group(1).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')), t)
    t = t.replace('sqrt(', '√(').replace(' - ', ' − ').replace('-', '−')
    t = re.sub(r'√\((\d+)\)', r'√\1', t)
    return t
def ps(v):   # গুণফলে বন্ধনীসহ (ঋণাত্মক হলে)
    t = s(v); return f'({t})' if t.startswith('−') or ' ' in t else t
def fm(A): return '[' + ', '.join('(' + ', '.join(s(x) for x in A.row(i)) + ')' for i in range(A.rows)) + ']'
def fd(A): return '|' + fm(A) + '|'
def sc(k, A):   # (1/k)[(...)]
    return f'({s(k)})' + fm(A)
def det2_txt(A):
    a, b, c, d = A
    return f'{fd(A)} = {ps(a)}·{ps(d)} − {ps(b)}·{ps(c)} = {s(a*d)} − {ps(b*c)} = {s(A.det())}'
def det3_txt(A, nm=None):
    """১ম সারি বরাবর বিস্তার"""
    a = A; t = []
    m1 = f'{ps(a[1,1])}·{ps(a[2,2])} − {ps(a[1,2])}·{ps(a[2,1])}'
    m2 = f'{ps(a[1,0])}·{ps(a[2,2])} − {ps(a[1,2])}·{ps(a[2,0])}'
    m3 = f'{ps(a[1,0])}·{ps(a[2,1])} − {ps(a[1,1])}·{ps(a[2,0])}'
    v1, v2, v3 = a[1,1]*a[2,2]-a[1,2]*a[2,1], a[1,0]*a[2,2]-a[1,2]*a[2,0], a[1,0]*a[2,1]-a[1,1]*a[2,0]
    h = (nm + ' = ') if nm else ''
    return (f'{h}{fd(A)}\n= {ps(a[0,0])}({m1}) − {ps(a[0,1])}({m2}) + {ps(a[0,2])}({m3})\n'
            f'= {ps(a[0,0])}·{ps(v1)} − {ps(a[0,1])}·{ps(v2)} + {ps(a[0,2])}·{ps(v3)} = {s(A.det())}')
def det_txt(A, nm=None): return det3_txt(A, nm) if A.rows == 3 else ((nm + ' = ') if nm else '') + det2_txt(A)
def mul_txt(A, B, nm='', show=True):
    """গুণফল: প্রতিটি ভুক্তি সারি × কলাম"""
    C = A * B
    if not show: return (nm + ' = ' if nm else '') + fm(C)
    rows = []
    for i in range(A.rows):
        rows.append([' + '.join(f'{ps(A[i,k])}·{ps(B[k,j])}' for k in range(A.cols)).replace('+ −', '− ') for j in range(B.cols)])
    if B.cols >= 3: rows = [[x.replace(' + ', '+').replace(' − ', '−') for x in r] for r in rows]   # চওড়া হলে ফাঁক ছাড়া
    return (nm + ' = ' if nm else '') + '[' + ', '.join('(' + ', '.join(r) + ')' for r in rows) + ']\n= ' + fm(C)
def cof(A):
    n = A.rows; return M(n, n, lambda i, j: A.cofactor(i, j))
def inv_txt(A, nm='A', show_cof=True):
    d = A.det(); out = []
    out.append('ধাপ ১: ' + det_txt(A, f'|{nm}|') + (' ≠ 0, তাই ' + nm + '⁻¹ বিদ্যমান' if d != 0 else ''))
    C = cof(A); n = A.rows
    if n == 2:
        out.append(f'ধাপ ২: [(a, b), (c, d)] এর adj = [(d, −b), (−c, a)] ⇒ adj {nm} = {fm(C.T)}')
    else:
        lines = []
        for i in range(n):
            for j in range(n):
                mi = A.minor_submatrix(i, j); sg = '' if (i + j) % 2 == 0 else '−'
                a_, b_, c_, d_ = mi; ex = f'{ps(a_)}·{ps(d_)} − {ps(b_)}·{ps(c_)}'
                lines.append(nm + (str(i+1) + str(j+1)).translate(SUB) + (f' = {fd(mi)} = {ex} = {s(C[i,j])}' if sg == '' else f' = −{fd(mi)} = −({ex}) = {s(C[i,j])}'))
        out.append('ধাপ ২: সহগুণকগুলো নির্ণয় করি (সহগুণক = (−1)ⁱ⁺ʲ × অনুরাশি):\n' + '\n'.join(lines).replace('= (', '= ('))
        out.append(f'ধাপ ৩: সহগুণক ম্যাট্রিক্সের ট্রান্সপোজই adj {nm} ⇒ adj {nm} = {fm(C.T)}')
    inv = A.inv()
    out.append(f'ধাপ {"৩" if n == 2 else "৪"}: {nm}⁻¹ = (1/|{nm}|) × adj {nm} = {sc(1/d, C.T)}' + ('' if abs(d) == 1 else '') +
               (f' = {fm(inv)}' if all(x.is_Integer for x in inv) else ''))
    return '\n'.join(out)
def cramer_txt(A, b, vs=('x', 'y', 'z')):
    n = A.rows; D = A.det(); out = []
    out.append(det_txt(A, 'D') + (' ≠ 0, তাই একটি অনন্য সমাধান আছে' if D != 0 else ''))
    vals = []
    for k in range(n):
        Ak = A.copy(); Ak[:, k] = b
        out.append(det_txt(Ak, f'D{vs[k]}' if vs[k] not in 'xyz' else 'D' + {'x': 'ₓ', 'y': 'ᵧ', 'z': 'z'}[vs[k]]))
        vals.append(Ak.det() / D)
    sym = {'x': 'ₓ', 'y': 'ᵧ', 'z': 'z'}
    out.append('ক্রেমারের নিয়মে: ' + ', '.join(f'{v} = D{sym.get(v, v)}/D = {s(vals[i] * D)}/{s(D)} = {s(vals[i])}' for i, v in enumerate(vs[:n])))
    out.append('∴ নির্ণেয় সমাধান: (' + ', '.join(vs[:n]) + ') = (' + ', '.join(s(v) for v in vals) + ')')
    return '\n'.join(out), vals
def vand_txt(u, v, w, pre='= '):
    """|[(1, 1, 1), (u, v, w), (u², v², w²)]| এর মান, প্রতিটি ধাপে পুরো নির্ণায়কসহ"""
    return (f"C₂ → C₂ − C₁, C₃ → C₃ − C₁ করে পাই,\n"
            f"{pre}|[(1, 0, 0), ({u}, {v} − {u}, {w} − {u}), ({u}², {v}² − {u}², {w}² − {u}²)]|\n"
            f"২য় কলাম থেকে ({v} − {u}) ও ৩য় কলাম থেকে ({w} − {u}) সাধারণ নিই:\n"
            f"= ({v} − {u})({w} − {u})|[(1, 0, 0), ({u}, 1, 1), ({u}², {v} + {u}, {w} + {u})]|\n"
            f"১ম সারি বরাবর বিস্তার: = ({v} − {u})({w} − {u}){{({w} + {u}) − ({v} + {u})}} = ({v} − {u})({w} − {u})({w} − {v})\n"
            f"= ({u} − {v})({v} − {w})({w} − {u})")
