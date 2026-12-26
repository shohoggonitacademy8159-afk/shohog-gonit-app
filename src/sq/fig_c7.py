# ৭ম গণিত বইয়ের অনুশীলনী ও এমসিকিউ এর চিত্র → www/qimg/c7_*.png; বইয়ের চিত্র কাটা: python3 src/sq/fig_c7.py <PDF>
import sys,math
from fig_c10_7c import plt,OUT,V,U,new,save,L,thin,dash,arc,mark,lab,dot,ang,right,right2,ticks,ix_circles
O=V(0,0); PDF=sys.argv[1] if len(sys.argv)>1 else None
def arrow(ax,a,b): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='<->',color='k',lw=1.4,shrinkA=0,shrinkB=0)); ax.plot([a[0],b[0]],[a[1],b[1]],alpha=0)
def poly(ax,*p): [L(ax,a,b) for a,b in zip(p,p[1:]+p[:1])]
def labs(ax,D): [lab(ax,p,s,dx,dy) for p,s,dx,dy in D]
# অধ্যায় ৭: ছক কাগজে লেখ
def grid(name,xr,yr,draw,sz=4.4):
    x0,x1=xr;y0,y1=yr; f,ax=plt.subplots(figsize=(sz,sz*(y1-y0+2)/(x1-x0+2)),dpi=160); ax.set_aspect('equal'); ax.axis('off')
    for x in range(x0,x1+1): ax.plot([x,x],[y0,y1],color='#b5b5b5',lw=.6)
    for y in range(y0,y1+1): ax.plot([x0,x1],[y,y],color='#b5b5b5',lw=.6)
    for a,b in (((x0-.6,0),(x1+.6,0)),((0,y0-.6),(0,y1+.6))): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='<->',color='k',lw=1.2,shrinkA=0,shrinkB=0))
    k=max(x1-x0,y1-y0)/14
    for p,s in (((x1+1.0,0),'X'),((x0-1.1,0),"X'"),((0,y1+1.05),'Y'),((0,y0-1.1),"Y'")): ax.text(*p,s,ha='center',va='center',fontsize=10,style='italic')
    ax.text(-.45*k,-.5*k,'O',ha='center',va='center',fontsize=9,style='italic')
    for x in range(x0+(-x0)%2,x1+1,2):
        if x: ax.text(x,-.5*k,str(x).replace('-','−'),ha='center',va='center',fontsize=7)
    for y in range(y0+(-y0)%2,y1+1,2):
        if y: ax.text(-.5*k,y,str(y).replace('-','−'),ha='center',va='center',fontsize=7)
    draw(ax); ax.set_xlim(x0-1.5,x1+1.5); ax.set_ylim(y0-1.5,y1+1.5); f.savefig(OUT+name+'.png',bbox_inches='tight',pad_inches=.03,facecolor='white'); plt.close(f)
def pts(ax,P,off):
    for (x,y),(s,dx,dy) in zip(P,off): ax.plot(x,y,'ko',ms=4.5); ax.text(x+dx,y+dy,s,fontsize=8.5,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=.5,alpha=.9))
def shape(P,off):
    def d(ax): Q=P+P[:1]; ax.fill(*zip(*P),color='#d9d9d9',zorder=.5); ax.plot(*zip(*Q),'k',lw=2); pts(ax,P,off)
    return d
grid('c7_7_a10',(-2,8),(-2,8),shape([(2,2),(6,2),(6,6),(2,6)],[('A(2, 2)',-.2,-.55),('B(6, 2)',.3,-.55),('C(6, 6)',.3,.55),('D(2, 6)',-.1,.55)]),4)
grid('c7_7_b10',(-8,10),(-8,8),shape([(0,0),(-6,-6),(8,6)],[('',0,0),('A(−6, −6)',0,-.9),('B(8, 6)',0,.8)]),4.6)
def ln(P,off,x0,x1):
    (a,b),(c,d)=P[0],P[-1]; m=(d-b)/(c-a); g=lambda x:b+m*(x-a); return lambda ax:(ax.plot([x0,x1],[g(x0),g(x1)],'k',lw=1.8),pts(ax,P,off))
