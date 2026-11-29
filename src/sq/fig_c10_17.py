# পাঠ্যবই অনুশীলনী ১৭, প্রশ্ন ৮ এর আয়তলেখ ও গণসংখ্যা বহুভুজ
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,ax=plt.subplots(figsize=(3.2,3.2),dpi=110)
lo=[30,40,50,60,70]; fr=[3,6,11,8,2]; sh=['#ddd','#999','#ddd','#999','#ddd']
for a,k,c in zip(lo,fr,sh): ax.bar(a+5,k,width=10,color=c,edgecolor='k',lw=.8)
xs=[25]+[a+5 for a in lo]+[85]; ys=[0]+fr+[0]
ax.plot(xs,ys,'k-',lw=1.1); ax.plot(xs[1:-1],ys[1:-1],'ko',ms=3)
ax.set_xlim(20,100); ax.set_ylim(0,12); ax.set_xticks(range(30,101,10)); ax.set_yticks(range(0,12))
ax.grid(True,lw=.4,color='#888'); ax.set_axisbelow(True); ax.tick_params(labelsize=8)
ax.set_xlabel('X',fontsize=9,loc='right'); ax.set_ylabel('Y',fontsize=9,loc='top',rotation=0)
for s in ('top','right'): ax.spines[s].set_visible(False)
f.savefig('/home/claude/sohog-ganit-app/www/qimg/c10_17_t4.png',bbox_inches='tight',pad_inches=.05,facecolor='white'); print('ok')
