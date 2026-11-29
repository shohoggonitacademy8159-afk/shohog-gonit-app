import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, math
OUT='/home/claude/sohog-ganit-app/www/qimg/'
def P(deg,r=1): return np.array([r*math.cos(math.radians(deg)), r*math.sin(math.radians(deg))])
def new():
    f,ax=plt.subplots(figsize=(2.6,2.6),dpi=110); ax.set_aspect('equal'); ax.axis('off'); return f,ax
def seg(ax,a,b,**k): ax.plot([a[0],b[0]],[a[1],b[1]],color='k',lw=1.2,**k)
def lab(ax,p,t,dx=0,dy=0): ax.text(p[0]+dx,p[1]+dy,t,fontsize=11,ha='center',va='center',family='serif',style='italic')
def circ(ax,c=(0,0),r=1): ax.add_patch(plt.Circle(c,r,fill=False,lw=1.3))
def save(f,n): f.savefig(OUT+n,bbox_inches='tight',pad_inches=0.04,facecolor='white'); plt.close(f)
def rmark(ax,p,u,v,s=0.08):
    u=u/np.linalg.norm(u); v=v/np.linalg.norm(v); a=p+u*s; b=a+v*s; c=p+v*s
    ax.plot([a[0],b[0],c[0]],[a[1],b[1],c[1]],color='k',lw=0.9)
# T6: নমুনা ৫ — AB = AC, OD ⊥ AB
f,ax=new(); circ(ax); C=P(90); A=P(205); B=P(-25); O=np.zeros(2)
D=(A+B)/2
for a,b in [(A,B),(B,C),(C,A),(O,A),(O,B),(O,D)]: seg(ax,a,b)
rmark(ax,D,O-D,B-A); ax.plot(*O,'k.',ms=4)
lab(ax,C,'C',0,.12); lab(ax,A,'A',-.12,0); lab(ax,B,'B',.12,0); lab(ax,O,'O',0,.12); lab(ax,D,'D',-.05,-.12)
save(f,'c10_8_t6.png')
# T2: ৮.৩ প্রশ্ন ৫ — BD ব্যাস, BD ∠ADC এর সমদ্বিখণ্ডক
f,ax=new(); circ(ax); B=P(-15); D=P(165); A=P(165+2*math.degrees(math.asin(0.6))+0) ; 
# A: ∠BOA such that AB=3 when r=2.5 → chord 1.2 in unit circle → central angle 2asin(0.6)
t=2*math.degrees(math.asin(0.6)); A=P(-15-t); Cc=P(-15+t)
for a,b in [(A,B),(B,Cc),(Cc,D),(D,A),(B,D),(O,A),(O,Cc)]: seg(ax,a,b)
ax.plot(*O,'k.',ms=4)
lab(ax,A,'A',0,-.13); lab(ax,B,'B',.13,0); lab(ax,Cc,'C',.1,.08); lab(ax,D,'D',-.12,.05); lab(ax,O,'O',0,.12)
save(f,'c10_8_t2.png')
# T1: ৮.২ প্রশ্ন ৪
f,ax=new(); circ(ax); A=P(100); B=P(200); Dd=P(-12); Cc=P(-75)
def inter(p1,p2,p3,p4):
    d1=p2-p1; d2=p4-p3; M=np.array([d1,-d2]).T; s=np.linalg.solve(M,p3-p1); return p1+s[0]*d1
E=inter(A,Cc,B,Dd)
for a,b in [(A,B),(B,Cc),(Cc,Dd),(Dd,A),(A,Cc),(B,Dd),(O,B),(O,Dd)]: seg(ax,a,b)
ax.plot(*O,'k.',ms=4)
lab(ax,A,'A',0,.12); lab(ax,B,'B',-.12,0); lab(ax,Dd,'D',.12,0); lab(ax,Cc,'C',0,-.12); lab(ax,O,'O',.1,.08); lab(ax,E,'E',.1,.09)
save(f,'c10_8_t1.png')
# T4: অন্তঃসমদ্বিখণ্ডক ও বহিঃসমদ্বিখণ্ডক
f,ax=plt.subplots(figsize=(3,3),dpi=110); ax.set_aspect('equal'); ax.axis('off')
X=np.array([0.3,3.2]); Y=np.array([-1.4,0.6]); Z=np.array([1.6,0.6])
a=np.linalg.norm(Y-Z); b=np.linalg.norm(X-Z); c=np.linalg.norm(X-Y)
M=(a*X+b*Y+c*Z)/(a+b+c); N=(-a*X+b*Y+c*Z)/(-a+b+c)
Pp=Y+(Y-X)*0.45; Q=Z+(Z-X)*0.45
for p,q in [(X,Pp),(X,Q),(Y,Z),(Y,M),(Z,M),(Y,N),(Z,N)]: seg(ax,p,q)
for p,t,dx,dy in [(X,'X',0,.15),(Y,'Y',-.15,.05),(Z,'Z',.15,.05),(M,'M',0,.17),(N,'N',0,-.17),(Pp,'P',-.15,0),(Q,'Q',.15,0)]: lab(ax,p,t,dx,dy)
save(f,'c10_8_t4.png')
print('ok')