def two(*D): return lambda ax:[d(ax) for d in D]
grid('c7_7_a11',(-3,8),(-5,5),ln([(2,-2),(4,0),(6,2)],[('(2, −2)',1.5,-.2),('(4, 0)',1.2,-1.05),('(6, 2)',1.3,-.2)],0,8.4),4.2)
grid('c7_7_b11',(-6,5),(-4,7),ln([(-2,0),(-1,2),(0,4)],[('(−2, 0)',-1.2,.55),('(−1, 2)',-1.4,.1),('(0, 4)',1.2,.1)],-3.8,1.3),4.2)
grid('c7_7_c11',(-3,9),(-5,5),ln([(3,-2),(5,0),(7,2)],[('(3, −2)',1.5,-.2),('(5, 0)',1.2,-1.05),('(7, 2)',1.3,-.2)],1,9.2),4.2)
grid('c7_7_d11',(-8,5),(-10,4),two(ln([(-4,-7),(-2,-3),(0,1)],[('(−4, −7)',-2,.1),('(−2, −3)',-1.9,.1),('(0, 1)',-1.2,.35)],-5.3,1.3),ln([(-4,-7),(-2,-5),(0,-3)],[('',0,0),('(−2, −5)',1.9,-.3),('(0, −3)',1.5,-.3)],-6.6,3)),4.4)
grid('c7_7_e11',(-4,7),(-3,13),two(ln([(0,4),(1,7),(2,10)],[('(0, 4)',-1.5,.1),('(1, 7)',-1.5,.1),('(2, 10)',1.7,-.1)],-2,2.7),ln([(0,0),(1,5),(2,10)],[('',0,0),('(1, 5)',1.4,-.1),('',0,0)],-.4,2.5)),3.8)
# অধ্যায় ৯: প্রমাণের চিত্র
f,ax=new(); A,B,C,D=V(.8,3),V(0,0),V(4.6,.2),V(4,2.7); poly(ax,A,B,C,D); L(ax,A,C,1.3); labs(ax,((A,'A',-.2,.25),(B,'B',-.25,-.2),(C,'C',.28,-.15),(D,'D',.25,.22))); save(f,ax,'c7_9_quad',.2)
f,ax=new(); A,B,C,E=V(0,3),V(4,0),V(0,0),V(0,-1); D=V(1.92,1.56); L(ax,A,E);L(ax,A,B);L(ax,C,B);L(ax,E,D); Q=V(.75,0); right2(ax,D,A,E,.22); right2(ax,C,B,A,.22); labs(ax,((A,'A',-.05,.28),(B,'B',.28,0),(C,'C',-.28,0),(E,'E',0,-.28),(D,'D',.2,.24),(Q,'O',.22,-.25))); save(f,ax,'c7_9_ceo',.2)
def T3(ax,A,B,C): poly(ax,A,B,C)
def bis(p,a,b): u=(a-p)/math.hypot(*(a-p))+(b-p)/math.hypot(*(b-p)); return u/math.hypot(*u)
def meet(p,u,q,v): d=u[0]*-v[1]+v[0]*u[1]; w=q-p; t=(w[0]*-v[1]+v[0]*w[1])/d; return p+u*t
f,ax=new(); B,C,A=V(0,0),V(4.4,0),V(3.2,2.7); T3(ax,A,B,C); P=meet(B,bis(B,A,C),C,bis(C,A,B)); L(ax,B,P,1.4);L(ax,C,P,1.4); labs(ax,((A,'A',.05,.28),(B,'B',-.27,-.1),(C,'C',.27,-.1),(P,'P',0,.3))); save(f,ax,'c7_9_pbc',.2)
f,ax=new(); B,C,A,D=V(0,0),V(2.8,0),V(1.4,2.6),V(5,0); T3(ax,A,B,C); L(ax,C,D); L(ax,A,D); ticks(ax,A,B);ticks(ax,A,C); labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',0,-.3),(D,'D',.27,-.1))); save(f,ax,'c7_9_abd',.2)
f,ax=new(); A,C=V(0,2),V(0,-2.8); B,D=V(-1.8,.6),V(1.8,.6); poly(ax,A,B,C,D); L(ax,A,C,1.4); ticks(ax,A,B);ticks(ax,A,D);ticks(ax,B,C,2);ticks(ax,D,C,2); labs(ax,((A,'A',0,.28),(B,'B',-.28,0),(C,'C',0,-.3),(D,'D',.28,0))); save(f,ax,'c7_9_kite',.2)
B,C,A=V(0,0),V(4.4,0),V(1.1,2.8); D=(B+C)/2; E=2*D-A
f,ax=new(); T3(ax,A,B,C); L(ax,A,D,1.4); ticks(ax,B,D);ticks(ax,D,C); labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',.27,-.1),(D,'D',0,-.32))); save(f,ax,'c7_9_med',.2)
f,ax=new(); T3(ax,A,B,C); L(ax,A,D,1.4); dash(ax,D,E); dash(ax,E,C); ticks(ax,B,D);ticks(ax,D,C);ticks(ax,A,D,2);ticks(ax,D,E,2); labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',.27,.1),(D,'D',-.3,-.25),(E,'E',.1,-.28))); save(f,ax,'c7_9_med2',.2)
f,ax=new(); B,C,A,D=V(0,0),V(3.4,0),V(1.7,2.9),V(1,0); T3(ax,A,B,C); L(ax,A,D,1.4); ticks(ax,A,B);ticks(ax,A,C); labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',.27,-.1),(D,'D',0,-.3))); save(f,ax,'c7_9_ad',.2)
f,ax=new(); A,B,C,D=V(0,0),V(0,2.8),V(4,0),V(2,0); T3(ax,A,B,C); L(ax,B,D,1.4); right(ax,A,0,.24); labs(ax,((A,'A',-.25,-.15),(B,'B',0,.28),(C,'C',.27,-.1),(D,'D',0,-.3))); save(f,ax,'c7_9_bd',.2)
# ৯.৩ অঙ্কন
sn=lambda d:math.sin(math.radians(d))
def ray(ax,B,x,s='X'): thin(ax,B,B+V(x,0)); lab(ax,B+V(x,0),s,.22,0,10)
def nm(ax,A,B,C,k=.3): labs(ax,((A,'A',.04,k+.05),(B,'B',-.27,-.12),(C,'C',.02,-.32)))
def side(ax,a,b,s,k=.36):
    m=(a+b)/2; d=(b-a)/math.hypot(*(b-a)); lab(ax,m+V(-d[1],d[0])*k,s,0,0,10,False)
