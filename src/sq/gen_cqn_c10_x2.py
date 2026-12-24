# এসএসসি সাধারণ গণিত: প্রতি অধ্যায়ে ৩টি নতুন সৃজনশীল (ব্যাচ x2) — c10x2/*.txt থেকে cqn_c10_<ch>.json-এর শেষে যোগ
# (gen_cqn_c10_x1.py আবার চালালে তার পরে এটিও চালাতে হবে)। ক (২), খ (৪), গ (৪)
import json, os, glob, collections
from math import *
from fractions import Fraction as F
here=os.path.dirname(os.path.abspath(__file__)); C=collections.defaultdict(list); near=lambda a,b,t=6e-3: abs(a-b)<t
# ---- উত্তরের স্বাধীন যাচাই ----
assert F(25,9)==2+F(7,9) and all((n*n+3*n+1)**2==n*(n+1)*(n+2)*(n+3)+1 and n*(n+1)*(n+2)*(n+3)%24==0 for n in range(1,99))
b=(sqrt(5)-1)/2; assert near(1/b-b,1) and near(b*b+1/b/b,3)
A={x for x in range(1,19) if 18%x==0}; B={x for x in range(1,25) if 24%x==0}; assert A=={1,2,3,6,9,18} and A&B=={1,2,3,6} and A^B=={4,8,9,12,18,24}
assert 40+89==129 and 8*5==40 and 64+25==89 and (1+4)*(1+10)==55
assert near(6000*(1+.04*3),6720) and near(6000*(1+.04*5),7200) and near(6000*1.04**2-6480,9.6)
f=lambda x:x**3-x*x-10*x-8; assert all(f(x)==(x+1)*(x-4)*(x+2) for x in range(-9,9)) and all(f(m)-f(n)==(m-n)*(m*m+m*n+n*n-m-n-10) for m in range(-5,5) for n in range(-5,5))
assert 9**6==27**4 and all(3**(n+3)-3*3**(n+1)==2*3**(n+2) for n in range(5)) and near(32**.4*8**(-2/3)/16**-.25,2)
assert 20*5==100 and 1.5e8/3e5==500 and 365*86400*300000==9460800000000 and len(str(2**50))==16
assert 5*17==85==4*20+5 and 5400/60-5400/75==18
X=2;Z=4; assert near(X*X+Z*Z-X*Z,12)
assert near(2*sqrt(11.5),6.78) and near(sqrt(98.4375),9.92) and 7.5*2.5*3.5*1.5==98.4375 and near(4/(sqrt(3)/2),4.62)
def quad(AB,BC,AD,AC,BD):   # AB-এর একই পাশে C, D: চতুর্ভুজ কি উত্তল ও কর্ণ ছেদী?
    cx=(AB**2+AC**2-BC**2)/2/AB; cy=sqrt(AC**2-cx**2); dx=(AB**2+AD**2-BD**2)/2/AB; dy=sqrt(AD**2-dx**2); return cx>dx and cy>0 and dy>0 and (cx*dy-cy*dx)>0 and ((dx-AB)*cy-(dy)*(cx-AB))<0
assert quad(5,4,3.5,6.5,5.5)
assert sqrt(169-144)==5 and sqrt(169-25)==12 and .5*13*12==78
t=atan(8/15); assert near(sin(t)*cos(t),120/289) and near((sin(t)+cos(t))/(1/cos(t)+1/sin(t)),120/289) and near((1+cos(t))/(1-cos(t)),16)
t=radians(60); m,n=tan(t)+sin(t),tan(t)-sin(t); assert near(m/n,3) and near(m*n,9/4) and near(m*m-n*n,4*sqrt(m*n)) and near(18*sqrt(3),31.18)
assert near(20*(sqrt(3)-1),14.64) and near(5+5*sqrt(2),12.07) and near(5*sqrt(3)-5*sqrt(2),1.59) and near((90-30*sqrt(3))/10,3.80)
assert [94000*x//47 for x in (20,15,12)]==[40000,30000,24000]
a,b,c,d=27,18,12,8; assert a*c==b*b and b*d==c*c and F(a**3+b**3+c**3,b**3+c**3+d**3)==F(a,d) and (a*a+b*b+c*c)*(b*b+c*c+d*d)==(a*b+b*c+c*d)**2
assert 3*2-3==3 and 2+6==8 and 120+80==200 and 6000+2400==8400 and 6000+136*30==8400*1.2 and 80+105+100+75==360 and .5*12.5*25==156.25
S=[x for x in range(100,201) if x%7==0]; assert (S[0],S[-1],len(S),sum(S),sum(range(100,201))-sum(S))==(105,196,14,2107,13043)
assert F(54)*F(2,3)**4==F(32,3) and 81+2*(54+36+24+16)==341 and sum(int('5'*k) for k in range(1,6))==61725 and F(5,9)*(F(10*(10**5-1),9)-5)==61725
assert 4*(73+52)==500 and 21*8*7*6==84**2 and near(22/7*.49*2,3.08) and near(4.4*2.7*250,2970) and near(3.08/(22/7*.0049),200)
def grp(L,f,h):
    n=sum(f); mids=[l+(h-(0 if L[1]-L[0]==h and excl else 1))/2 for l in L]; mean=sum(a*b for a,b in zip(mids,f))/n
    c=0
    for l,x in zip(L,f):
        if c+x>=n/2: med=l+(n/2-c)/x*h; break
        c+=x
    k=f.index(max(f)); return mean,med,L[k]+(f[k]-f[k-1])/(2*f[k]-f[k-1]-f[k+1])*h
excl=False; r=grp([51,61,71,81,91],[5,9,14,8,4],10); assert near(r[0],74.75) and near(r[1],75.29) and near(r[2],75.55)
D=[23,31,27,35,42,29,33,38,26,30,36,41,32,28,34,37,31,25,33,39,32,44,30,34,36]; q=[sum(l<=x<l+5 for x in D) for l in (23,28,33,38,43)]; assert len(D)==25 and q==[4,8,8,4,1],q
assert near(33+.5/8*5,33.31)
excl=True; r=grp([0,10,20,30,40,50],[8,14,25,18,9,6],10); assert near(r[0],28) and near(r[1],27.2) and near(r[2],26.11)
# ---- লেখা থেকে JSON ----
for p in sorted(glob.glob(os.path.join(here,'c10x2','*.txt'))):
    for blk in open(p,encoding='utf-8').read().split('\n@ ' if False else '@ ')[1:]:
        head,rest=blk.split('\n',1); ch,ex,lv=head.split(); q,ans=rest.strip().split('\n= ',1); stem,*P=q.split('\n? ')
        assert len(P)==3 and ans.startswith('ক) ') and '\nখ) ' in ans and '\nগ) ' in ans,(ch,head)
        C[int(ch)].append({"n":f"x2_{len(C[int(ch)])+1}","ex":None if ex=='-' else ex,"stem":stem,"p":P,"a":ans,"lv":lv})
assert sorted(C)==list(range(1,18)) and all([x['lv'] for x in L]==['সহজ','মধ্যম','কঠিন'] for L in C.values())
for ch,L in C.items():
    fn=os.path.join(here,f'cqn_c10_{ch}.json'); old=[x for x in json.load(open(fn)) if not x['n'].startswith('x2_')]
    json.dump(old+L,open(fn,'w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in sorted(C.items())})
