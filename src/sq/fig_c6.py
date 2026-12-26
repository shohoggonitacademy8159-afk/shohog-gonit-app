# ৬ষ্ঠ শ্রেণি গণিত (gen_c6): সংখ্যারেখা, কোণ, অঙ্কন, রেখাচিত্র → www/qimg/c6_*.png; বইয়ের চিত্র কাটা: python3 fig_c6.py <বইয়ের pdf>
import sys,math
from fig_c10_7c import plt,OUT,V,U,new,save,L,thin,dash,arc,mark,lab,dot,ang,right,right2,ticks,perp_bis,ix_circles
def nm(n,ch=7): return f'c6_{ch}_{n}'
def numline(name,lo,hi,jumps,step=1,w=6.4):
    f,ax=plt.subplots(figsize=(w,1.5),dpi=160); ax.axis('off')
    ax.annotate('',xy=(hi+.8,0),xytext=(lo-.8,0),arrowprops=dict(arrowstyle='<->',color='k',lw=1.4))
    for x in range(lo,hi+1):
        ax.plot([x,x],[-.13,.13],'k',lw=1.1)
        if (x-lo)%step==0 or x==0: ax.text(x,-.45,str(x).replace('-','−'),ha='center',va='center',fontsize=9)
    p=0
    for i,j in enumerate(jumps):
        h=.45+.42*i; ax.annotate('',xy=(p+j,h),xytext=(p,h),arrowprops=dict(arrowstyle='->',color='k',lw=1.3)); ax.plot([p,p],[h-.09,h+.09],'k',lw=1.1)
        ax.text(p+j/2,h+.2,('+' if j>0 else '−')+str(abs(j)),ha='center',fontsize=9); p+=j
    ax.plot(p,0,'ko',ms=6); ax.set_xlim(lo-1.2,hi+1.2); ax.set_ylim(-.7,1.35)
    f.savefig(OUT+name+'.png',bbox_inches='tight',pad_inches=.04,facecolor='white'); plt.close(f)
numline('c6_3_n1',0,25,[13,11]); numline('c6_3_n2',-10,2,[-9,6]); numline('c6_3_n3',-9,2,[-8,5]); numline('c6_3_n4',-1,8,[7,-3])
numline('c6_3_n6',-1,10,[9,-6]); numline('c6_3_n7',-7,6,[5,-11]); numline('c6_3_n8',-9,1,[-1,-7]); numline('c6_3_n9',-6,6,[-5,10])
def numpts(name,lo,hi,pts,big=None):
    f,ax=plt.subplots(figsize=(6.4,1.1),dpi=160); ax.axis('off'); ax.annotate('',xy=(hi+.8,0),xytext=(lo-.8,0),arrowprops=dict(arrowstyle='<->',color='k',lw=1.4))
    for x in range(lo,hi+1): ax.plot([x,x],[-.13,.13],'k',lw=1.1); ax.text(x,-.45,str(x).replace('-','−'),ha='center',va='center',fontsize=9 if hi-lo<16 else 7.2)
    for x in pts: ax.plot(x,0,'ko',ms=6.5)
    ax.set_xlim(lo-1.2,hi+1.2); ax.set_ylim(-.7,.5); f.savefig(OUT+name+'.png',bbox_inches='tight',pad_inches=.04,facecolor='white'); plt.close(f)