def sss(n,c,b,a):   # AB=c, AC=b, BC=a
    f,ax=new(); B,C=O,V(a,0); A=ix_circles(B,c,C,b); ray(ax,B,a+1); T3(ax,A,B,C); mark(ax,B,A,24);mark(ax,C,A,24);mark(ax,B,C,10); nm(ax,A,B,C,.35); side(ax,B,A,f'{c} cm',.45);side(ax,A,C,f'{b} cm',.45);side(ax,C,B,f'{a} cm',.34); save(f,ax,'c7_9_'+n,.2)
sss('c6a',3,4,6); sss('c6b',3.5,4.7,5.6)
def sas(n,c,a,d):
    f,ax=new(); B,C=O,V(a,0); A=U(d)*c; ray(ax,B,a+.9); thin(ax,A,U(d)*(c+.9)); lab(ax,U(d)*(c+.9),'Y',.15,.2,10); T3(ax,A,B,C); mark(ax,B,A,14);mark(ax,B,C,10); ang(ax,B,0,d,.5,f'{d}°',.88); labs(ax,((A,'A',-.3,.12),(B,'B',-.27,-.12),(C,'C',.02,-.32))); side(ax,B,A,f'{c} cm',.45); side(ax,C,B,f'{a} cm',.34); save(f,ax,'c7_9_'+n,.2)
