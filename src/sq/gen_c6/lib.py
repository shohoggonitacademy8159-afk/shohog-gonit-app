# ৬ষ্ঠ শ্রেণি গণিত: বোর্ড বইয়ের প্রশ্ন (bk…) + নতুন সৃজনশীল; আগের প্রশ্নের পরে বসে (আগের নম্বর বদলায় না)। আবার চালালে একই ফল।
import json,os,re
from fractions import Fraction as F
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
BN=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'); NB=str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')
TR={1,2,8}   # বইয়ে এই অধ্যায়গুলোতে বাংলা অঙ্ক
def tr(ch,t): return t if ch not in TR else ''.join(p if p.startswith('[[') else p.translate(BN) for p in re.split(r'(\[\[.*?\]\])',t))
SQ={};CQ={}
def S(ch,lv,q,a,ex=None):
    d={"q":tr(ch,q)+' (বোর্ড বই)',"a":tr(ch,a),"lv":lv}
    if ex: d['ex']=ex
    SQ.setdefault(ch,[]).append(d)
# --- বইয়ের উত্তরমালার সাথে মেলানো: KEY(প্রাপ্ত, বইয়ের)
def KEY(got,want): assert got==want,(got,want)
from math import gcd,lcm
from functools import reduce
G_=lambda L:reduce(gcd,L); LC=lambda L:reduce(lcm,L)
def fac(n):
    r=[];p=2
    while n>1:
        while n%p==0: r.append(p); n//=p
        p+=1
    return r
X=lambda L:' × '.join(map(str,L)) if L else '1'
def mx(f,paren=False):
    f=F(f); n,d=f.numerator,f.denominator
    if d==1: return str(n)
    return f"{n//d} {n%d}/{d}" if n>d else f"{n}/{d}"
imp=lambda f:f"{F(f).numerator}/{F(f).denominator}" if F(f).denominator>1 else str(F(f).numerator)
def val(s):   # "2 3/5" → Fraction
    t=s.split(); return F(t[0])+F(t[1]) if len(t)==2 else F(t[0])
def Q(ch,lv,stem,p,a,book=False,ex=None):
    assert len(p)==3 and a.startswith('ক)') and '\nখ)' in a and '\nগ)' in a,stem[:40]
    d={"stem":tr(ch,stem)+(' (বোর্ড বই)' if book else ''),"p":[tr(ch,x) for x in p],"a":tr(ch,a),"lv":lv,"_b":book}
    if ex: d['ex']=ex
    CQ.setdefault(ch,[]).append(d)
def ev(s):
    s=s.translate(NB).strip().rstrip('।;, ')
    s=re.sub(r'^(∴|বা,?|⇒)\s*','',s)
    s=re.sub(r'\s*(টাকা|টি|জন|মিটার|সে\.মি\.|কি\.মি\.|কেজি|গ্রাম|লিটার|বছর|দিন|দিনে|ঘণ্টা|মিনিট|সেকেন্ড|°C?|বর্গমিটার|ঘরে|রান)$','',s).replace('°','')
    s=s.replace('×','*').replace('÷','/').replace('−','-').replace('{','(').replace('}',')').replace('[','(').replace(']',')')
    s=re.sub(r'(?<=\d),(?=\d\d)','',s)
    s=re.sub(r'(?<![\d.*/)])(\d+) (\d+/\d+)',r'(\1+\2)',s)
    if not re.fullmatch(r'[\d.+\-*/() ]+',s) or not re.search(r'\d',s): return None
    try: return eval(re.sub(r'\d+\.?\d*',lambda m:"F('%s')"%m.group(),s))
    except Exception: return None
def check(ch,tag,a):
    n=0
    for ln in a.split('\n'):
        for part in re.split(r'[;।]|, (?=[^\d০-৯])|(?<=[^\d০-৯]) এবং | ⇒ ',ln):
            v=[ev(x.split(':')[-1] if ':' in x and not re.search(r'\d ?: ?\d',x.translate(NB)) else x) for x in re.sub(r'^[কখগ]\) ','',part).split('=')]
            for x,y in zip(v,v[1:]):
                if x is not None and y is not None:
                    n+=1
                    if x!=y: print('!! হিসাব',ch,tag,part)
    return n
def write(ch,want=25):
    for nm,new,kind in ((f'c6_{ch}.json',SQ.get(ch,[]),'s'),(f'cq_c6_{ch}.json',CQ[ch],'c')):
        L=[x for x in json.load(open(D+nm)) if x['n'].startswith('b') and not x['n'].startswith('bk') and not x.get('z')]
        base=[x for x in L if x['n'] in BASE(ch,kind)]
        nb=len(base); k=0; out=base[:]; c=0
        for x in new:
            x=dict(x)
            if x.pop('_b',kind=='s'): k+=1; n=f'bk{k}'
            else: nb+=1; n=f'b{nb}'
            c+=check(ch,n,x['a']); out.append({'n':n,**x})
        json.dump(out,open(D+nm,'w'),ensure_ascii=False,indent=1)
        print(nm,len(out),'বই',k,'হিসাব যাচাই',c)
        if kind=='c': assert len(out)>=want,(ch,len(out))
N0={'s':{1:4,2:3,3:3,4:4,5:3,6:3,7:2,8:3},'c':{1:4,2:3,3:3,4:4,5:3,6:3,7:2,8:3}}
def BASE(ch,k): return {f'b{i}' for i in range(1,N0[k][ch]+1)}