numpts('c6_3_n5',-11,9,[5,-10,8,-1,-6])
for a_,b_ in ((2,9),(-3,-8),(0,-1),(-11,10),(-6,6),(1,-10)): lo,hi=min(a_,b_,0)-1,max(a_,b_,0)+1; numpts(f'c6_3_d{abs(a_)}_{abs(b_)}',min(lo,hi-6),hi,[a_,b_])
def arrow(ax,a,b,both=True): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='<->' if both else '->',color='k',lw=1.5,shrinkA=0,shrinkB=0)); ax.plot([a[0],b[0]],[a[1],b[1]],alpha=0)
O=V(0,0)
def far(ax,v,t,r,s,d=.35): lab(ax,v+U(t)*(r+d),s)
# অধ্যায় ৬
f,ax=new(); arrow(ax,(-3,0),(3,0)); arrow(ax,U(120)*2.4,U(300)*2.4); far(ax,O,180,3,'A'); far(ax,O,0,3,'B'); far(ax,O,120,2.4,'C'); far(ax,O,300,2.4,'D'); lab(ax,O,'O',-.12,-.32); save(f,ax,'c6_6_x',.2)
f,ax=new(); M=V(.55,.9); N=V(-.55,-.9); arrow(ax,(-3,.9),(3,.9)); arrow(ax,(-3,-.9),(3,-.9)); d=(M-N)/math.hypot(*(M-N)); arrow(ax,N-d*1.3,M+d*1.3)
for p,s,dx,dy in (((-3,.9),'A',-.3,0),((3,.9),'B',.3,0),((-3,-.9),'C',-.3,0),((3,-.9),'D',.3,0),(M+d*1.3,'P',.25,.1),(N-d*1.3,'Q',-.25,-.1),(M,'M',.32,-.25),(N,'N',.35,-.27)): lab(ax,p,s,dx,dy)
save(f,ax,'c6_6_p',.2)
f,ax=new(); arrow(ax,(-3,0),(3,0)); arrow(ax,O,U(45)*2.6,False); far(ax,O,180,3,'A'); far(ax,O,0,3,'B'); far(ax,O,45,2.6,'C'); lab(ax,O,'O',0,-.32); save(f,ax,'c6_6_r',.2)
f,ax=new(); arrow(ax,(-3,0),(3,0)); arrow(ax,O,U(140)*2.5,False); arrow(ax,O,U(80)*2.5,False); far(ax,O,180,3,'A'); far(ax,O,0,3,'B'); far(ax,O,140,2.5,'C'); far(ax,O,80,2.5,'D'); lab(ax,O,'O',0,-.32); save(f,ax,'c6_6_t',.2)
f,ax=new(); arrow(ax,(-3,0),(3,0)); arrow(ax,O,(0,2.5),False); arrow(ax,O,U(55)*2.6,False); right(ax,O,90); ang(ax,O,55,90,.8,'35°',1.2); far(ax,O,180,3,'A'); far(ax,O,0,3,'B'); far(ax,O,90,2.5,'C'); far(ax,O,55,2.6,'D'); lab(ax,O,'O',0,-.32); save(f,ax,'c6_6_h',.2)
f,ax=new(); h=2; k=h/math.tan(math.radians(40)); A,B,C=V(0,h),V(-k,0),V(k,0); L(ax,A,B);L(ax,A,C);L(ax,B,C);L(ax,A,O); right(ax,O,0); lab(ax,A,'A',0,.28);lab(ax,B,'B',-.28,-.1);lab(ax,C,'C',.28,-.1);lab(ax,O,'D',0,-.3); save(f,ax,'c6_6_iso',.2)
f,ax=new(); h=2.4; B,C,A=V(0,0),V(h/math.tan(math.radians(55))+h/math.tan(math.radians(65)),0),V(h/math.tan(math.radians(55)),h); L(ax,A,B);L(ax,A,C);L(ax,B,C); arrow(ax,A-V(2.2,0),A+V(2.2,0)); lab(ax,A,'A',0,.28);lab(ax,B,'B',-.25,-.15);lab(ax,C,'C',.25,-.15);lab(ax,A,'D',-2.5,0);lab(ax,A,'E',2.5,0); ang(ax,B,0,55,.45,'55°',.8); ang(ax,C,115,180,.45,'65°',.8); save(f,ax,'c6_6_de',.2)
def tri(ax,b,c,a,lbl=True):
    B=V(0,0);C=V(a,0); t=a*math.sin(math.radians(c))/math.sin(math.radians(b+c)); A=U(b)*t; L(ax,A,B);L(ax,A,C);L(ax,B,C); lab(ax,A,'A',0,.28);lab(ax,B,'B',-.28,-.1);lab(ax,C,'C',*((.28,-.1) if lbl else (0,-.32))); return A,B,C
f,ax=new(); A,B,C=tri(ax,60,50,4); ang(ax,B,0,60,.5,'60°',.9); ang(ax,C,130,180,.5,'50°',.95); ang(ax,A,240,310,.45,'70°',.85); save(f,ax,'c6_6_tri',.2)
f,ax=new(); A,B,C=tri(ax,55,65,3.6,False); D=C+V(2,0); L(ax,C,D); lab(ax,D,'D',.28,-.1); ang(ax,C,0,115,.45,'115°',.85); ang(ax,A,235,295,.45,'60°',.82); save(f,ax,'c6_6_ext',.2)
f,ax=new(); B,C,A=V(0,0),V(3,0),V(0,3); D=(A+C)/2; L(ax,A,B);L(ax,B,C);L(ax,A,C);L(ax,B,D,1.4); right(ax,B,0); right2(ax,D,A,B,.24)
for p,q,dx,dy in ((A,'A',-.1,.28),(B,'B',-.25,-.2),(C,'C',.28,-.12),(D,'D',.25,.2)): lab(ax,p,q,dx,dy)
save(f,ax,'c6_6_iso90',.2)
f,ax=new(); h=1.8; N=V(0,0); M=U(60)*(h/math.sin(math.radians(60))); R=V(2*M[0],0); arrow(ax,(-2,0),(4,0)); arrow(ax,(-2,h),(4,h)); d=U(60); arrow(ax,N-d*1.2,M+d*1.1); L(ax,M,R,1.6); ang(ax,N,180,240,.42,'60°',.8)
for p,q,dx,dy in (((-2,h),'A',-.3,0),((4,h),'B',.3,0),((-2,0),'C',-.3,0),((4,0),'D',.3,0),(M+d*1.1,'P',.25,.1),(N-d*1.2,'Q',-.25,-.1),(M,'M',-.3,.25),(N,'N',.3,-.27),(R,'R',.05,-.3)): lab(ax,p,q,dx,dy)
save(f,ax,'c6_6_eq',.2)
f,ax=new(); arrow(ax,(-3.2,0),(3.2,0))
for x_,q in ((-2.1,'A'),(.7,'B'),(2.4,'C')): L(ax,V(x_,-.14),V(x_,.14),1.6); lab(ax,V(x_,0),q,0,-.4)
save(f,ax,'c6_6_abc',.2)
f,ax=new(); arrow(ax,(-3,0),(3,0)); arrow(ax,U(50)*2.6,U(230)*2.6); arrow(ax,U(25)*3,O,False) if False else None; L(ax,U(205)*2.9,U(25)*2.9,1.4)
for t_,r_,q in ((180,3,'A'),(0,3,'B'),(230,2.6,'C'),(50,2.6,'D'),(205,2.9,'E'),(25,2.9,'F')): far(ax,O,t_,r_,q,.3)
lab(ax,O,'O',-.2,.3); save(f,ax,'c6_6_vb',.2)
for d in (30,45,60,75,85,120,135,160):
    f,ax=new(); arrow(ax,O,(3,0),False); arrow(ax,O,U(d)*2.6,False); ang(ax,O,0,d,.55,f'{d}°',1.0 if d<150 else .95); far(ax,O,0,3,'A',.3); far(ax,O,d,2.6,'B',.3); lab(ax,O,'O',0,-.32); save(f,ax,f'c6_6_ang{d}',.2)