sas('c7a',3,4,60); sas('c7b',3.8,4.7,45)
def asa(n,a,b,c,r90=None,k=''):
    f,ax=new(); B,C=O,V(a,0); t=a*sn(c)/sn(b+c); A=U(b)*t; s=a*sn(b)/sn(b+c); thin(ax,A,U(b)*(t+.9)); thin(ax,A,C+U(180-c)*(s+.9)); lab(ax,U(b)*(t+.9),'X',.15,.2,10); lab(ax,C+U(180-c)*(s+.9),'Y',-.15,.2,10); T3(ax,A,B,C)
    if b==90: right(ax,B,0,.26)
    else: ang(ax,B,0,b,.55,f'{b}°',1.05 if b<40 else .92)
    if c==90: right(ax,C,90,.26)
    else: ang(ax,C,180-c,180,.55,f'{c}°',1.05 if c<40 else .95)
    labs(ax,((A,'A',*((.35,-.02) if b==90 else (-.35,.05) if c==90 else (0,.42))),(B,'B',-.27,-.12),(C,'C',.25,-.15))); side(ax,C,B,f'{a} cm',.34); save(f,ax,'c7_9_'+n,.2)
asa('c8a',5,30,45); asa('c8b',4.5,45,60); asa('c9a',5,30,30); asa('c9b',4,30,90); asa('c12',5,90,45)
f,ax=new(); A=U(60)*6; ray(ax,O,7.2); thin(ax,O,U(60)*7); lab(ax,U(60)*7,'Y',.2,.2,10); L(ax,O,A); arc(ax,A,5,242,298,1.2); dash(ax,A,V(3,0)); right(ax,V(3,0),0,.3); ang(ax,O,0,60,.6,'60°',1.1); labs(ax,((A,'A',-.32,.15),(O,'B',-.3,-.15),(V(3,0),'D',0,-.38))); side(ax,O,A,'6 cm',.5); lab(ax,A+U(292)*5,'5 cm',.75,.1,10,False); lab(ax,V(3,2.6),'5.2 cm',.6,0,9.5,False); save(f,ax,'c7_9_c10a',.2)
f,ax=new(); A=U(30)*5; h=2.5; q=math.sqrt(16-h*h); C1,C2=V(A[0]+q,0),V(A[0]-q,0); ray(ax,O,8.6); thin(ax,O,U(30)*6); lab(ax,U(30)*6,'Y',.2,.15,10); L(ax,O,A); L(ax,A,C1); L(ax,A,C2,1.5); L(ax,O,C1); mark(ax,A,C1,14);mark(ax,A,C2,14); ang(ax,O,0,30,.75,'30°',1.4); labs(ax,((A,'A',0,.36),(O,'B',-.3,-.15),(C1,'C',.02,-.38),(C2,"C'",.02,-.38))); side(ax,O,A,'5 cm',.4); side(ax,A,C1,'4 cm',.42); lab(ax,(A+C2)/2,'4 cm',.55,-.35,10,False); save(f,ax,'c7_9_c10b',.2)
def hs(n,h,b):
    f,ax=new(); a=math.sqrt(h*h-b*b); A=V(0,a); C=V(b,0); ray(ax,O,b+1); thin(ax,O,V(0,a+1)); lab(ax,V(0,a+1),'Y',0,.25,10); T3(ax,A,O,C); mark(ax,C,A,14); right(ax,O,0,.28); labs(ax,((A,'A',-.33,.05),(O,'B',-.27,-.15),(C,'C',.02,-.36))); side(ax,A,C,f'{h} cm',.5); side(ax,C,O,f'{b} cm',.36); save(f,ax,'c7_9_'+n,.2)
