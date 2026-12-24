# উচ্চতর গণিত ১৪ অধ্যায়: Probability tree
from fig_c10_7c import plt, OUT
def tree(name,lv,prob=True,dx=2.0,dy=.42,joint=None,g=.62,og=1.0,at=.6):
    """lv: ধাপভিত্তিক তালিকা, প্রতিটি [(label, prob)] অথবা dict{আগের label: [...]}"""
    leaves=[]
    def go(path,ps,d):
        if d==len(lv): leaves.append((path,ps)); return [len(leaves)-1]
        L=lv[d][path[-1]] if isinstance(lv[d],dict) else lv[d]
        r=[]
        for a,p in L: r+=go(path+[a],ps+[p],d+1)
        return r
    go([],[],0); N=len(leaves); pos={}
    for i,(pa,_) in enumerate(leaves):
        for d in range(len(pa)+1): pos.setdefault(tuple(pa[:d]),[]).append(-i*dy)
    pos={k:sum(v)/len(v) for k,v in pos.items()}
    D=len(lv); fig,ax=plt.subplots(figsize=(.68*(D*dx+og+1.6),max(1.9,N*.36+.5)),dpi=170); ax.axis('off')
    ax.plot(0,pos[()],'ko',ms=4)
    done=set()
    for pa,ps in leaves:
        for d in range(1,D+1):
            k=tuple(pa[:d])
            if k in done: continue
            done.add(k); x0=(d-1)*dx+(.0 if d==1 else g); x1=d*dx-.12; y0,y1=pos[k[:-1]],pos[k]
            ax.plot([x0,x1],[y0,y1],'k-',lw=1)
            if prob: ax.text(x0+(x1-x0)*at,y0+(y1-y0)*at,ps[d-1],fontsize=7.5,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=.8))
            ax.text(d*dx-.05,y1,pa[d-1],fontsize=9,va='center',ha='left')
    top=pos[()] if N<2 else max(pos.values())
    ax.text(D*dx+og,top+dy*1.1,'Outcome',fontsize=8,va='center')
    for i,(pa,ps) in enumerate(leaves):
        s=(''.join(pa) if all(len(a)==1 for a in pa) else ', '.join(pa))+(f' : {joint[i]}' if joint else '')
        ax.text(D*dx+og,-i*dy,s,fontsize=8.5,va='center')
    ax.set_xlim(-.15,D*dx+og+(3.2 if joint else 1.3)); ax.set_ylim(-(N-.3)*dy,top+dy*1.8)
    fig.savefig(OUT+name+'.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(fig)
h=[('H','1/2'),('T','1/2')]
tree('c10h_14_b3',[h]*3); tree('c10h_14_b6',[h]*4,prob=False); tree('c10h_14_b18',[h]*2)
tree('c10h_14_b9',[[('L','1/2'),('C','1/2')]]*3)
tree('c10h_14_b5',[h,[(str(i),'1/6') for i in range(1,7)]],at=.75)
tree('c10h_14_b8',[[('R','2/5'),('W','3/5')]]*2,joint=['4/25','6/25','6/25','9/25'])
tree('c10h_14_b25',[[('R','3/5'),('W','2/5')]]*2,joint=['9/25','6/25','6/25','4/25'])
W=dict(dx=2.9,dy=.6,g=1.2,og=1.5)
tree('c10h_14_b17',[[('Train','4/7'),('No train','3/7')],[('Bus','2/5'),('No bus','3/5')]],joint=['8/35','12/35','6/35','9/35'],**W)
tree('c10h_14_b24',[[('Bus','3/4'),('No bus','1/4')],[('Train','2/3'),('No train','1/3')]],joint=['1/2','1/4','1/6','1/12'],**W)
tree('c10h_14_b21',[[('Train','2/5'),('Bus','1/3'),('Plane','4/15')],[('Bus','3/5'),('Car','2/5')]],joint=['6/25','4/25','1/5','2/15','4/25','8/75'],**W)
tree('c10h_14_b28',[[('A','1/2'),('B','1/2')],{'A':[('R','3/5'),('W','2/5')],'B':[('R','1/3'),('W','2/3')]}],joint=['3/10','1/5','1/6','1/3'],**W)