for d in (60,45,72,25,50):
    f,ax=new(); arrow(ax,O,(2.8,0),False); arrow(ax,O,U(d)*2.7,False); arrow(ax,O,(0,2.6),False); ang(ax,O,0,d,.7,f'{d}°',1.12); ang(ax,O,d,90,.95,f'{90-d}°',1.42); far(ax,O,0,2.8,'A',.3); far(ax,O,d,2.7,'B',.3); far(ax,O,90,2.6,'C',.3); lab(ax,O,'O',-.12,-.32); save(f,ax,f'c6_6_comp{d}',.2)
for d in (45,120,72,110,85):
    f,ax=new(); arrow(ax,(-2.8,0),(2.8,0)); arrow(ax,U(d)*2.2,U(d+180)*2.2); ang(ax,O,0,d,.5,f'{d}°',.95); ang(ax,O,d,180,.62,f'{180-d}°',1.08); ang(ax,O,180,180+d,.5,f'{d}°',.95); ang(ax,O,180+d,360,.62,f'{180-d}°',1.08)
    for t_,r_,q in ((180,2.8,'A'),(0,2.8,'B'),(d,2.2,'C'),(d+180,2.2,'D')): far(ax,O,t_,r_,q,.3)
    lab(ax,U(180+d+(180-d)/2)*.3,'O',fs=9); save(f,ax,f'c6_6_sup{d}',.2)
# অধ্যায় ৭: অঙ্কন
def rayo(ax,t,r=3.6,s='',lw=2): L(ax,O,U(t)*r,lw); s and far(ax,O,t,r,s,.3)
def bis(ax,t1,t2,r,name,rr=1.9,k=1.45,ln=3.6,end=None):
    p,q=U(t1)*r,U(t2)*r; m=(t1+t2)/2
    h=math.dist(p,q)/2; kk=max(k,h*1.25); X=U(m)*(r*math.cos(math.radians((t2-t1)/2))+math.sqrt(kk*kk-h*h)); mark(ax,p,X,20);mark(ax,q,X,20)
    L(ax,O,X+U(m)*.5,2); lab(ax,X+U(m-90)*.42+U(m)*.1,name); return X
def basefig(n,fn):
    f,ax=new(); fn(ax); save(f,ax,nm(n),.15)
def tag(ax,t,r,s,off=.27,side=1): lab(ax,U(t)*r+U(t-90*side)*off,s,fs=10)
def a90(ax,A='A',B='B',C='C',D='D',E='E',F='F',hh=2.4):
    L(ax,V(-3,0),V(3,0)); d,e=V(-1.5,0),V(1.5,0); mark(ax,O,d,22);mark(ax,O,e,22); X=V(0,hh); mark(ax,d,X,18);mark(ax,e,X,18); L(ax,O,X+V(0,.6)); right(ax,O,0)
    lab(ax,V(-3,0),A,-.3);lab(ax,V(3,0),B,.3);lab(ax,O,C,0,-.32);lab(ax,d,D,-.05,-.42,10);lab(ax,e,E,.05,-.42,10);lab(ax,X,F,.55,.05)
basefig('a90',a90); basefig('o90',lambda ax:a90(ax,C='O',F='C'))
def a60(ax,b=True):
    r=2; rayo(ax,0,3.6,'A'); arc(ax,O,r,-6,72); mark(ax,U(0)*r,U(60)*r,22); rayo(ax,60,3.4,'B'); lab(ax,O,'O',-.25,-.15); tag(ax,0,r,'P',.3); lab(ax,U(60)*r,'Q',-.35,.05,10)