hs('c11a',7,4); hs('c11b',4,3)
# অধ্যায় ১০
f,ax=new(); B,C,A=V(0,0),V(2.8,0),V(1.4,2.6); T3(ax,A,B,C); L(ax,V(-1.4,0),B);L(ax,C,V(4.2,0)); ticks(ax,A,B);ticks(ax,A,C); labs(ax,((A,'A',0,.28),(B,'B',.02,-.3),(C,'C',.02,-.3),(V(-1.4,0),'D',-.27,0),(V(4.2,0),'E',.27,0))); save(f,ax,'c7_10_ext',.2)
def iso(n,mode):
    f,ax=new(); B,C,A=V(0,0),V(3.4,0),V(1.7,3); T3(ax,A,B,C)
    if mode=='med': E,F_=(A+C)/2,(A+B)/2
    elif mode=='pt': E,F_=A+(C-A)*.6,A+(B-A)*.6
    else:
        p=lambda P,X,Y:X+(Y-X)*(((P-X)@(Y-X))/((Y-X)@(Y-X))); E,F_=p(B,A,C),p(C,A,B)
    if mode=='pt': L(ax,B,E,1.5);L(ax,C,F_,1.5); a,b='D','E'
    else: L(ax,B,E,1.5);L(ax,C,F_,1.5); a,b='F','E'
    if mode=='alt': right2(ax,E,A,B,.2); right2(ax,F_,A,C,.2)
    if mode!='pt' and n!='c7_10_alt2': ticks(ax,A,F_) if mode=='alt' else (ticks(ax,A,F_),ticks(ax,F_,B),ticks(ax,A,E),ticks(ax,E,C))
    labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',.27,-.1),(F_,a,-.27,.12),(E,b,.27,.12))); save(f,ax,n,.2)
