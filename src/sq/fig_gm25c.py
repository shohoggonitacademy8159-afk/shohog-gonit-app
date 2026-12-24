# দিনাজপুর ও সিলেট ২০২৫: ১০ ও ১১ নং প্রশ্নের লেখচিত্র
from fig_gm25 import graph
m='X: class mid-value (marks)'; u='X: upper class limit'; f='Y: frequency'; c='Y: cumulative frequency'
graph('dn25_10g',[35,40,45,50,55,60,65,70],[0,6,14,26,42,49,55,60],u,c,range(35,71,5),range(0,71,10),xlim=(33.5,71.5),ylim=(0,66))
graph('dn25_11g',[42,47,52,57,62,67,72,77],[0,6,8,16,20,13,7,0],m,f,range(42,78,5),range(0,25,4),xlim=(39,80),ylim=(0,24))
graph('sy25_10g',[25.5,35.5,45.5,55.5,65.5,75.5,85.5],[0,5,7,9,14,7,0],m,f,[25.5,35.5,45.5,55.5,65.5,75.5,85.5],range(0,17,2),xlim=(20,91),ylim=(0,16))
graph('sy25_11g',[35,40,45,50,55,60,65],[0,3,7,19,25,28,30],u,c,range(35,66,5),range(0,36,5),xlim=(33.5,66.5),ylim=(0,34))
# সাধারণ গণিত ১৭ অধ্যায়ের b3, b5, b9
from fig_c10_7c import plt, OUT
def hist(name,edges,ys,xlab,yt,ymax):
    f_,ax=plt.subplots(figsize=(5.2,3.8),dpi=160); w=edges[1]-edges[0]
    ax.set_xlim(edges[0]-w,edges[-1]+w/2); ax.set_ylim(0,ymax); ax.set_xticks(edges); ax.set_yticks(yt)
    ax.set_axisbelow(True); ax.grid(True,which='major',color='#999',lw=.6); ax.minorticks_on(); ax.grid(True,which='minor',color='#ddd',lw=.4)
    ax.bar(edges[:-1],ys,width=w,align='edge',facecolor='#e8e8e8',edgecolor='k',lw=1.6)
    for x,y in zip(edges,ys): ax.annotate(str(y),(x+w/2,y),textcoords='offset points',xytext=(0,3),ha='center',fontsize=8)
    ax.tick_params(labelsize=8); ax.set_xlabel(xlab,fontsize=9); ax.set_ylabel(f,fontsize=9)
    for s in ('top','right'): ax.spines[s].set_visible(False)
    f_.savefig(OUT+name+'.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); plt.close(f_)
hist('c10_17_b3g',[30.5+10*i for i in range(7)],[6,10,15,12,5,2],'X: class boundary (marks)',range(0,19,3),18)
hist('c10_17_b9g',[145.5+5*i for i in range(6)],[5,8,10,5,2],'X: class boundary (cm)',range(0,13,2),12)
graph('c10_17_b5g',[-4.5,5.5,15.5,25.5,35.5,45.5,55.5,65.5],[0,5,9,14,11,8,3,0],'X: class mid-value (hundred Tk)',f,[-4.5,5.5,15.5,25.5,35.5,45.5,55.5,65.5],range(0,17,2),xlim=(-10,71),ylim=(0,16))