def f60(ax): a60(ax); ang(ax,O,0,60,.6,'60°',.98)
basefig('a60',f60)
def f30(ax): a60(ax); bis(ax,0,60,2,'C'); ang(ax,O,0,30,.7,'30°',1.15)
basefig('a30',f30)
def f120(ax):
    r=2; rayo(ax,0,3.6,'A'); arc(ax,O,r,-6,132); mark(ax,U(0)*r,U(60)*r,22); mark(ax,U(60)*r,U(120)*r,22); rayo(ax,120,3.2,'B'); lab(ax,O,'O',0,-.3); tag(ax,0,r,'P',.3); lab(ax,U(60)*r,'Q',.1,.35,10); lab(ax,U(120)*r,'R',-.38,.0,10)
def f120a(ax): f120(ax); ang(ax,O,0,120,.6,'120°',1.0)
basefig('a120',f120a)
def fb120(ax):
    r=1.7; rayo(ax,0,3.4,'A'); rayo(ax,120,3.2,'B'); arc(ax,O,r,-6,126); bis(ax,0,120,r,'C',k=2); lab(ax,O,'O',0,-.3); tag(ax,0,r,'P',.3); lab(ax,U(120)*r,'R',-.36,0,10); ang(ax,O,0,60,.6,'60°',.95); ang(ax,O,60,120,.72,'60°',1.08)
basefig('b120',fb120)
def f45(ax):
    L(ax,V(-1.9,0),V(3.4,0)); lab(ax,V(3.4,0),'A',.3); r=1.4; mark(ax,O,V(-r,0),22); X=V(0,2.6); mark(ax,V(-r,0),X,14); mark(ax,V(r,0),X,14); L(ax,O,V(0,3.2)); lab(ax,V(0,3.2),'C',0,.28)
    arc(ax,O,r,-8,98); lab(ax,O,'O',0,-.3); tag(ax,0,r,'M',.3); lab(ax,V(0,r),'N',-.28,.14,10); return bis(ax,0,90,r,'B',k=1.5)
def f45a(ax): f45(ax); ang(ax,O,0,45,.6,'45°',.98)
basefig('a45',f45a)
def f22(ax):
    r=2.4; rayo(ax,0,4.2,'A'); rayo(ax,45,4,'B'); arc(ax,O,r,-6,51); bis(ax,0,45,r,'D',k=1.3); lab(ax,O,'O',-.25,-.15); tag(ax,0,r,'M',.3); lab(ax,U(45)*r,'K',-.25,.2,10)
basefig('a22',f22)
def f75a(ax,full=False):
    r=2; rayo(ax,0,3.8,'A'); rayo(ax,60,3.8,'B',1.6); arc(ax,O,r,-6,130); mark(ax,U(0)*r,U(60)*r,20); mark(ax,U(60)*r,U(120)*r,20); X=U(90)*3.2; mark(ax,U(60)*r,X,14); mark(ax,U(120)*r,X,14); L(ax,O,U(90)*3.8,1.6); lab(ax,U(90)*3.8,'C',0,.28)
    lab(ax,O,'O',-.2,-.25); tag(ax,0,r,'P',.3); lab(ax,U(60)*r,'Q',.33,-.02,10); lab(ax,U(120)*r,'R',-.3,.12,10)
basefig('a75a',lambda ax:(f75a(ax),ang(ax,O,0,60,.7,'60°',1.1)))
def f75(ax):
    f75a(ax); r=2; lab(ax,U(90)*r,'S',-.25,.16,10); X=U(75)*3.3; mark(ax,U(60)*r,X,12); mark(ax,U(90)*r,X,12); L(ax,O,U(75)*4.1); lab(ax,U(75)*4.1,'D',.08,.28); ang(ax,O,0,75,.7,'75°',1.1)
basefig('a75',f75)
def f135(ax):
    L(ax,V(-3,0),V(3,0)); lab(ax,V(-3,0),'A',-.3); lab(ax,V(3,0),'B',.3); L(ax,O,V(0,3)); lab(ax,V(0,3),'C',.0,.28); r=1.4; arc(ax,O,r,82,188); p,q=U(90)*r,U(180)*r; X=U(135)*2.5; mark(ax,p,X,18); mark(ax,q,X,18); L(ax,O,U(135)*3.2); lab(ax,X,'F',.32,.32); lab(ax,O,'O',0,-.3); lab(ax,q,'M',.02,-.32,10); lab(ax,p,'N',.3,.12,10); arc(ax,O,.6,0,135); lab(ax,U(38)*1.05,'135°',fs=10,it=False)
basefig('a135',f135)
def f150(ax):
    L(ax,V(-3,0),V(3.8,0)); lab(ax,V(-3,0),'B',-.3); lab(ax,V(3.8,0),'A',.3); r=2; arc(ax,O,r,-6,68); mark(ax,U(0)*r,U(60)*r,20); X=bis(ax,0,60,r,'C'); lab(ax,O,'O',0,-.3); tag(ax,0,r,'P',.3); lab(ax,U(60)*r,'Q',.05,.35,10); ang(ax,O,0,30,.8,'30°',1.25); ang(ax,O,30,180,.5,'150°',.95)
