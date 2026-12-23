import json,os
D='/home/claude/sohog-ganit-app/src/sq/'
SQ={};CQ={}
def S(ch,lv,q,a,book=False,ex=None):
    L=SQ.setdefault(ch,[]); k='bk' if book else 'b'
    n=k+str(1+sum(1 for x in L if x['n'].startswith(k) and (book or not x['n'].startswith('bk'))))
    d={"n":n,"q":q+(' (বোর্ড বই)' if book else ''),"a":a,"lv":lv}
    if ex: d['ex']=ex
    L.append(d)
def Q(ch,lv,stem,p,a,book=False,ex=None):
    L=CQ.setdefault(ch,[]); k='bk' if book else 'b'
    n=k+str(1+sum(1 for x in L if x['n'].startswith(k) and (book or not x['n'].startswith('bk'))))
    assert len(p)==3 and a.startswith('ক)') and '\nখ)' in a and '\nগ)' in a, stem[:40]
    d={"n":n,"stem":stem+(' (বোর্ড বই)' if book else ''),"p":p,"a":a,"lv":lv}
    if ex: d['ex']=ex
    L.append(d)
def write(ch,want_s,want_c):
    s=SQ[ch]; c=CQ[ch]
    ns=sum(1 for x in s if x['n'].startswith('b') and not x['n'].startswith('bk')); nc=sum(1 for x in c if not x['n'].startswith('bk'))
    assert ns==want_s and nc==want_c,(ch,ns,nc)
    s.sort(key=lambda x: not x['n'].startswith('bk')); c.sort(key=lambda x: not x['n'].startswith('bk'))
    for nm,L in (('c7_%d.json'%ch,s),('cq_c7_%d.json'%ch,c)):
        p=D+nm; assert not os.path.exists(p),p
        json.dump(L,open(p,'w'),ensure_ascii=False,indent=1)
    print(ch,'SQ',len(s),'CQ',len(c))
from math import isqrt,gcd
from fractions import Fraction as F
def fac(n):
    r=[];p=2
    while p*p<=n:
        while n%p==0: r.append(p); n//=p
        p+=1
    if n>1: r.append(n)
    return r
def facs(n): return '×'.join(map(str,fac(n)))
def pairs(n):
    from collections import Counter
    c=Counter(fac(n)); m=1;d=1
    for p,e in c.items():
        if e%2: m*=p
    return m
def fr(x):
    x=F(x); return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
import sympy as sp
x,y,z,a,b,c,m,n,p,q=sp.symbols('x y z a b c m n p q')
SUP=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def P(e,order=None):
    """sympy poly -> pretty string, descending degree in first var"""
    e=sp.expand(e)
    if e==0: return '0'
    gens=order or sorted(e.free_symbols,key=lambda s:str(s))
    if not gens: return str(e)
    pl=sp.Poly(e,*gens)
    out=[]
    for mon,co in pl.terms():
        t=''.join(str(g)+(('%d'%k).translate(SUP) if k>1 else '') for g,k in zip(gens,mon) if k)
        co=sp.nsimplify(co)
        s='-' if co<0 else '+'; ac=abs(co)
        cs='' if (ac==1 and t) else (str(ac) if ac.q==1 else f'({ac})')
        out.append((s,cs+t))
    r=''.join((' − ' if s=='-' else ' + ')+v for s,v in out)
    r=r[3:] if r.startswith(' + ') else '−'+r[3:]
    return r
def ldiv(A,B,v):
    A=sp.Poly(sp.expand(A),v); B=sp.Poly(sp.expand(B),v)
    q,r=sp.div(A,B); assert r.is_zero, (A,B,r)
    L=[f"{P(B.as_expr(),[v])} ) {P(A.as_expr(),[v])} ( {P(q.as_expr(),[v])}"]
    cur=A
    for t in sp.Poly(q,v).terms():
        mon=sp.Integer(t[1])*v**t[0][0]
        sub=sp.Poly(mon*B.as_expr(),v)
        L.append(P(sub.as_expr(),[v])); L.append('−−−−−−−')
        cur=cur-sub
        L.append(P(cur.as_expr(),[v]) if not cur.is_zero else '0')
    return '\n'.join(L), q.as_expr()
def mulst(A,B,g):
    tA=list(sp.Poly(sp.expand(A),*g).terms())
    terms=[sp.Integer(co)*sp.Mul(*[s**k for s,k in zip(g,mo)]) for mo,co in tA]
    l1=' '.join(('+ ' if i and not str(P(t,g)).startswith('−') else ('' if not i else '')) + (P(t,g) if not P(t,g).startswith('−') or not i else '− '+P(t,g)[1:]) + f"({P(B,g)})" for i,t in enumerate(terms))
    l2=' '.join(((('+ ' if i else '')+P(sp.expand(t*B),g)) if not P(sp.expand(t*B),g).startswith('−') else (('− ' if i else '−')+P(sp.expand(t*B),g)[1:])) for i,t in enumerate(terms))
    l2=l2.replace('+ −','− ')
    return f"({P(A,g)})({P(B,g)})\n= {l1}\n= {l2}\n= {P(A*B,g)}"
