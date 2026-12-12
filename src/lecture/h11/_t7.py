"""অধ্যায় ৭ এর যাচাই সহায়ক।"""
import random, sympy as sp
A, B_, C_, T = sp.symbols('A B C theta')
def dg(v): return sp.pi * sp.nsimplify(v) / 180
def eq(lhs, rhs, n=6, syms=(A, B_, T)):
    """সংখ্যাগতভাবে অভেদ যাচাই"""
    random.seed(7)
    for _ in range(n):
        sub = {s: random.uniform(0.11, 1.3) for s in syms}
        l, r = complex(sp.N(lhs.subs(sub))), complex(sp.N(rhs.subs(sub)))
        assert abs(l - r) < 1e-9, (lhs, rhs, l, r)
def val(e, v): assert abs(complex(sp.N(e)) - complex(sp.N(v))) < 1e-10, (e, sp.N(e), v)