basefig('a150',f150)
def f110(ax):
    r=1.7; rayo(ax,0,3.4,'A'); rayo(ax,110,3.2,'B'); arc(ax,O,r,-6,116); bis(ax,0,110,r,'C',k=1.9); lab(ax,O,'O',0,-.3); tag(ax,0,r,'P',.3); lab(ax,U(110)*r,'Q',-.33,.05,10); ang(ax,O,0,55,.6,'55°',.95); ang(ax,O,55,110,.72,'55°',1.08)
basefig('b110',f110)
def fhalf(ax):
    r=1.7; rayo(ax,0,3.4,'Q'); rayo(ax,95,3.2,'R'); arc(ax,O,r,-6,101); mark(ax,U(0)*r,U(95)*r,14); bis(ax,0,95,r,'S',k=1.8); lab(ax,O,'P',0,-.3); tag(ax,0,r,'M',.3); lab(ax,U(95)*r,'N',-.3,.15,10); ang(ax,O,0,47.5,.75,'47.5°',1.2)
basefig('half',fhalf)
def fsb(ax,n4=False):
    A,B=V(0,0),V(5.4,0); L(ax,A,B); m,n=perp_bis(ax,A,B,.66,.35); lab(ax,A,'A',-.3); lab(ax,B,'B',.3); lab(ax,m,'O',.28,-.28); h=math.sqrt((.66*5.4)**2-2.7**2); lab(ax,m+V(0,h),'C',.42,.05); lab(ax,m-V(0,h),'D',.42,-.05); right(ax,m,0,.22); ticks(ax,A,m); ticks(ax,m,B)
basefig('sb',fsb)
def fvil(ax): fsb(ax); E=V(2.7,1.25); dot(ax,E); dash(ax,V(0,0),E); dash(ax,V(5.4,0),E); lab(ax,E,'E',.28,.18)
basefig('vil',fvil)
def fq4(ax):
    A,B=V(0,0),V(8,0); M=V(4,0); L(ax,A,B); perp_bis(ax,A,B,.6,.3); perp_bis(ax,A,M,.66,.3); perp_bis(ax,M,B,.66,.3)
    for p,s,dx,dy in ((A,'A',-.32,0),(B,'B',.32,0),(M,'O',.3,-.33),(V(2,0),'C',.3,-.33),(V(6,0),'D',.3,-.33)): lab(ax,p,s,dx,dy)
    for a,b in ((0,2),(2,4),(4,6),(6,8)): ticks(ax,V(a,0),V(b,0))
basefig('q4',fq4)
def fcs(ax):
    L(ax,V(0,1.4),V(4,1.4)); lab(ax,V(0,1.4),'A',-.3); lab(ax,V(4,1.4),'B',.3); L(ax,O,V(5.2,0)); mark(ax,O,V(4,0),14); lab(ax,O,'P',-.3); lab(ax,V(4,0),'Q',.22,-.35); lab(ax,V(5.2,0),'X',.3); dot(ax,V(0,1.4));dot(ax,V(4,1.4));dot(ax,O)
basefig('cs',fcs)
def onecopy(ax,v,l,m,n,a,b,t=50,cp=True):
    r=1.5; L(ax,v,v+V(3,0)); L(ax,v,v+U(t)*2.9); arc(ax,v,r,-7,t+7); lab(ax,v,l,-.25,-.18); lab(ax,v+V(3,0),b,.27); lab(ax,v+U(t)*2.9,a,.15,.27); lab(ax,v+V(r,0),m,.05,-.33,10); lab(ax,v+U(t)*r,n,-.3,.12,10)
    if cp: mark(ax,v+V(r,0),v+U(t)*r,24)
def fca(ax): onecopy(ax,O,'B','M','N','A','C',cp=False); onecopy(ax,V(4.6,0),'E','G','H','D','F'); ang(ax,O,0,50,.5,'50°',.92)
basefig('ca',fca)
def fdbl(ax):
    r=1.6; rayo(ax,0,3.2,'F'); rayo(ax,50,3.1,'D',1.5); rayo(ax,100,3.1,'L'); arc(ax,O,r,-6,108); mark(ax,U(0)*r,U(50)*r,20); mark(ax,U(50)*r,U(100)*r,20); lab(ax,O,'E',-.2,-.25); tag(ax,0,r,'G',.3); lab(ax,U(50)*r,'H',.36,.0,10); lab(ax,U(100)*r,'K',-.3,.15,10); ang(ax,O,0,50,.5,'50°',.9); ang(ax,O,50,100,.6,'50°',.98)
basefig('dbl',fdbl)
def foff(ax):
    L(ax,V(-3,0),V(3,0)); P=V(0,2); a,b=V(-1.7,0),V(1.7,0); R=math.hypot(1.7,2); t=math.degrees(math.atan2(-2,-1.7)); arc(ax,P,R,t-9,-t-180+9 if False else -(180+t)+9 if False else math.degrees(math.atan2(-2,1.7))+9); E=V(0,-1.6); mark(ax,a,E,18); mark(ax,b,E,18); L(ax,P,V(0,-2.1)); dot(ax,P); right(ax,O,0,.24)
    for p,s,dx,dy in ((V(-3,0),'A',-.3,0),(V(3,0),'B',.3,0),(P,'P',0,.3),(a,'C',-.2,.3),(b,'D',.2,.3),(E,'E',.4,0),(O,'Q',-.25,.27)): lab(ax,p,s,dx,dy)
