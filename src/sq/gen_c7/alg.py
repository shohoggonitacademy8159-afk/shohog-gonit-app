# বীজগণিত: লেখা রাশি ↔ পদ, গুণ/ভাগের ধাপ, sympy দিয়ে যাচাই
import re,sympy as sp
from fractions import Fraction as F
UP='⁰¹²³⁴⁵⁶⁷⁸⁹'; U2=dict(zip(UP,'0123456789')); sup=lambda n:''.join(UP[int(d)] for d in str(n))
def pt(t):
    t=t.replace(' ',''); s=-1 if t[0]=='−' else 1; t=t.lstrip('−+'); m=re.match(r'\d*',t).group(); v={}
    for a,e in re.findall(r'([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)',t[len(m):]): v[a]=v.get(a,0)+int(''.join(U2[c] for c in e) or 1)
    return (s*int(m or 1),v)
def P(p): return [pt(t) for t in re.findall(r'[−+]?\s*[^−+\s]+',p)]
def mono(c,v):
    a=abs(c); s=''.join(x+(sup(e) if e>1 else '') for x,e in sorted(v.items()) if e); return ('' if a==1 and s else str(a))+s
def T(t): return ('−' if t[0]<0 else '')+mono(*t)
def sh(L):
    o=''
    for c,v in L:
        if c==0: continue
        o+=(('−' if c<0 else '') if not o else (' − ' if c<0 else ' + '))+mono(c,v)
    return o or '0'
K=lambda v:tuple(sorted((a,e) for a,e in v.items() if e))
def mul(a,b): v=dict(a[1]); [v.__setitem__(x,v.get(x,0)+e) for x,e in b[1].items()]; return (a[0]*b[0],v)
def comb(L):
    o={}; 
    for c,v in L: k=K(v); o[k]=(o.get(k,(0,v))[0]+c,v)
    return [x for x in o.values() if x[0]]
def deg(L,x): return sorted(L,key=lambda t:-t[1].get(x,0))
SYM=sp.symbols
def sym(s):
    s=s.replace('−','-').replace('×','*').replace('÷','/').replace('·','*').replace('{','(').replace('}',')').replace('[','(').replace(']',')')
    s=re.sub('['+UP+']+',lambda m:'^'+''.join(U2[c] for c in m.group()),s)
    tk=re.findall(r'\d+\.\d+|\d+|[a-z]|[()+\-*/^]',s.replace(' ','')); assert ''.join(tk)==s.replace(' ',''),s
    p=[0]
    def pk(): return tk[p[0]] if p[0]<len(tk) else None
    def nx(): p[0]+=1; return tk[p[0]-1]
    def atom():
        t=nx()
        if t=='(': r=ex(); assert nx()==')'
        elif t=='-': return -fac()
        elif re.match(r'\d',t): r=sp.Rational(t)
        else: assert re.match('[a-z]',t),t; r=sp.Symbol(t)
        return r
    def fac():
        r=atom()
        if pk()=='^': nx(); e=atom(); r=r**e
        return r
    def imp():
        r=fac()
        while pk() and re.match(r'[\da-z(]',pk()): r=r*fac()
        return r
    def term():
        r=imp()
        while pk() in('*','/'):
            o=nx(); q=imp(); r=r*q if o=='*' else r/q
        return r
    def ex():
        r=-term() if pk()=='-' and not nx()=='' else term()
        while pk() in('+','-'):
            o=nx(); q=term(); r=r+q if o=='+' else r-q
        return r
    r=ex(); assert p[0]==len(tk),s; return r
def same(a,b): return sp.simplify(sym(a)-sym(b))==0
N=[0]
def chk(tag,a):   # "= …" শিকলের প্রতিটি ধাপ সমান কি না
    prev=None
    for ln in a.split('\n'):
        ln=re.sub(r'\s*\[[^\]]*[ঀ-৿][^\]]*\]\s*$','',ln)
        if re.match(r'বা, ',ln) or ' ) ' in ln or ln.startswith('−−'): prev=None; continue
        L=re.sub(r'^∴ ','',ln); cont=L.startswith('= ')
        if not cont: prev=None
        for seg in (L[2:] if cont else L).split(' = '):
            if re.search('[ঀ-৿,;:?…]',seg): v=None
            else:
                try: v=sym(seg)
                except (AssertionError,IndexError): v=None
            if v is not None and prev is not None:
                N[0]+=1
                if sp.simplify(v-prev)!=0: print('!!',tag,ln)
            if v is not None: prev=v
def ldiv(A,B,x):   # দীর্ঘ ভাগ → (ধাপ, ভাগফল)
    A=deg(P(A) if isinstance(A,str) else A,x); B=deg(P(B) if isinstance(B,str) else B,x); q=[]; r=A[:]; o=[]
    while r:
        a,b=r[0],B[0]; c=F(a[0],b[0]); assert c.denominator==1; v={k:a[1].get(k,0)-b[1].get(k,0) for k in set(a[1])|set(b[1])}; assert min(v.values())>=0,(sh(r),sh(B))
        t=(int(c),{k:e for k,e in v.items() if e}); q.append(t); s=[mul(t,z) for z in B]; ks={K(z[1]) for z in s}
        low=min(z[1].get(x,0) for z in s)
        shown=r   # পুরো অবশিষ্টাংশ দেখানো
        if len(q)>1: o.append(sh(shown))
        o.append(sh(s)); r=deg(comb(r+[(-z[0],z[1]) for z in s]),x); o.append('−'*max(6,min(14,len(sh(s))*3//4)))
    o.append('0'); return [f"{sh(B)} ) {sh(A)} ( {sh(q)}"]+o,q