iso('c7_10_med','med'); iso('c7_10_de','pt'); iso('c7_10_alt2','alt')
f,ax=new(); B,C,A=V(0,0),V(3,0),V(1.5,2.6); T3(ax,A,B,C); ticks(ax,A,B);ticks(ax,A,C);ticks(ax,B,C); labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',.27,-.1))); save(f,ax,'c7_10_equi',.2)
f,ax=new(); B,C,A,Q=V(0,0),V(3.4,0),V(1.7,3),V(1.7,1); T3(ax,A,B,C); [L(ax,Q,p,1.5) for p in (A,B,C)]; ticks(ax,A,B);ticks(ax,A,C);ticks(ax,Q,B,2);ticks(ax,Q,C,2); labs(ax,((A,'A',0,.28),(B,'B',-.27,-.1),(C,'C',.27,-.1),(Q,'O',0,-.32))); save(f,ax,'c7_10_o',.2)
f,ax=new(); A,C=V(0,0),V(4,0); B,D=V(1.5,-1.4),V(1.5,1.4); poly(ax,A,B,C,D); L(ax,A,C,1.5); t=math.degrees(math.atan2(1.4,1.5)); s=math.degrees(math.atan2(1.4,2.5)); arc(ax,A,.45,-t,t); arc(ax,C,.6,180-s,180+s); labs(ax,((A,'A',-.27,0),(B,'B',0,-.28),(C,'C',.27,0),(D,'D',0,.28))); save(f,ax,'c7_10_acbis',.2)
f,ax=new(); A,C=V(0,0),V(4,0); r=2; p=V(1.3,0); h=math.sqrt(1.3*2.7); B,D=V(1.3,-h),V(1.3,h); poly(ax,A,B,C,D); L(ax,A,C,1.5); right2(ax,B,A,C,.24);right2(ax,D,A,C,.24);ticks(ax,A,B);ticks(ax,A,D); labs(ax,((A,'A',-.27,0),(B,'B',0,-.28),(C,'C',.27,0),(D,'D',0,.28))); save(f,ax,'c7_10_rhs',.2)
# অধ্যায় ১১: আয়তলেখ
def hist(name,bd,fr,yt,xl,yl,modal=None,brk=True,tick=None):
    f,ax=plt.subplots(figsize=(5.4,3.5),dpi=160); h=bd[1]-bd[0]; x0=bd[0]-h
    for b,v in zip(bd,fr): ax.bar(b,v,width=h,align='edge',fc='#dcdcdc',ec='k',lw=1.1)
    bx=list(bd)+[bd[-1]+h]; ax.set_xticks(bx); ax.set_xticklabels([f'{b:g}' for b in bx],fontsize=7.5); ax.set_yticks(yt); ax.set_ylim(0,yt[-1]*1.06); ax.set_xlim(x0,bd[-1]+h*1.5)
    for b,v in zip(bd,fr): 
        if v: ax.text(b+h/2,v+yt[-1]*.012,str(v),ha='center',va='bottom',fontsize=8)
    if brk: ax.plot([x0,x0+h*.2,x0+h*.35,x0+h*.5,x0+h*.65,x0+h*.8,bd[0]],[0]*7,'k',lw=.1); zz=[x0+h*(.15+.12*i) for i in range(6)]; ax.plot(zz,[yt[-1]*(.02 if i%2 else 0) for i in range(6)],'k',lw=1,clip_on=False)
    m=None
    if modal is not None:
        a,b=bd[modal],bd[modal]+h; f1,f0,f2=fr[modal],fr[modal-1] if modal else 0,fr[modal+1] if modal+1<len(fr) else 0
        ax.plot([a,b],[f1,f2],'k',lw=1.2); ax.plot([b,a],[f1,f0],'k',lw=1.2); m=a+(f1-f0)/((f1-f0)+(f1-f2))*h; y=f1+(f2-f1)*(m-a)/h; ax.plot([m,m],[0,y],'k--',lw=1.1)
    ax.set_xlabel(xl,fontsize=9); ax.set_ylabel(yl,fontsize=9); ax.tick_params(labelsize=8)
    for s in ('top','right'): ax.spines[s].set_visible(False)
    f.savefig(OUT+name+'.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(f); return m
print(hist('c7_11_h14',[10.5+10*i for i in range(9)],[10,20,35,20,15,10,8,5,3],list(range(0,41,5)),'X: class interval','Y: frequency',2))
H16=[145,160,150,155,148,152,160,165,170,160,175,165,180,175,160,165,145,155,175,170,165,175,145,170,165,160,180,170,165,150]
fr=[sum(145+5*i<=h<150+5*i for h in H16) for i in range(8)]; print(fr,sum(fr)); mi=fr.index(max(fr)); assert fr.count(max(fr))==1; print(hist('c7_11_h16',[144.5+5*i for i in range(8)],fr,list(range(0,8)),'X: height (cm)','Y: number of students',mi))
R=[6,8,10,8,12,8,6,12,7,15,10,12,14,10,8,12,8,14,8,6]; W=[0,0,0,0,0,1,0,0,0,0,1,0,0,1,1,1,2,0,0,0]
f,ax=plt.subplots(figsize=(5.8,3.4),dpi=160); ax.bar(range(1,21),R,width=1,fc='#dcdcdc',ec='k',lw=1.1); ax.set_xticks(range(1,21)); ax.set_yticks(range(0,19,2)); ax.set_ylim(0,18.5); ax.set_xlim(.2,20.8)
for i,(r,w) in enumerate(zip(R,W),1):
    for k in range(w): ax.plot(i,r+.8+k*1.1,'ko',ms=5)
ax.set_xlabel('X: over',fontsize=9); ax.set_ylabel('Y: run',fontsize=9); ax.tick_params(labelsize=8)
for s in ('top','right'): ax.spines[s].set_visible(False)
f.savefig(OUT+'c7_11_h15.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(f)
if PDF:
    import subprocess
    from PIL import Image,ImageChops,ImageDraw
    # বাক্স: ৯৬০ চওড়া পাতার পিক্সেলে; শেষে মোছার বাক্স (পাশের লেখা)
    m=lambda s,*b:tuple((x-(6 if s=='L' else 978))/960 if i%2==0 else y_(x) for i,x in enumerate(b)); y_=lambda y:y/1357.7
    z=lambda ox,oy,*b:tuple((x+ox)/1405.5 if i%2==0 else (x+oy)/1987.8 for i,x in enumerate(b)); a=lambda *b:z(150,650,*b); k=lambda *b:z(700,250,*b)
    BX={'c7_8_m1':(129,m('L',508,494,768,596)),'c7_8_m2':(129,m('L',585,668,800,773)),'c7_8_m3':(129,m('L',488,848,770,1008)),'c7_8_m5':(130,m('R',1240,408,1480,610)),'c7_8_s2':(131,m('L',580,255,825,365),m('L',560,236,600,262)),'c7_8_s3':(131,m('L',555,478,770,612)),
    'c7_9_ex1':(135,m('R',1575,795,1745,942)),'c7_9_m1':(139,m('R',1190,915,1465,1056)),'c7_9_s3':(149,m('L',548,232,775,425),m('L',540,225,570,262)),
    'c7_10_e1':(153,m('R',1595,778,1775,897)),'c7_10_e2':(153,m('R',1590,898,1775,1007)),'c7_10_e3':(153,m('R',1580,1008,1785,1112)),'c7_10_e5':(154,m('L',608,200,740,346)),'c7_10_e6':(154,m('L',608,362,802,466)),'c7_10_f3':(157,m('R',1365,1002,1566,1126)),'c7_10_f4':(158,m('L',625,247,825,365),m('L',610,240,712,257)),'c7_10_f6':(158,m('L',612,412,800,524)),'c7_10_m1':(164,m('R',1230,254,1402,348)),'c7_10_s2':(166,m('R',1600,498,1785,634)),
    'c7_10_g41':(164,a(250,235,452,432)),'c7_10_g42':(164,a(488,235,668,420),a(515,404,640,432)),'c7_10_g43':(164,a(712,232,945,398)),'c7_10_g44':(164,a(255,450,425,594)),'c7_10_g45':(164,a(490,450,674,594)),'c7_10_g46':(164,a(712,460,945,594)),'c7_10_g51':(164,a(358,652,595,840)),'c7_10_g52':(164,a(696,644,862,868)),'c7_10_g6':(164,a(708,884,972,1072)),
    'c7_10_g7':(165,k(128,90,384,254)),'c7_10_g81':(165,k(58,298,274,500)),'c7_10_g82':(165,k(332,256,476,508)),'c7_10_g9':(165,k(26,512,347,722)),'c7_10_g11':(165,m('L',572,824,775,1022))}
    for n,(pg,(x0,y0,x1,y1),*er) in BX.items():
        subprocess.run(['pdftoppm','-r','230','-f',str(pg),'-l',str(pg),'-gray','-singlefile','-png',PDF,'/tmp/_c7pg'],check=True)
        im=Image.open('/tmp/_c7pg.png').convert('L'); w,h=im.size
        for e in er: ImageDraw.Draw(im).rectangle((int(e[0]*w),int(e[1]*h),int(e[2]*w),int(e[3]*h)),fill=255)
        im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))); b=ImageChops.invert(im).point(lambda v:255 if v>40 else 0).getbbox(); im=im.crop((max(b[0]-10,0),max(b[1]-10,0),min(b[2]+10,im.width),min(b[3]+10,im.height))); im.save(OUT+n+'.png')