basefig('off',foff)
def finc(ax):
    A,B,C=tri(ax,60,50,5); a,b,c=math.dist(B,C),math.dist(A,C),math.dist(A,B); I=(A*a+B*b+C*c)/(a+b+c)
    for X,t1,t2 in ((B,0,60),(C,130,180),(A,240,310)):
        d=(I-X)/math.hypot(*(I-X)); m=(t1+t2)/2; r=.9; arc(ax,X,r,t1-5,t2+5); h=(t2-t1)/2; Y=X+U(m)*(r*math.cos(math.radians(h))+.62); mark(ax,X+U(t1)*r,Y,26); mark(ax,X+U(t2)*r,Y,26); L(ax,X,I+d*.55,1.1)
    dot(ax,I); lab(ax,I,'I',.42,.12)
basefig('inc',finc)
def fcir(ax):
    r=2; arc(ax,O,r,0,360,2); A,B=V(-r,0),V(r,0); L(ax,A,B); L(ax,V(0,-r),V(0,r)); k=2.9; h=math.sqrt(k*k-4)
    for s in (1,-1): X=V(0,s*h); mark(ax,A,X,16); mark(ax,B,X,16); dash(ax,V(0,s*r),X+V(0,s*.25))
    right(ax,O,0,.22); 
    for p,s,dx,dy in ((A,'A',-.3,0),(B,'B',.3,0),(V(0,r),'C',.5,.12),(V(0,-r),'D',.5,-.12),(O,'O',-.24,-.24)): lab(ax,p,s,dx,dy)
basefig('cir',fcir)
def quad(w,h,X=True):
    def g(ax):
        A,B,C,D=V(0,0),V(w,0),V(w,h),V(0,h); L(ax,A,B);L(ax,B,C);L(ax,C,D);L(ax,D,A); thin(ax,B,B+V(1,0)); thin(ax,D,D+V(0,1)); mark(ax,A,D,14); mark(ax,A,B,14) if w==h else None; mark(ax,B,C,16); mark(ax,D,C,16); right(ax,A,0,.26); dash(ax,A,C); dash(ax,B,D)
        for p,s,dx,dy in ((A,'A',-.25,-.22),(B,'B',.1,-.3),(C,'C',.3,.25),(D,'D',-.3,0),(B+V(1,0),'X',.25,0),(D+V(0,1),'Y',0,.28)): lab(ax,p,s,dx,dy)
        lab(ax,(A+B)/2,f'{w} cm',0,-.32,10,False)
        lab(ax,(A+D)/2,f'{h} cm',-.55,0,10,False)
    return g
basefig('sq',quad(4,4)); basefig('rec',quad(6,4))
def feq(ax):
    B,C=V(0,0),V(5,0); A=U(60)*5; L(ax,A,B);L(ax,B,C);L(ax,A,C); mark(ax,B,A,16); mark(ax,C,A,16); D=V(2.5,0); dash(ax,A,D); right(ax,D,0,.26)
    for p,s,dx,dy in ((A,'A',.0,.5),(B,'B',-.28,-.12),(C,'C',.28,-.12),(D,'D',0,-.32)): lab(ax,p,s,dx,dy)
    for p,q,dx,dy in ((A,B,-.6,.1),(A,C,.6,.1)): lab(ax,(p+q)/2,'5 cm',dx,dy,10,False)
basefig('eq',feq)
def cb(ax,full):
    L(ax,V(-3,0),V(3,0)); L(ax,U(120)*2.9,U(300)*2.9)
    for t,s in ((180,'A'),(0,'B')): far(ax,O,t,3,s,.3)
    far(ax,O,120,2.9,'C',.3); far(ax,O,300,2.9,'D',.3); lab(ax,O,'O',.3,.25)
    if full:
        r=1.3; arc(ax,O,r,113,187); X=U(150)*2.5; mark(ax,U(120)*r,X,18); mark(ax,U(180)*r,X,18); L(ax,O,U(150)*3,1.4); lab(ax,U(150)*3,'E',-.27,.12); dash(ax,O,U(330)*2.9); lab(ax,U(330)*2.9,'F',.28,-.12); lab(ax,U(180)*r,'P',0,-.32,10); lab(ax,U(120)*r,'Q',.3,.08,10)
    else: ang(ax,O,120,180,.6,'60°',1.0)
basefig('cb0',lambda ax:cb(ax,0)); basefig('cb',lambda ax:cb(ax,1))
def fsum(ax):
    L(ax,V(0,1.7),V(4,1.7)); lab(ax,V(2,1.7),'a',0,.25); L(ax,V(0,1),V(2.5,1)); lab(ax,V(1.25,1),'b',0,.25); L(ax,O,V(7.4,0)); mark(ax,O,V(4,0),12); mark(ax,V(4,0),V(6.5,0),18)
    for p,s,dx,dy in ((O,'P',-.3,0),(V(4,0),'Q',.2,-.38),(V(6.5,0),'R',.2,-.38),(V(7.4,0),'X',.3,0),(V(2,0),'a',0,.25),(V(5.25,0),'b',0,.25)): lab(ax,p,s,dx,dy)
