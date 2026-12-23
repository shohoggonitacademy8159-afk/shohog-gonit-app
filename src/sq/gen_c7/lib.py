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
