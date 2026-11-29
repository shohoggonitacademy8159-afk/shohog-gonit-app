import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, math
from matplotlib.patches import Wedge, Arc
OUT='/home/claude/sohog-ganit-app/www/qimg/'
def lab(ax,p,t,dx=0,dy=0,fs=11,st='italic'): ax.text(p[0]+dx,p[1]+dy,t,fontsize=fs,ha='center',va='center',family='serif',style=st)
def seg(ax,a,b): ax.plot([a[0],b[0]],[a[1],b[1]],color='k',lw=1.2)
def rm(ax,p,u,v,s):
    u=np.array(u)/np.linalg.norm(u); v=np.array(v)/np.linalg.norm(v); a=p+u*s; b=a+v*s; c=p+v*s
    ax.plot([a[0],b[0],c[0]],[a[1],b[1],c[1]],color='k',lw=.9)
# উদাহরণ ৭: ∠B = 90°, AB = 15, AC = 25, BD ⊥ AC
f,ax=plt.subplots(figsize=(2.6,3),dpi=110); ax.set_aspect('equal'); ax.axis('off')
B=np.array([0.,0]); A=np.array([0.,15]); C=np.array([20.,0]); D=A+(C-A)*(9/25)
for p,q in [(A,B),(B,C),(C,A),(B,D)]: seg(ax,p,q)
rm(ax,B,(0,1),(1,0),1.4); rm(ax,D,A-D,B-D,1.4)
lab(ax,A,'A',0,1.2); lab(ax,B,'B',-1,-1); lab(ax,C,'C',1.2,-.6); lab(ax,D,'D',1,1)
lab(ax,(0,7.5),'15',-1.8,0,9,'normal'); lab(ax,(A+C)/2,'25',2,2,9,'normal')
f.savefig(OUT+'c10_16_t1.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(f)
# প্রশ্ন ১১: বর্গক্ষেত্র ABCD (বাহু 12) ও A কেন্দ্রিক 30° বৃত্তকলা ADE
f,ax=plt.subplots(figsize=(2.8,2.8),dpi=110); ax.set_aspect('equal'); ax.axis('off')
A=np.array([0.,12]); D=np.array([12.,12]); B=np.array([0.,0]); C=np.array([12.,0]); E=A+12*np.array([math.cos(math.radians(30)),math.sin(math.radians(30))])
for p,q in [(A,B),(B,C),(C,D),(D,A),(A,E)]: seg(ax,p,q)
ax.add_patch(Arc(A,24,24,theta1=0,theta2=30,lw=1.2)); ax.add_patch(Arc(A,4,4,theta1=0,theta2=30,lw=.8))
rm(ax,C,(-1,0),(0,1),.9)
for p in [(A+B)/2,(C+D)/2]: ax.plot([p[0]-.5,p[0]+.5],[p[1],p[1]],'k',lw=.9)
for p in [(B+C)/2,(A+D)/2]: ax.plot([p[0],p[0]],[p[1]-.5,p[1]+.5],'k',lw=.9)
lab(ax,A,'A',-.9,0); lab(ax,B,'B',-.9,-.5); lab(ax,C,'C',.9,-.5); lab(ax,D,'D',.9,-.3); lab(ax,E,'E',.6,.7)
lab(ax,(3.1,12.8),'30°',0,0,9,'normal'); lab(ax,(7.5,11.2),'12',0,0,10,'normal')
f.savefig(OUT+'c10_16_t4.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(f)
print('ok')