basefig('sum',fsum)
def fdif(ax):
    L(ax,V(0,1.7),V(4,1.7)); lab(ax,V(2,1.7),'a',0,.25); L(ax,V(0,1),V(2.5,1)); lab(ax,V(1.25,1),'b',0,.25); L(ax,O,V(5.2,0)); mark(ax,O,V(4,0),12); mark(ax,V(4,0),V(1.5,0),18)
    for p,s,dx,dy in ((O,'P',-.3,0),(V(4,0),'Q',.2,-.38),(V(1.5,0),'S',.05,-.42),(V(5.2,0),'X',.3,0),(V(2.75,0),'b',0,.25),(V(.75,0),'a − b',0,.25)): lab(ax,p,s,dx,dy)
basefig('dif',fdif)
def fpar(ax):
    L(ax,V(-1.8,0),V(5.8,0)); lab(ax,V(-1.8,0),'A',-.3); lab(ax,V(5.8,0),'B',.3)
    for x,s,e in ((0,'C','E'),(4,'D','F')):
        v=V(x,0); X=V(x,2.3); a,b=v-V(1.2,0),v+V(1.2,0); mark(ax,v,a,24); mark(ax,v,b,24); mark(ax,a,X,16); mark(ax,b,X,16); L(ax,v,X+V(0,.6)); right(ax,v,0,.24); lab(ax,v,s,0,-.32); lab(ax,X,e,.55,.05)
    lab(ax,V(2,0),'4 cm',0,-.32,10,False)
basefig('par',fpar)
def fce(ax):
    L(ax,V(-2.6,0),V(3.4,0)); E_=V(0,2.75); a,b=V(-1.1,0),V(1.1,0); X=V(0,1.15); mark(ax,O,a,24);mark(ax,O,b,24);mark(ax,a,X,16);mark(ax,b,X,16); L(ax,O,V(0,4.4)); right(ax,O,0,.24)
    p,q=E_+V(0,.9),E_-V(0,.9); mark(ax,E_,p,24); mark(ax,E_,q,24); Y=E_+V(1.9,0); mark(ax,p,Y,16); mark(ax,q,Y,16); L(ax,E_,E_+V(2.7,0)); right(ax,E_,0,.24); dot(ax,E_)
    for w,n_,dx,dy in ((V(-2.6,0),'A',-.3,0),(V(3.4,0),'B',.3,0),(O,'C',0,-.32),(V(0,4.4),'D',0,.28),(E_,'E',-.3,0),(Y,'F',.05,.48)): lab(ax,w,n_,dx,dy)
basefig('ce',fce)
def frt(ax):
    B,C,A=V(0,0),V(4,0),V(0,3); L(ax,B,C);L(ax,A,B);L(ax,A,C); thin(ax,V(-1.6,0),B); thin(ax,C,C+V(.9,0)); thin(ax,A,A+V(0,.9)); a,b=V(-1,0),V(1,0); X=V(0,1.9); mark(ax,B,a,24);mark(ax,B,b,24);mark(ax,a,X,16);mark(ax,b,X,16); mark(ax,B,A,12); mark(ax,B,C,12); right(ax,B,0,.26)
    for p,s,dx,dy in ((A,'A',.32,.22),(B,'B',-.1,-.32),(C,'C',.05,-.42),(C+V(.9,0),'X',.25,0),(A+V(0,.9),'Y',0,.27)): lab(ax,p,s,dx,dy)
    lab(ax,V(2,0),'4 cm',0,-.35,10,False); lab(ax,V(0,1.5),'3 cm',-.6,-.4,10,False)
basefig('rt',frt)
def fasa(ax):
    B,C=V(0,0),V(5,0); t=5*math.sin(math.radians(45))/math.sin(math.radians(75)); A=U(60)*t; L(ax,B,C);L(ax,B,A);L(ax,A,C); thin(ax,A,U(60)*(t+1)); thin(ax,A,A+U(135)*1); thin(ax,C,C+V(0,3.6)); thin(ax,C,C+V(1.3,0))
    r=1.1; arc(ax,B,r,-7,67); mark(ax,U(0)*r,U(60)*r,24); lab(ax,V(r,0),'P',.1,-.3,10); lab(ax,U(60)*r,'Q',-.3,.1,10)
    a,b=C-V(1,0),C+V(1,0); mark(ax,C,b,24); X=C+V(0,1.9); mark(ax,a,X,16);mark(ax,b,X,16); arc(ax,C,1,84,186); Y=C+U(135)*1.9; mark(ax,a,Y,16); mark(ax,C+V(0,1),Y,16)
    for p,s,dx,dy in ((A,'A',.02,.42),(B,'B',-.27,-.12),(C,'C',.02,-.32),(U(60)*(t+1),'X',.12,.25),(A+U(135)*1,'Y',-.2,.2),(C+V(0,3.6),'Z',0,.27)): lab(ax,p,s,dx,dy)
    lab(ax,V(2.5,0),'5 cm',0,-.35,10,False); ang(ax,B,0,60,.42,'60°',.78); ang(ax,C,135,180,.5,'45°',.82)
