# ৭ম গণিত: বইয়ের অনুশীলনীর অংক (হুবহু, "(বোর্ড বই)") → সংক্ষিপ্ত প্রশ্নের শেষে বসে; আগের কোনো প্রশ্ন বদলায় না। আবার চালালে একই ফল।
import json,os,re
from fractions import Fraction as F
from math import gcd,lcm,isqrt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
BN=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
TR={1,2,3,11}   # বইয়ে এই অধ্যায়গুলোতে বাংলা অঙ্ক
BK0={1:4,2:3,3:4,4:4,5:4,6:3,7:4,8:3,9:3,10:3,11:3}   # আগে থেকে থাকা bk
def tr(ch,t): return t if ch not in TR else ''.join(p if p.startswith('[[') else p.translate(BN) for p in re.split(r'(\[\[.*?\]\])',t))
SQ=[]
def S(ch,lv,q,a,ex=None):
    a=a if isinstance(a,str) else '\n'.join(a)
    q=tr(ch,q); i=q.find('\n') if ' | ' in q else len(q); q=q[:i]+' (বোর্ড বই)'+q[i:]   # সারণি থাকলে প্রথম লাইনের পাশে
    d={"q":q,"a":tr(ch,a),"lv":lv}
    if ex: d['ex']=ex
    SQ.append(d)
def KEY(got,want): assert got==want,(got,want)
def fac(n):
    r=[];p=2
    while n>1:
        while n%p==0: r.append(p); n//=p
        p+=1
    return r
X=lambda L:' × '.join(map(str,L)) if L else '1'
def mx(f):
    f=F(f); n,d=f.numerator,f.denominator
    return str(n) if d==1 else (f"{n//d} {n%d}/{d}" if n>d else f"{n}/{d}")
imp=lambda f:f"{F(f).numerator}/{F(f).denominator}" if F(f).denominator>1 else str(F(f).numerator)
def IN(n):   # দেশীয় কমা
    s=str(n); h,t=s[:-3],s[-3:]; g=[]
    while h: g.insert(0,h[-2:]); h=h[:-2]
    return ','.join(g+[t]) if g else t
def write(ch):
    p=D+f'c7_{ch}.json'; L=[x for x in json.load(open(p)) if not (x['n'].startswith('bk') and int(x['n'][2:])>BK0[ch])]
    assert sum(x['n'].startswith('bk') for x in L)==BK0[ch]; qs={x['q'] for x in L}
    for i,x in enumerate(SQ): assert x['q'] not in qs,x['q']; qs.add(x['q']); L.append({'n':f'bk{BK0[ch]+1+i}',**x})
    json.dump(L,open(p,'w'),ensure_ascii=False,indent=1); print(ch,'নতুন',len(SQ),'মোট',len(L))