basefig('asa',fasa)
def fdia(ax):
    A,B=V(-3,0),V(3,0); L(ax,A,B); arc(ax,O,3,0,360,2); k=4.2; h=math.sqrt(k*k-9)
    for s in (1,-1): X=V(0,s*h); mark(ax,A,X,20); mark(ax,B,X,20)
    dash(ax,V(0,h+.1),V(0,-h-.1)); C=U(55)*3; L(ax,A,C,1.4); L(ax,B,C,1.4); right2(ax,C,A,B,.3)
    for p,s,dx,dy in ((A,'A',-.35,0),(B,'B',.35,0),(O,'O',-.28,-.3),(C,'C',.25,.28)): lab(ax,p,s,dx,dy)
basefig('dia',fdia)
# অধ্যায় ৮: রেখাচিত্র
def line(n,ys,yt,xl,yl,xs=None,brk=False):
    xs=xs or list(range(1,len(ys)+1)); f,ax=plt.subplots(figsize=(5.2,3.4),dpi=160); ax.plot(xs,ys,'k-o',lw=1.8,ms=4.5); ax.set_xticks(xs); ax.set_yticks(yt)
    st=yt[1]-yt[0]; ax.set_ylim(yt[0],yt[-1]+st*.35); ax.set_xlim(xs[0]-.6,xs[-1]+.6); ax.set_axisbelow(True); ax.grid(True,color='#c4c4c4',lw=.6)
    for x,y in zip(xs,ys): ax.annotate(str(y),(x,y),textcoords='offset points',xytext=(0,6),ha='center',fontsize=8.5,bbox=dict(fc='white',ec='none',pad=.6))
    ax.set_xlabel(xl,fontsize=9); ax.set_ylabel(yl,fontsize=9); ax.tick_params(labelsize=8.5)
    for s in ('top','right'): ax.spines[s].set_visible(False)
    if brk: ax.plot([0,-.018,.018,0],[.02,.04,.06,.08],transform=ax.transAxes,color='k',lw=1.2,clip_on=False)
    f.savefig(OUT+f'c6_8_{n}.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(f)
R=lambda a,b,s:list(range(a,b+1,s))
line('bk1',[35,28,36,25,20,38,31,36,26,34],R(0,40,5),'X: order of the numbers','Y: value')
line('b4',[24,26,25,28,30,27,29],R(20,32,2),'X: day','Y: temperature (°C)',brk=True)
line('b5',[6,10,4,8,12,0,9,7],R(0,14,2),'X: over','Y: run')
line('b10',[20,45,60,110,180,245],R(0,250,50),'X: month','Y: rainfall (mm)')
line('b11',[30,42,28,50,36,54],R(0,60,10),'X: day','Y: number of books')
line('b15',[300,330,310,360,380,420],R(280,440,20),'X: year','Y: number of students',R(2020,2025,1),True)
line('b17',[8,9,7,10,12,14,10],R(0,16,2),'X: day','Y: unit')
line('b21',[2,5,9,12,16,22],R(0,25,5),'X: week','Y: height (cm)')
line('b24',[38,42,40,36,41,43],R(34,44,2),'X: day','Y: students present',brk=True)
line('b27',[40,45,60,85,75,55],R(0,90,10),'X: month','Y: price (Tk per kg)')
line('bs4',[145,140,155,150,165,160],R(135,170,5),'X: order of the students','Y: height (cm)',brk=True)
if len(sys.argv)>1:   # বইয়ের চিত্র
    import subprocess
    from PIL import Image,ImageChops
    BX={'c6_1_mq4':(41,.445,.478,.640,.628),'c6_3_mq5':(80,.155,.215,.450,.286),'c6_6_mq1':(127,.150,.415,.440,.5405),'c6_6_mq2':(127,.150,.665,.530,.812),'c6_6_mq5':(126,.130,.280,.375,.462),'c6_7_mq4':(141,.130,.066,.545,.232),'c6_7_cq':(141,.225,.498,.640,.676),'c6_6_bk2':(119,.545,.633,.888,.745),'c6_6_bk4':(119,.545,.797,.895,.953),'c6_7_ex9':(140,.550,.492,.920,.625)}
    for n,(pg,x0,y0,x1,y1) in BX.items():
        subprocess.run(['pdftoppm','-r','200','-f',str(pg),'-l',str(pg),'-gray','-singlefile','-png',sys.argv[1],'/tmp/_c6pg'],check=True)
        im=Image.open('/tmp/_c6pg.png').convert('L'); w,h=im.size; im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
        b=ImageChops.invert(im).point(lambda v:255 if v>40 else 0).getbbox(); im=im.crop((max(b[0]-10,0),max(b[1]-10,0),min(b[2]+10,im.width),min(b[3]+10,im.height))); im.save(OUT+n+'.png'); print(n,im.size)
