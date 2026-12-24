/* ===== ডেইলি ১ মিনিট চ্যালেঞ্জ (গণিত) =====
   • প্রতিদিন শ্রেণিভেদে ৪টি টেকনিকনির্ভর প্রশ্ন, সময় ৬০ সেকেন্ড। প্রশ্ন ব্যাংক থেকে নয় — তারিখ+শ্রেণি থেকে তৈরি হয়,
     তাই একই দিনে একই শ্রেণির সবাই একই প্রশ্ন পায়, ইন্টারনেট লাগে না, পরদিন নতুন সেট।
   • দিনের প্রথমবারের স্কোর গোনা হয় (S.mc[তারিখ]='শ্রেণি|স্কোর|সেকেন্ড'); পরে যত খুশি অনুশীলন।
   • নতুন বিষয় যোগ: MC_G-তে নতুন ধরন লিখে mcPlan-এ বসালেই হবে। যাচাই: node src/test_daily.js */
/*MC-CORE-START*/
const MC_LV=[['p5','৫ম শ্রেণি'],['c6','৬ষ্ঠ শ্রেণি'],['c7','৭ম শ্রেণি'],['c8','৮ম শ্রেণি'],['ssc','৯ম–১০ম (SSC)'],['hsc','১১শ–১২শ (HSC)']];
const MC_N=4, MC_SEC=60;
function mcRng(str){ let h=2166136261; for(const c of str){ h^=c.charCodeAt(0); h=Math.imul(h,16777619); } let a=h>>>0;
  const f=()=>{ a=(a+0x6D2B79F5)|0; let t=Math.imul(a^(a>>>15),1|a); t=(t+Math.imul(t^(t>>>7),61|t))^t; return ((t^(t>>>14))>>>0)/4294967296; };
  const r={f,i:(x,y)=>x+Math.floor(f()*(y-x+1)),p:L=>L[Math.floor(f()*L.length)],s:L=>{ L=L.slice(); for(let i=L.length-1;i>0;i--){ const j=Math.floor(f()*(i+1)); [L[i],L[j]]=[L[j],L[i]]; } return L; }};
  for(let i=0;i<5;i++) f(); return r; }
const mcBn=s=>String(s).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]).replace(/-(?=[০-৯])/g,'−');
const mcEn=s=>String(s).replace(/-(?=\d)/g,'−');
const mcFr=(a,b)=>`<span class="mcf"><i>${a}</i><i>${b}</i></span>`;
const mcV=s=>`<em>${s}</em>`;
const mcG=(a,b)=>b?mcG(b,a%b):a;
/* প্রতিটি ধরনে [সর্বনিম্ন শ্রেণি-স্তর, সর্বোচ্চ স্তর, r=>({q,a,w,e,c,l,u,html})]
   a=উত্তর (সংখ্যা), w=সম্ভাব্য ভুল, e=টেকনিক, c=যাচাইয়ের জন্য হিসাব, l=1 হলে ইংরেজি অঙ্ক (বীজগণিত), u=একক, fr=[লব,হর] ভগ্নাংশ উত্তর */
const MC_G={
 mul:['গুণের কৌশল',[
  [0,2,r=>{ const x=r.i(1,8),y=r.i(1,9-x),n=x*10+y,a=n*11; return {q:`${n} × 11 = কত?`,a,c:`${n}*11`,w:[a+10,a-10,a+11],e:`${n}-এর দুই অঙ্কের মাঝে তাদের যোগফল বসাও: ${x} + ${y} = ${x+y}, তাই ${x}|${x+y}|${y} = ${a}`}; }],
  [1,4,r=>{ const x=r.i(3,9),y=r.i(10-x,9),n=x*10+y,a=n*11,s=x+y; return {q:`${n} × 11 = কত?`,a,c:`${n}*11`,w:[a-100,a+10,a-10],e:`মাঝে বসবে ${x} + ${y} = ${s}; ${s%10} বসাও, হাতের 1 যোগ করো ${x}-এর সাথে → ${a}`}; }],
  [0,1,r=>{ const h=r.i(12,49),n=2*h; return {q:`${n} × 5 = কত?`,a:n*5,c:`${n}*5`,w:[n*5+10,n*5-10,n*5+20],e:`×5 মানে অর্ধেক করে ×10: ${n} ÷ 2 = ${h}, ${h} × 10 = ${n*5}`}; }],
  [0,3,r=>{ const k=r.i(4,24),n=4*k; return {q:`${n} × 25 = কত?`,a:n*25,c:`${n}*25`,w:[n*25+100,n*25-100,n*25+50],e:`×25 মানে ÷4 করে ×100: ${n} ÷ 4 = ${k}, তাই ${k*100}`}; }],
  [0,2,r=>{ const n=r.i(23,89); return {q:`${n} × 9 = কত?`,a:n*9,c:`${n}*9`,w:[n*9+10,n*9-10,n*9+9],e:`×9 মানে ×10 করে একবার বাদ: ${n*10} − ${n} = ${n*9}`}; }],
  [1,4,r=>{ const n=r.i(23,98); return {q:`${n} × 99 = কত?`,a:n*99,c:`${n}*99`,w:[n*99+10,n*99-100,n*99+100],e:`×99 মানে ×100 করে একবার বাদ: ${n*100} − ${n} = ${n*99}`}; }],
  [1,3,r=>{ const n=2*r.i(7,32); return {q:`${n} × 15 = কত?`,a:n*15,c:`${n}*15`,w:[n*15+10,n*15-30,n*15+30],e:`×15 মানে ×10-এর সাথে তার অর্ধেক: ${n*10} + ${n*5} = ${n*15}`}; }],
  [1,5,r=>{ const t=r.i(2,11),n=t*10+5; return {q:`${n}² = কত?`,a:n*n,c:`${n}*${n}`,w:[t*t*100+25,n*n+100,n*n-100],e:`শেষে ৫ থাকলে: ${t} × ${t+1} = ${t*(t+1)}, তার পাশে 25 বসাও → ${n*n}`}; }],
  [2,5,r=>{ const t=r.i(2,9),x=r.p([1,2,3,4,6,7,8,9]),m=t*10+x,n=t*10+10-x; return {q:`${m} × ${n} = কত?`,a:m*n,c:`${m}*${n}`,w:[m*n+100,m*n-100,m*n+10],e:`দশকের অঙ্ক এক, এককের যোগফল 10: ${t} × ${t+1} = ${t*(t+1)}, আর ${x} × ${10-x} = ${x*(10-x)}; পাশাপাশি বসাও → ${m*n}`}; }],
  [3,5,r=>{ const x=r.i(2,9),y=r.i(2,9),m=100-x,n=100-y; return {q:`${m} × ${n} = কত?`,a:m*n,c:`${m}*${n}`,w:[m*n+100,m*n-100,m*n+10],e:`100 থেকে কম ${x} ও ${y}: 100 − (${x} + ${y}) = ${100-x-y}, আর ${x} × ${y} = ${x*y}; তাই ${100-x-y}|${String(x*y).padStart(2,'0')} = ${m*n}`}; }],
  [4,5,r=>{ const x=r.i(2,9),y=r.i(2,9),m=100+x,n=100+y; return {q:`${m} × ${n} = কত?`,a:m*n,c:`${m}*${n}`,w:[m*n+100,m*n-100,m*n+10],e:`100-এর বেশি ${x} ও ${y}: 100 + (${x} + ${y}) = ${100+x+y}, আর ${x} × ${y} = ${x*y}; তাই ${100+x+y}|${String(x*y).padStart(2,'0')} = ${m*n}`}; }],
  [2,4,r=>{ const k=r.i(3,24),n=8*k; return {q:`${n} × 125 = কত?`,a:n*125,c:`${n}*125`,w:[n*125+1000,n*125-1000,n*125+500],e:`×125 মানে ÷8 করে ×1000: ${n} ÷ 8 = ${k}, তাই ${k*1000}`}; }],
  [3,5,r=>{ const d=r.i(1,9),b=r.p([50,60,70,80,90,100]),m=b+d,n=b-d; return {q:`${m} × ${n} = কত?`,a:m*n,c:`${m}*${n}`,w:[m*n+10,b*b+d*d,m*n-10],e:`(a + b)(a − b) = a² − b²: ${b}² − ${d}² = ${b*b} − ${d*d} = ${m*n}`}; }]
 ]],
 div:['ভাগের কৌশল',[
  [0,2,r=>{ const a=r.i(14,99),n=a*5; return {q:`${n} ÷ 5 = কত?`,a,c:`${n}/5`,w:[a+2,a-2,a+10],e:`÷5 মানে দ্বিগুণ করে ÷10: ${n} × 2 = ${n*2}, তাই ${a}`}; }],
  [0,3,r=>{ const a=r.i(6,48),n=a*25; return {q:`${n} ÷ 25 = কত?`,a,c:`${n}/25`,w:[a+4,a-4,a+2],e:`÷25 মানে ×4 করে ÷100: ${n} × 4 = ${n*4}, তাই ${a}`}; }],
  [0,1,r=>{ const a=r.i(23,99),n=a*4; return {q:`${n} ÷ 4 = কত?`,a,c:`${n}/4`,w:[a+1,a-1,a+10],e:`÷4 মানে দুইবার অর্ধেক: ${n} → ${n/2} → ${a}`}; }],
  [0,3,r=>{ let n; do{ n=r.i(123,2999); }while(n%9===0); const s=[...String(n)].reduce((x,d)=>x+(+d),0); return {q:`${n} কে 9 দিয়ে ভাগ করলে ভাগশেষ কত?`,a:n%9,c:`${n}%9`,w:[(n%9+1)%9||9-3,(n%9+2)%9||9-4],mx:8,e:`অঙ্কগুলোর যোগফলই যথেষ্ট: ${[...String(n)].join(' + ')} = ${s}; ${s}-কে 9 দিয়ে ভাগ করলে ভাগশেষ ${n%9}`}; }],
  [1,4,r=>{ let n; do{ n=r.i(1234,9999); }while(n%4===0); return {q:`${n} কে 4 দিয়ে ভাগ করলে ভাগশেষ কত?`,a:n%4,c:`${n}%4`,w:[0,1,2,3],mx:3,e:`শুধু শেষ দুই অঙ্ক দেখো: ${n%100<10?'0'+n%100:n%100} − ${n%100-n%4} = ${n%4}`}; }],
  [1,3,r=>{ const n=r.i(17,96); return {q:`${n} ÷ 0.5 = কত?`,a:2*n,c:`${n}/0.5`,w:[n%2?n-1:n/2,2*n+10,2*n+5],e:`0.5 মানে অর্ধেক; অর্ধেক দিয়ে ভাগ = 2 দিয়ে গুণ: ${n} × 2 = ${2*n}`}; }],
  [2,5,r=>{ const n=r.i(12,75); return {q:`${n} ÷ 0.25 = কত?`,a:4*n,c:`${n}/0.25`,w:[2*n,4*n+10,4*n-4],e:`0.25 = চার ভাগের এক ভাগ, তাই 4 দিয়ে গুণ: ${n} × 4 = ${4*n}`}; }],
  [1,5,r=>{ let n; do{ n=r.i(1234,8999); }while(n%9===0); const s=[...String(n)].reduce((x,d)=>x+(+d),0),a=9-n%9; return {q:`${n}-এর সাথে সবচেয়ে ছোট কত যোগ করলে 9 দিয়ে নিঃশেষে ভাগ যাবে?`,a,c:`(9-${n}%9)`,w:[n%9,a+1,a-1],mx:9,mn:1,e:`অঙ্কের যোগফল ${s}; পরের 9-এর গুণিতক ${s+a}, তাই ${a} যোগ করতে হবে`}; }],
  [2,5,r=>{ const a=r.i(6,48),n=a*125; return {q:`${n} ÷ 125 = কত?`,a,c:`${n}/125`,w:[a+8,a-2,a+2],e:`÷125 মানে ×8 করে ÷1000: ${n} × 8 = ${n*8}, তাই ${a}`}; }],
  [3,5,r=>{ const a=2*r.i(8,36),n=a*15; return {q:`${n} ÷ 15 = কত?`,a,c:`${n}/15`,w:[a+2,a-2,a+10],e:`দুটোকেই দ্বিগুণ করো: ${n*2} ÷ 30 = ${n*2/10} ÷ 3 = ${a}`}; }]
 ]],
 simp:['ছোট সরল',[
  [0,1,r=>{ const x=r.i(6,30),y=r.i(3,9),z=r.i(4,12); return {q:`${x} + ${y} × ${z} = কত?`,a:x+y*z,c:`${x}+${y}*${z}`,w:[(x+y)*z,x+y*z+z,x+y+z],e:`আগে গুণ, পরে যোগ: ${y} × ${z} = ${y*z}, তারপর ${x} + ${y*z} = ${x+y*z}`}; }],
  [0,3,r=>{ const k=r.i(7,48),t=r.p([10,100]),x=t===10?r.i(2,8):r.i(21,79); return {q:`${k} × ${x} + ${k} × ${t-x} = কত?`,a:k*t,c:`${k}*${x}+${k}*${t-x}`,w:[k*t+t,k*t-t,k*t*2],e:`${k} কমন নাও: ${k} × (${x} + ${t-x}) = ${k} × ${t} = ${k*t}`}; }],
  [1,4,r=>{ const k=r.i(7,48),t=r.p([10,100]),y=r.i(3,28); return {q:`${k} × ${t+y} − ${k} × ${y} = কত?`,a:k*t,c:`${k}*${t+y}-${k}*${y}`,w:[k*t+t,k*t-t,k*(t+y)],e:`${k} কমন নাও: ${k} × (${t+y} − ${y}) = ${k} × ${t} = ${k*t}`}; }],
  [0,2,r=>{ const z=r.i(3,9),k=r.i(3,9),x=r.i(k+6,60),y=z*k; return {q:`${x} − ${y} ÷ ${z} = কত?`,a:x-k,c:`${x}-${y}/${z}`,w:[x-k-1,x-k+2,Math.abs(x-y)],e:`আগে ভাগ: ${y} ÷ ${z} = ${k}, তারপর ${x} − ${k} = ${x-k}`}; }],
  [0,3,r=>{ const y=r.i(12,30),z=r.i(3,y-3),x=r.i(y+z+5,99); return {q:`${x} − (${y} − ${z}) = কত?`,a:x-y+z,c:`${x}-(${y}-${z})`,w:[x-y-z,x-y,x+y-z],e:`বন্ধনীর আগে বিয়োগ থাকলে ভেতরের চিহ্ন বদলায়: ${x} − ${y} + ${z} = ${x-y+z}`}; }],
  [0,3,r=>{ const [p,q]=r.p([[2,3],[2,5],[2,7],[3,4],[3,5],[4,5],[3,7],[5,6],[3,8],[4,7],[5,7],[5,8]]); return {q:`${mcFr(1,p)} + ${mcFr(1,q)} = কত?`,fr:[p+q,p*q],c:`1/${p}+1/${q}`,wf:[[2,p+q],[1,p*q],[1,p+q]],e:`লব 1 হলে: উপরে হরের যোগফল, নিচে হরের গুণফল: ${mcFr(`${p} + ${q}`,`${p} × ${q}`)} = ${mcFr(p+q,p*q)}`}; }],
  [1,4,r=>{ const [p,q]=r.p([[2,3],[2,5],[2,7],[3,4],[3,5],[4,5],[3,7],[5,6],[5,7],[4,7]]); return {q:`${mcFr(1,p)} − ${mcFr(1,q)} = কত?`,fr:[q-p,p*q],c:`1/${p}-1/${q}`,wf:[[1,p*q+1],[q-p,p+q],[q+p,p*q]],e:`লব 1 হলে: উপরে হরের বিয়োগফল, নিচে হরের গুণফল: ${mcFr(`${q} − ${p}`,`${p} × ${q}`)} = ${mcFr(q-p,p*q)}`}; }],
  [2,5,r=>{ const h=r.p([50,100,30,40]),d=r.i(1,9),x=h+d,y=h-d; return {q:`${x}² − ${y}² = কত?`,a:x*x-y*y,c:`${x}*${x}-${y}*${y}`,w:[4*d*d,2*h*d,x*x-y*y+100],e:`a² − b² = (a + b)(a − b): ${x+y} × ${x-y} = ${x*x-y*y}`}; }],
  [2,4,r=>{ const x=r.i(3,12),y=r.i(3,12); return {q:`√(${x*x} × ${y*y}) = কত?`,a:x*y,c:`Math.sqrt(${x*x}*${y*y})`,w:[x+y,x*y+x,x*x+y],e:`আলাদা করে বর্গমূল নাও: ${x} × ${y} = ${x*y}`}; }],
  [2,4,r=>{ const x=r.i(3,20),y=r.i(2,9),z=r.i(2,9); return {q:`${x} − (−${y}) × ${z} = কত?`,a:x+y*z,c:`${x}-(-${y})*${z}`,w:[x-y*z,(x+y)*z,x+y-z],e:`আগে গুণ, আর বিয়োগের পর ঋণাত্মক হলে যোগ হয়: ${x} + ${y*z} = ${x+y*z}`}; }],
  [3,5,r=>{ const n=r.i(2,4),k=r.i(1,2),two=r.f()<.5; const p=two?n+k:n,q=two?n:n+k,a=2**p*5**q,S='⁰¹²³⁴⁵⁶'; return {l:1,q:`2${S[p]} × 5${S[q]} = কত?`,a,c:`2**${p}*5**${q}`,w:[a*10,10**n,a*2],e:`জোড়া বানাও 2 × 5 = 10: 10${S[n]} × ${two?2**k:5**k} = ${a}`}; }]
 ]],
 unit:['ঐকিক নিয়ম',[
  [0,2,r=>{ const p=r.i(6,18),n=r.i(4,9); let m; do{ m=r.i(2,12); }while(m===n); const [x]=r.p([['কলমের'],['খাতার'],['ডিমের'],['কমলার']]); return {q:`${n}টি ${x} দাম ${n*p} টাকা হলে ${m}টির দাম কত?`,a:m*p,u:' টাকা',c:`${n*p}/${n}*${m}`,w:[m*p+p,m*p-p,m*p+10],e:`একটির দাম ${n*p} ÷ ${n} = ${p} টাকা; ${m}টির ${p} × ${m} = ${m*p} টাকা`}; }],
  [0,3,r=>{ const n=r.i(3,8),k=r.i(2,5),c=r.i(11,48)*(r.f()<.5?1:5); return {q:`${n} কেজির দাম ${c} টাকা হলে ${n*k} কেজির দাম কত?`,a:c*k,u:' টাকা',c:`${c}/${n}*${n*k}`,w:[c*k+c,c*k+10,c+n*k],e:`একটির দাম লাগবে না: ${n*k} কেজি হলো ${n} কেজির ${k} গুণ, তাই ${c} × ${k} = ${c*k} টাকা`}; }],
  [1,4,r=>{ let x,d,y; do{ x=r.i(4,15); d=r.i(4,15); y=r.i(3,24); }while((x*d)%y||y===x||x*d/y<2||x*d/y>30||y===d); const a=x*d/y; return {q:`${x} জন একটি কাজ ${d} দিনে করে। ${y} জন তা কত দিনে করবে?`,a,u:' দিনে',c:`${x}*${d}/${y}`,w:[a+2,a-1,d+Math.abs(x-y)],e:`লোক × দিন সমান থাকে: ${x} × ${d} = ${x*d}; ${x*d} ÷ ${y} = ${a} দিন`}; }],
  [1,4,r=>{ const t=r.p([10,12,15,20,30]),d=r.i(4,18),k=60/t; return {q:`${t} মিনিটে ${d} কিমি গেলে ঘণ্টায় কত কিমি যাবে?`,a:d*k,u:' কিমি',c:`${d}*60/${t}`,w:[d*k+d,d*t,d*k+10],e:`১ ঘণ্টায় ${t} মিনিট আছে ${k} বার, তাই ${d} × ${k} = ${d*k} কিমি`}; }],
  [3,5,r=>{ const [x,y]=r.p([[3,6],[4,12],[6,12],[10,15],[20,30],[5,20],[8,24],[15,30],[12,24],[10,40],[9,18],[18,36],[12,36],[14,35],[21,28],[30,60]]),a=x*y/(x+y); return {q:`ক একটি কাজ ${x} দিনে, খ ${y} দিনে করে। দুজনে একসাথে কত দিনে করবে?`,a,u:' দিনে',c:`1/(1/${x}+1/${y})`,w:[(x+y)/2,a+1,a+2,y-x],e:`সরাসরি: গুণফল ÷ যোগফল = (${x} × ${y}) ÷ (${x} + ${y}) = ${x*y} ÷ ${x+y} = ${a} দিন`}; }],
  [2,5,r=>{ let x,d,y; do{ x=r.i(3,12)*10; d=r.i(6,30); y=r.i(1,8)*5; }while(y>=x||(x*d)%(x-y)||x*d/(x-y)>90); const a=x*d/(x-y); return {q:`${x} জনের ${d} দিনের খাবার আছে। ${y} জন চলে গেলে বাকিদের কত দিন চলবে?`,a,u:' দিন',c:`${x}*${d}/${x-y}`,w:[d+y,a+2,a-2,d-1],e:`মোট খাবার ${x} × ${d} = ${x*d} জন-দিন; বাকি ${x-y} জন, তাই ${x*d} ÷ ${x-y} = ${a} দিন`}; }]
 ]],
 pct:['শতকরা কৌশল',[
  [0,2,r=>{ const [p,k]=r.p([[50,2],[25,4],[20,5],[10,10]]),m=r.i(7,60),n=m*k; return {q:`${n}-এর ${p}% = কত?`,a:m,c:`${n}*${p}/100`,w:[m+5,m*2,m-2],e:`${p}% মানে ${k} ভাগের এক ভাগ: ${n} ÷ ${k} = ${m}`}; }],
  [1,4,r=>{ const [b,k]=r.p([[25,4],[50,2],[20,5]]),m=r.i(2,19),n=m*k; return {q:`${b}-এর ${n}% = কত?`,a:m,c:`${b}*${n}/100`,w:[m+2,m-1,m*2,m+5],e:`উল্টে নাও: ${b}-এর ${n}% = ${n}-এর ${b}% = ${n} ÷ ${k} = ${m}`}; }],
  [2,4,r=>{ const [p,k]=r.p([[20,5],[25,4],[10,10],[50,2],[5,20]]),m=r.i(6,24); return {q:`একটি সংখ্যার ${p}% হলো ${m}। সংখ্যাটি কত?`,a:m*k,c:`${m}*100/${p}`,w:[m*k+10,m*(k-1),m+p],e:`${p}% মানে ${k} ভাগের এক ভাগ, তাই পুরোটা ${m} × ${k} = ${m*k}`}; }],
  [1,4,r=>{ const c=r.i(2,18)*20,p=r.p([10,20,25,5,30]),g=c*p/100; if(g%1) return null; return {q:`${c} টাকায় কেনা জিনিসে ${p}% লাভ করলে বিক্রয়মূল্য কত?`,a:c+g,u:' টাকা',c:`${c}*(1+${p}/100)`,w:[c+p,c-g,c+2*g],e:`${c}-এর ${p}% = ${g}; তাই ${c} + ${g} = ${c+g} টাকা`}; }],
  [3,5,r=>{ const p=r.p([10,20,30,40,50]); return {q:`দাম ${p}% বেড়ে পরে ${p}% কমলে মোট শতকরা কত কমে?`,a:p*p/100,u:'%',c:`100-(100*(1+${p}/100)*(1-${p}/100))`,w:[0,p,p/10,2*p/10],e:`একই হারে বাড়া-কমায় সবসময় কমে (হার)² ÷ 100: ${p} × ${p} ÷ 100 = ${p*p/100}%`}; }],
  [2,4,r=>{ const P=r.i(3,20)*100,R=r.i(4,12),n=r.i(2,5),I=P*R*n/100; return {q:`${R}% সরল মুনাফায় ${P} টাকার ${n} বছরের মুনাফা কত?`,a:I,u:' টাকা',c:`${P}*${R}*${n}/100`,w:[I+P/10,P*R/100,I+R],e:`মোট হার ${R} × ${n} = ${R*n}%; ${P}-এর ${R*n}% = ${P/100} × ${R*n} = ${I} টাকা`}; }]
 ]],
 eq:['ছোট সমীকরণ',[
  [0,0,r=>{ const a=r.i(12,75),y=r.i(8,45); return {q:`□ + ${y} = ${a+y}, □ = কত?`,a,c:`${a+y}-${y}`,w:[a+2*y,a+10,a-1],e:`যোগের উল্টো বিয়োগ: ${a+y} − ${y} = ${a}`}; }],
  [0,0,r=>{ const a=r.i(6,19),y=r.i(3,9); return {q:`□ × ${y} = ${a*y}, □ = কত?`,a,c:`${a*y}/${y}`,w:[a+1,a-1,a+y],e:`গুণের উল্টো ভাগ: ${a*y} ÷ ${y} = ${a}`}; }],
  [0,1,r=>{ const a=r.i(12,48),y=r.i(9,40); return {q:`${a+y} − □ = ${y}, □ = কত?`,a,c:`${a+y}-${y}`,w:[a+2*y,a+2,a-2],e:`যা বাদ গেছে = ${a+y} − ${y} = ${a}`}; }],
  [0,1,r=>{ const a=r.i(4,15),y=r.i(3,9); return {q:`□ ÷ ${y} = ${a}, □ = কত?`,a:a*y,c:`${a}*${y}`,w:[a+y,a*y+y,a*y-y],e:`ভাগের উল্টো গুণ: ${a} × ${y} = ${a*y}`}; }],
  [0,0,r=>{ const a=r.i(4,15),y=r.i(2,6),z=r.i(3,15); return {q:`□ × ${y} + ${z} = ${a*y+z}, □ = কত?`,a,c:`(${a*y+z}-${z})/${y}`,w:[a+1,a+2,a-1],e:`উল্টো দিক থেকে চলো: ${a*y+z} − ${z} = ${a*y}, ${a*y} ÷ ${y} = ${a}`}; }],
  [1,3,r=>{ const x=r.i(3,15),m=r.i(2,9),b=r.i(2,20); return {l:1,q:`${mcV(m+'x')} + ${b} = ${m*x+b} হলে ${mcV('x')} = কত?`,a:x,c:`(${m*x+b}-${b})/${m}`,w:[x+1,x-1,x+2],e:`${b} ডানে নিয়ে বিয়োগ: ${m*x}; তারপর ${m} দিয়ে ভাগ → ${x}`}; }],
  [1,3,r=>{ const x=r.i(5,20),m=r.i(2,9),b=r.i(2,Math.min(20,m*x-1)); return {l:1,q:`${mcV(m+'x')} − ${b} = ${m*x-b} হলে ${mcV('x')} = কত?`,a:x,c:`(${m*x-b}+${b})/${m}`,w:[x+1,x-1,x-2],e:`${b} ডানে নিয়ে যোগ: ${m*x}; তারপর ${m} দিয়ে ভাগ → ${x}`}; }],
  [1,4,r=>{ const m=r.i(2,8),k=r.i(3,12),b=r.i(2,9); return {l:1,q:`${mcFr(mcV('x'),m)} + ${b} = ${k+b} হলে ${mcV('x')} = কত?`,a:m*k,c:`(${k+b}-${b})*${m}`,w:[k,m*(k+b),m*k+m],e:`${k+b} − ${b} = ${k}; এবার ${m} দিয়ে গুণ → ${m*k}`}; }],
  [2,4,r=>{ const m=r.i(2,9),b=r.i(2,9),x=r.i(b+2,16); return {l:1,q:`${m}(${mcV('x')} − ${b}) = ${m*(x-b)} হলে ${mcV('x')} = কত?`,a:x,c:`${m*(x-b)}/${m}+${b}`,w:[x-b,x+1,x+2],e:`বন্ধনী না ভেঙে আগে ভাগ: ${mcV('x')} − ${b} = ${x-b}, তাই ${x}`}; }],
  [2,4,r=>{ const x=r.i(2,12),n=r.i(2,5),m=n+r.i(2,5),b=r.i(1,12),d=(m-n)*x+b; return {l:1,q:`${mcV(m+'x')} + ${b} = ${mcV(n+'x')} + ${d} হলে ${mcV('x')} = কত?`,a:x,c:`(${d}-${b})/(${m}-${n})`,w:[x+1,x+2,x-1],e:`${mcV('x')} একপাশে, সংখ্যা অন্যপাশে: ${mcV((m-n)+'x')} = ${d-b}, তাই ${x}`}; }],
  [3,5,r=>{ const [p,q]=r.p([[2,3],[3,6],[2,6],[4,12],[3,4],[2,4],[3,12],[4,6]]),L=p*q/mcG(p,q),k=r.i(1,5),x=L*k,s=x/p+x/q; return {l:1,q:`${mcFr(mcV('x'),p)} + ${mcFr(mcV('x'),q)} = ${s} হলে ${mcV('x')} = কত?`,a:x,c:`${s}/(1/${p}+1/${q})`,w:[x+L,s*(p+q),x+p,x-p],e:`ল.সা.গু. ${L} দিয়ে গুণ করো: ${mcV((L/p+L/q)+'x')} = ${s*L}, তাই ${x}`}; }],
  [3,5,r=>{ const x=r.i(6,30),y=r.i(2,x-2); return {l:1,q:`${mcV('x')} + ${mcV('y')} = ${x+y} ও ${mcV('x')} − ${mcV('y')} = ${x-y} হলে ${mcV('x')} = কত?`,a:x,c:`(${x+y}+${x-y})/2`,w:[y,x+1,x-1],e:`দুটো যোগ করে অর্ধেক: (${x+y} + ${x-y}) ÷ 2 = ${x}`}; }],
  [3,5,r=>{ const x=r.i(4,20),y=r.i(2,x-1); return {l:1,q:`${mcV('x')} + ${mcV('y')} = ${x+y} ও ${mcV('x')} − ${mcV('y')} = ${x-y} হলে ${mcV('y')} = কত?`,a:y,c:`(${x+y}-${x-y})/2`,w:[x,y+1,y-1],e:`দুটো বিয়োগ করে অর্ধেক: (${x+y} − ${x-y}) ÷ 2 = ${y}`}; }],
  [4,5,r=>{ const [b,m]=r.p([[2,5],[2,6],[2,7],[3,3],[3,4],[5,3],[2,8],[3,5]]),k=r.i(1,3); return {l:1,q:`${b}<sup>${mcV('x')} − ${k}</sup> = ${b**m} হলে ${mcV('x')} = কত?`,a:m+k,c:`Math.round(Math.log(${b**m})/Math.log(${b}))+${k}`,w:[m,m-k,m+k+1],e:`ভিত্তি মেলাও: ${b**m} = ${b}<sup>${m}</sup>; তাই ${mcV('x')} − ${k} = ${m}, ${mcV('x')} = ${m+k}`}; }],
  [4,5,r=>{ const k=r.i(3,11),b=r.i(1,20); return {l:1,q:`√(${mcV('x')} + ${b}) = ${k} হলে ${mcV('x')} = কত?`,a:k*k-b,c:`${k}*${k}-${b}`,w:[k-b>0?k-b:k*k,k*k+b,k*k-b+2],e:`দুই পাশ বর্গ করো: ${mcV('x')} + ${b} = ${k*k}, তাই ${k*k-b}`}; }],
  [4,5,r=>{ const p=r.i(1,8),q=p+r.i(1,7); return {l:1,q:`${mcV('x')}² − ${mcV((p+q)+'x')} + ${p*q} = 0 এর বড় মূলটি কত?`,a:q,c:`(${p+q}+Math.sqrt(${(p+q)**2-4*p*q}))/2`,w:[p,p+q,q+1],e:`এমন দুই সংখ্যা যার গুণফল ${p*q}, যোগফল ${p+q}: ${p} ও ${q}; বড়টি ${q}`}; }],
  [5,5,r=>{ const p=r.i(2,9),q=r.i(2,9),s=p+q,m=p*q; return {l:1,q:`${mcV('x')}² − ${mcV(s+'x')} + ${m} = 0 এর মূলদ্বয় α, β হলে α² + β² = কত?`,a:s*s-2*m,c:`${s}*${s}-2*${m}`,w:[s*s,s*s+2*m,s*s-m],e:`মূল বের করতে হবে না: (α + β)² − 2αβ = ${s*s} − ${2*m} = ${s*s-2*m}`}; }],
  [5,5,r=>{ const [b,k]=r.p([[2,3],[2,4],[2,5],[3,2],[3,3],[5,2],[2,6],[3,4]]),d=r.i(1,9); return {l:1,q:`log<sub>${b}</sub>(${mcV('x')} − ${d}) = ${k} হলে ${mcV('x')} = কত?`,a:b**k+d,c:`${b}**${k}+${d}`,w:[b*k+d,b**k,b**k-d],e:`লগ খুলে নাও: ${mcV('x')} − ${d} = ${b}<sup>${k}</sup> = ${b**k}, তাই ${b**k+d}`}; }]
 ]],
 form:['বীজগাণিতিক সূত্র',[
  [2,4,r=>{ const a=r.i(2,9),b=r.i(1,8),s=a+b,p=a*b; return {l:1,q:`${mcV('a')} + ${mcV('b')} = ${s}, ${mcV('ab')} = ${p} হলে ${mcV('a')}² + ${mcV('b')}² = কত?`,a:s*s-2*p,c:`${s}*${s}-2*${p}`,w:[s*s,s*s+2*p,s*s-4*p,s*s-p],e:`(a + b)² − 2ab = ${s*s} − ${2*p} = ${s*s-2*p}`}; }],
  [2,4,r=>{ const b=r.i(1,8),d=r.i(1,6),p=(b+d)*b; return {l:1,q:`${mcV('a')} − ${mcV('b')} = ${d}, ${mcV('ab')} = ${p} হলে ${mcV('a')}² + ${mcV('b')}² = কত?`,a:d*d+2*p,c:`${d}*${d}+2*${p}`,w:[d*d+p,d*d+4*p,2*p],e:`(a − b)² + 2ab = ${d*d} + ${2*p} = ${d*d+2*p}`}; }],
  [2,3,r=>{ const b=r.i(2,12),d=r.i(2,9),s=2*b+d; return {l:1,q:`${mcV('a')} + ${mcV('b')} = ${s}, ${mcV('a')} − ${mcV('b')} = ${d} হলে ${mcV('a')}² − ${mcV('b')}² = কত?`,a:s*d,c:`${s}*${d}`,w:[s+d,s*d+d,s*s-d*d],e:`a² − b² = (a + b)(a − b) = ${s} × ${d} = ${s*d}`}; }],
  [3,5,r=>{ const b=r.i(1,9),d=r.i(1,6),s=2*b+d,p=b*(b+d); return {l:1,q:`${mcV('a')} + ${mcV('b')} = ${s}, ${mcV('a')} − ${mcV('b')} = ${d} হলে 4${mcV('ab')} = কত?`,a:4*p,c:`${s}*${s}-${d}*${d}`,w:[p,2*p,s*d,s*s+d*d],e:`4ab = (a + b)² − (a − b)² = ${s*s} − ${d*d} = ${4*p}`}; }],
  [2,4,r=>{ const k=r.i(3,12); return {l:1,q:`${mcV('x')} + ${mcFr(1,mcV('x'))} = ${k} হলে ${mcV('x')}² + ${mcFr(1,mcV('x')+'²')} = কত?`,a:k*k-2,c:`${k}*${k}-2`,w:[k*k,k*k+2,k*k-4],e:`যোগ থাকলে বর্গ করে 2 বাদ: ${k}² − 2 = ${k*k-2}`}; }],
  [2,4,r=>{ const k=r.i(2,11); return {l:1,q:`${mcV('x')} − ${mcFr(1,mcV('x'))} = ${k} হলে ${mcV('x')}² + ${mcFr(1,mcV('x')+'²')} = কত?`,a:k*k+2,c:`${k}*${k}+2`,w:[k*k,k*k-2,k*k+4],e:`বিয়োগ থাকলে বর্গ করে 2 যোগ: ${k}² + 2 = ${k*k+2}`}; }],
  [3,5,r=>{ const a=r.i(3,9),b=r.i(1,a-1),s=a+b,p=a*b; return {l:1,q:`${mcV('a')} + ${mcV('b')} = ${s}, ${mcV('ab')} = ${p} হলে (${mcV('a')} − ${mcV('b')})² = কত?`,a:(a-b)**2,c:`${s}*${s}-4*${p}`,w:[a-b,s*s-2*p,(a-b)**2+4],e:`(a − b)² = (a + b)² − 4ab = ${s*s} − ${4*p} = ${(a-b)**2}`}; }],
  [3,4,r=>{ const k=r.i(3,12); return {l:1,q:`${mcV('x')} > 0 এবং ${mcV('x')}² + ${mcFr(1,mcV('x')+'²')} = ${k*k-2} হলে ${mcV('x')} + ${mcFr(1,mcV('x'))} = কত?`,a:k,c:`Math.sqrt(${k*k-2}+2)`,w:[k+1,k-1,k+2],e:`2 যোগ করে বর্গমূল: √(${k*k-2} + 2) = √${k*k} = ${k}`}; }],
  [4,5,r=>{ const k=r.i(3,7); return {l:1,q:`${mcV('x')} + ${mcFr(1,mcV('x'))} = ${k} হলে ${mcV('x')}³ + ${mcFr(1,mcV('x')+'³')} = কত?`,a:k**3-3*k,c:`${k}**3-3*${k}`,w:[k**3,k**3+3*k,k**3-3],e:`মান ${k} হলে সূত্র ${k}³ − 3 × ${k} = ${k**3} − ${3*k} = ${k**3-3*k}`}; }],
  [4,5,r=>{ const k=r.i(1,6); return {l:1,q:`${mcV('x')} − ${mcFr(1,mcV('x'))} = ${k} হলে ${mcV('x')}³ − ${mcFr(1,mcV('x')+'³')} = কত?`,a:k**3+3*k,c:`${k}**3+3*${k}`,w:[k**3,Math.abs(k**3-3*k),k**3+3],e:`মান ${k} হলে সূত্র ${k}³ + 3 × ${k} = ${k**3} + ${3*k} = ${k**3+3*k}`}; }],
  [4,5,r=>{ const a=r.i(2,5),b=r.i(1,4),s=a+b,p=a*b; return {l:1,q:`${mcV('a')} + ${mcV('b')} = ${s}, ${mcV('ab')} = ${p} হলে ${mcV('a')}³ + ${mcV('b')}³ = কত?`,a:s**3-3*p*s,c:`${s}**3-3*${p}*${s}`,w:[s**3,s**3+3*p*s,s**3-3*p],e:`(a + b)³ − 3ab(a + b) = ${s**3} − ${3*p*s} = ${s**3-3*p*s}`}; }],
  [5,5,r=>{ const k=r.i(2,5)+1,m=k*k-2; return {l:1,q:`${mcV('x')} + ${mcFr(1,mcV('x'))} = ${k} হলে ${mcV('x')}⁴ + ${mcFr(1,mcV('x')+'⁴')} = কত?`,a:m*m-2,c:`(${k}*${k}-2)**2-2`,w:[k**4-2,m*m,m*m+2],e:`একই কৌশল দুইবার: ${k}² − 2 = ${m}, তারপর ${m}² − 2 = ${m*m-2}`}; }]
 ]],
 pat:['প্যাটার্ন',[
  [0,1,r=>{ const s=r.i(2,20),d=r.i(3,9),L=[0,1,2,3].map(i=>s+i*d); return {q:`${L.join(', ')}, … পরের সংখ্যাটি কত?`,a:s+4*d,c:`${L[3]}+(${L[1]}-${L[0]})`,w:[s+4*d+1,s+5*d,s+4*d-2],e:`প্রতিবার ${d} করে বাড়ছে: ${L[3]} + ${d} = ${s+4*d}`}; }],
  [0,1,r=>{ const d=r.i(3,9),s=r.i(5*d,99),L=[0,1,2,3].map(i=>s-i*d); return {q:`${L.join(', ')}, … পরের সংখ্যাটি কত?`,a:s-4*d,c:`${L[3]}-(${L[0]}-${L[1]})`,w:[s-4*d+1,s-3*d+1,s-4*d+2],e:`প্রতিবার ${d} করে কমছে: ${L[3]} − ${d} = ${s-4*d}`}; }],
  [0,2,r=>{ const m=r.p([2,3]),s=r.i(2,m===2?12:6),L=[0,1,2,3].map(i=>s*m**i); return {q:`${L.join(', ')}, … পরের সংখ্যাটি কত?`,a:s*m**4,c:`${L[3]}*${m}`,w:[L[3]+L[2],L[3]+m,s*m**4+m],e:`প্রতিবার ${m} গুণ হচ্ছে: ${L[3]} × ${m} = ${s*m**4}`}; }],
  [0,3,r=>{ const s=r.i(1,15),d=r.i(1,5),g=r.i(1,3),L=[s]; for(let i=0;i<4;i++) L.push(L[i]+d+i*g); const a=L[4]; return {q:`${L.slice(0,4).join(', ')}, … পরের সংখ্যাটি কত?`,a,c:`${L[3]}+2*(${L[3]}-${L[2]})-(${L[2]}-${L[1]})`,w:[L[3]+d+2*g,a+1,a+g+1],e:`পার্থক্য ${d}, ${d+g}, ${d+2*g} — পরেরটি ${d+3*g}: ${L[3]} + ${d+3*g} = ${a}`}; }],
  [1,3,r=>{ const n=r.i(2,9),L=[0,1,2,3].map(i=>(n+i)**2); return {q:`${L.join(', ')}, … পরের সংখ্যাটি কত?`,a:(n+4)**2,c:`${n+4}*${n+4}`,w:[(n+4)**2-2,(n+5)**2,(n+4)**2+1],e:`এগুলো বর্গসংখ্যা: ${n}², ${n+1}², ${n+2}², ${n+3}²; পরেরটি ${n+4}² = ${(n+4)**2}`}; }],
  [1,4,r=>{ const x=r.i(1,6),y=r.i(x,9),L=[x,y]; for(let i=0;i<4;i++) L.push(L[i]+L[i+1]); return {q:`${L.slice(0,5).join(', ')}, … পরের সংখ্যাটি কত?`,a:L[5],c:`${L[3]}+${L[4]}`,w:[L[5]+1,L[5]-x-1,L[4]*2],e:`আগের দুটি যোগ করলে পরেরটি (ফিবোনাচ্চি ধরন): ${L[3]} + ${L[4]} = ${L[5]}`}; }],
  [2,5,r=>{ const s=r.i(2,9),d=r.i(3,9),n=r.p([10,11,20,15,21]),a=s+(n-1)*d; return {q:`${s}, ${s+d}, ${s+2*d}, … প্যাটার্নটির ${n}তম পদ কত?`,a,c:`${s}+(${n}-1)*${d}`,w:[s+n*d,a-d,n*d],e:`১ম পদ + (পদ − ১) × পার্থক্য: ${s} + ${n-1} × ${d} = ${a}`}; }],
  [2,4,r=>{ const n=r.p([10,12,15,20,25,30]),[k,z,t]=r.p([[3,1,'বর্গ'],[2,1,'ত্রিভুজ'],[4,1,'পঞ্চভুজ'],[5,1,'ষড়ভুজ']]); return {q:`পাশাপাশি জোড়া ${t} বানাতে কাঠি লাগে ${k+z}, ${2*k+z}, ${3*k+z}, …। ${n}টি ${t} বানাতে কয়টি কাঠি লাগবে?`,a:k*n+z,u:'টি',c:`${k}*${n}+${z}`,w:[k*n,(k+1)*n,k*n+k],e:`প্রতিবার ${k}টি বাড়ে, শুরুতে বাড়তি ১টি: ${k} × ${n} + 1 = ${k*n+z}`}; }],
  [2,5,r=>{ const n=r.i(6,25); return {q:`1 + 3 + 5 + … প্রথম ${n}টি বিজোড় সংখ্যার যোগফল কত?`,a:n*n,c:`${n}*${n}`,w:[n*(n+1),n*n-1,n*(2*n-1)],e:`প্রথম n-টি বিজোড়ের যোগফল = n²: ${n}² = ${n*n}`}; }],
  [2,5,r=>{ const n=r.p([10,15,19,20,24,25,29,30,39,40,49,50]),a=n*(n+1)/2; return {q:`1 + 2 + 3 + … + ${n} = কত?`,a,c:`${n}*(${n}+1)/2`,w:[a-n,a+n,n*n/2%1?a+5:n*n/2],e:`শেষ সংখ্যা × পরের সংখ্যা ÷ 2: ${n} × ${n+1} ÷ 2 = ${a}`}; }],
  [3,5,r=>{ const n=r.i(1,5),L=[0,1,2,3].map(i=>(n+i)**3); return {q:`${L.join(', ')}, … পরের সংখ্যাটি কত?`,a:(n+4)**3,c:`${n+4}**3`,w:[(n+4)**3-10,(n+4)**3+9,2*L[3]-L[2]],e:`এগুলো ঘনসংখ্যা; পরেরটি ${n+4}³ = ${(n+4)**3}`}; }],
  [3,5,r=>{ const n=r.i(2,7),L=[0,1,2,3].map(i=>(n+i)**2+1); return {q:`${L.join(', ')}, … পরের সংখ্যাটি কত?`,a:(n+4)**2+1,c:`${n+4}*${n+4}+1`,w:[(n+4)**2,(n+4)**2+2,(n+4)**2-1],e:`প্রতিটি বর্গসংখ্যার চেয়ে 1 বেশি; পরেরটি ${n+4}² + 1 = ${(n+4)**2+1}`}; }],
  [5,5,r=>{ const k=r.p([2,3,4]),m=r.i(1,9),s=m*k*k*(k-1),a=m*k**3; return {q:`${s} + ${s/k} + ${s/k/k} + … অসীম পর্যন্ত যোগফল কত?`,a,c:`${s}/(1-1/${k})`,w:[s*2+(k===2?s:0),a+k,s+s/k],e:`প্রথম পদ ÷ (1 − অনুপাত) = ${s} × ${k} ÷ ${k-1} = ${a}`}; }]
 ]],
 stat:['পরিসংখ্যান',[
  [0,3,r=>{ const b=r.p([10,20,30,40,50,60,70]),n=5; let D; do{ D=[0,1,2,3,4].map(()=>r.i(-4,6)); }while(D.reduce((x,y)=>x+y,0)%n||new Set(D).size<4); const L=D.map(d=>b+d),s=D.reduce((x,y)=>x+y,0),a=b+s/n; return {q:`${L.join(', ')} এর গড় কত?`,a,c:`(${L.join('+')})/${n}`,w:[a+1,a-1,a+2],e:`${b} ধরে শুধু কম-বেশি গোনো: ${D.map((d,i)=>(d<0?'−':i?'+':'')+Math.abs(d)).join(' ')} = ${s<0?'−'+-s:s}; ${s<0?'−'+-s:s} ÷ ${n} = ${s/n<0?'−'+-s/n:s/n}; গড় ${a}`}; }],
  [0,2,r=>{ const n=r.i(4,12),m=r.i(6,25); return {q:`${n}টি সংখ্যার গড় ${m} হলে সংখ্যাগুলোর যোগফল কত?`,a:n*m,c:`${n}*${m}`,w:[n+m,n*m+n,n*m-10],e:`যোগফল = গড় × সংখ্যা = ${m} × ${n} = ${n*m}`}; }],
  [0,4,r=>{ const s=r.i(3,40),d=r.i(2,8),n=r.p([5,7]),L=Array.from({length:n},(_,i)=>s+i*d); return {q:`${L.join(', ')} এর গড় কত?`,a:L[(n-1)/2],c:`(${L.join('+')})/${n}`,w:[L[(n-1)/2]+1,L[(n+1)/2],L[(n-3)/2]],e:`সমান দূরত্বে সাজানো থাকলে মাঝের সংখ্যাটিই গড়: ${L[(n-1)/2]}`}; }],
  [1,3,r=>{ const set=new Set(); while(set.size<5) set.add(r.i(3,40)); const L=[...set],o=L.slice().sort((x,y)=>x-y); return {q:`${L.join(', ')} এর মধ্যক কত?`,a:o[2],c:`[${L.join(',')}].sort((x,y)=>x-y)[2]`,w:[L[2]===o[2]?o[1]:L[2],o[3],o[1]],e:`ছোট থেকে সাজাও: ${o.join(', ')}; মাঝেরটি ${o[2]}`}; }],
  [1,3,r=>{ const set=new Set(); while(set.size<4) set.add(r.i(2,30)); const u=[...set],L=r.s([u[0],u[0],u[0],u[1],u[1],u[2],u[3]]); return {q:`${L.join(', ')} এর প্রচুরক কত?`,a:u[0],c:`${u[0]}`,w:[u[1],u[2],u[3]],e:`সবচেয়ে বেশিবার আছে যেটি: ${u[0]} আছে 3 বার`}; }],
  [2,4,r=>{ const n=r.i(3,5),m=r.i(8,30); let L,x; do{ L=Array.from({length:n-1},()=>r.i(m-7,m+7)); x=n*m-L.reduce((p,q)=>p+q,0); }while(x<1||x===m||new Set(L).size<n-1); return {q:`${L.join(', ')} ও ${mcV('x')} এর গড় ${m} হলে ${mcV('x')} = কত?`,a:x,c:`${n}*${m}-(${L.join('+')})`,w:[m,x+2,x-1,x+n],e:`মোট হতে হবে ${n} × ${m} = ${n*m}; বাকিগুলো ${n*m-x}, তাই ${x}`}; }],
  [2,4,r=>{ const lo=r.i(11,40),hi=lo+r.i(20,55),L=[lo,hi]; while(L.length<6){ const z=r.i(lo+1,hi-1); if(!L.includes(z)) L.push(z); } const M=r.s(L); return {q:`${M.join(', ')} উপাত্তের পরিসর কত?`,a:hi-lo+1,c:`Math.max(${M.join(',')})-Math.min(${M.join(',')})+1`,w:[hi-lo,hi+lo,hi-lo+2],e:`(সবচেয়ে বড় − সবচেয়ে ছোট) + 1 = ${hi} − ${lo} + 1 = ${hi-lo+1}`}; }],
  [3,5,r=>{ const n=r.i(4,9),m=r.i(10,40),k=r.i(1,5),x=m+k*(n+1); return {q:`${n}টি সংখ্যার গড় ${m}। আরেকটি সংখ্যা ${x} যোগ হলে নতুন গড় কত?`,a:m+k,c:`(${n}*${m}+${x})/${n+1}`,w:[m+k+1,(m+x)%2?m+2*k+1:(m+x)/2,m+k+2],e:`${x} গড়ের চেয়ে ${x-m} বেশি; তা ${n+1} জনে ভাগ হয়ে ${k} করে বাড়ে: ${m} + ${k} = ${m+k}`}; }],
  [3,5,r=>{ const set=new Set(); while(set.size<6) set.add(r.i(4,45)); let o=[...set].sort((x,y)=>x-y); if((o[2]+o[3])%2) return null; const L=r.s(o),a=(o[2]+o[3])/2; return {q:`${L.join(', ')} এর মধ্যক কত?`,a,c:`(l=>(l[2]+l[3])/2)([${L.join(',')}].sort((x,y)=>x-y))`,w:[o[2],o[3],a+1],e:`সাজালে মাঝে দুটি: ${o[2]} ও ${o[3]}; তাদের গড় ${a}`}; }],
  [4,4,r=>{ const h=r.p([5,10]),k=r.i(5,9),lo=r.i(20,45),hi=lo+k*h-1; return {q:`সর্বোচ্চ ${hi}, সর্বনিম্ন ${lo}, শ্রেণিব্যাপ্তি ${h} হলে শ্রেণিসংখ্যা কত?`,a:k,c:`(${hi}-${lo}+1)/${h}`,w:[k+1,k-1,k+2],e:`পরিসর ${hi} − ${lo} + 1 = ${k*h}; ${k*h} ÷ ${h} = ${k}`}; }],
  [5,5,r=>{ const v=r.i(2,9),m=r.i(2,5),b=r.i(1,9); return {l:1,q:`${mcV('x')} এর ভেদাঙ্ক ${v} হলে ${mcV(m+'x')} + ${b} এর ভেদাঙ্ক কত?`,a:m*m*v,c:`${m}*${m}*${v}`,w:[m*v+b,m*m*v+b,m*v],e:`যোগে ভেদাঙ্ক বদলায় না, গুণে বর্গ হয়: ${m}² × ${v} = ${m*m*v}`}; }]
 ]],
 idx:['সূচক, লগ ও গণনা',[
  [4,5,r=>{ const b=r.p([2,3,5]),z=r.i(2,3),m=r.i(4,9),n=r.i(3,8),p=m+n-z; return {l:1,q:`${b}<sup>${m}</sup> × ${b}<sup>${n}</sup> ÷ ${b}<sup>${p}</sup> = কত?`,a:b**z,c:`${b}**(${m}+${n}-${p})`,w:[b*z,b**(z+1),b**(z-1)],e:`গুণে যোগ, ভাগে বিয়োগ: ${b}<sup>${m} + ${n} − ${p}</sup> = ${b}<sup>${z}</sup> = ${b**z}`}; }],
  [4,5,r=>{ const [b,k]=r.p([[2,5],[2,6],[2,7],[3,4],[3,5],[5,3],[4,3],[2,8],[6,3],[7,2]]); return {l:1,q:`log<sub>${b}</sub>${b**k} = কত?`,a:k,c:`Math.round(Math.log(${b**k})/Math.log(${b}))`,w:[k+1,k-1,k+2],e:`${b}-কে কতবার গুণ করলে ${b**k}? ${b}<sup>${k}</sup> = ${b**k}, তাই ${k}`}; }],
  [4,5,r=>{ const [b,d,n]=r.p([[8,3,2],[16,4,3],[27,3,2],[32,5,2],[81,4,3],[64,3,2],[125,3,2],[16,2,3],[32,5,3],[64,6,5],[25,2,3]]),t=Math.round(b**(1/d)); return {l:1,q:`(${b})<sup>${n}/${d}</sup> = কত?`,a:t**n,c:`Math.round(${b}**(${n}/${d}))`,w:[t*n,t**n*2,t**(n-1)],e:`আগে মূল, পরে ঘাত: ${b} = ${t}<sup>${d}</sup>, তাই ${t}<sup>${n}</sup> = ${t**n}`}; }],
  [5,5,r=>{ const n=r.i(6,30); return {l:1,q:`<sup>${n}</sup>C<sub>${n-2}</sub> = কত?`,a:n*(n-1)/2,c:`${n}*${n-1}/2`,w:[n*(n-1),n*(n-1)/2+n,n*(n-2)/2%1?n*2:n*(n-2)/2],e:`উল্টো দিক থেকে নাও: ${n} − ${n-2} = 2, তাই (${n} × ${n-1}) ÷ 2 = ${n*(n-1)/2}`}; }],
  [5,5,r=>{ const n=r.i(6,15),a=n*(n-1); return {l:1,q:`${n}! ÷ ${n-2}! = কত?`,a,c:`${n}*${n-1}`,w:[n,a+n,2*n-1],e:`বাকি সব কেটে যায়: ${n} × ${n-1} = ${a}`}; }],
  [5,5,r=>{ const a=r.i(2,9),b=r.i(1,9),c=r.i(1,9),d=r.i(2,9),v=a*d-b*c; if(v===0) return null; return {l:1,q:`<span class="mcd"><span>${a} &nbsp; ${b}</span><span>${c} &nbsp; ${d}</span></span> নির্ণায়কের মান কত?`,a:v,c:`${a}*${d}-${b}*${c}`,w:[a*d+b*c,-v,v+2],e:`কোনাকুনি গুণের বিয়োগ: ${a} × ${d} − ${b} × ${c} = ${a*d} − ${b*c} = ${v}`}; }]
 ]]
};
/* দিনের ৪টি জায়গায় কোন কোন ধরন আসতে পারে */
const mcPlan=L=>L<=1?[['mul','div'],['simp','simp','unit','unit','pct'],['eq'],['pat','stat']]
  :L<=3?[['mul','div'],['simp','simp','unit','unit','pct'],['form','eq'],['pat','stat']]
  :[['mul','div','simp'],['unit','pct','idx'],['form','eq'],['pat','stat']];
const mcPool=(key,L)=>MC_G[key][1].filter(x=>x[0]<=L&&x[1]>=L);
function mcMake(r,L,key,item){
  const pool=item?[item]:mcPool(key,L); let g=null; for(let t=0;t<200&&!g;t++) g=r.p(pool)[2](r);
  const dg=g.l?mcEn:mcBn, H=s=>g.l?mcEn(s):mcBn(s);
  let ops, right;
  if(g.fr){ const red=([a,b])=>{ const k=mcG(a,b); return [a/k,b/k]; }, seen=new Set(), out=[]; const push=f=>{ const z=red(f),k=z.join('/'); if(!seen.has(k)){ seen.add(k); out.push(z); } };
    push(g.fr); g.wf.forEach(push); let t=1; while(out.length<4){ push([g.fr[0]+t,g.fr[1]]); t++; } right=out[0]; ops=out.slice(0,4); const o=r.s(ops); return {k:key,q:H(g.q),o:o.map(f=>H(mcFr(f[0],f[1]))),a:o.indexOf(right),e:H(g.e),c:g.c,v:g.fr[0]/g.fr[1]}; }
  const A=g.a, ok=v=>Number.isInteger(v)&&(A<0||v>=(g.mn||0))&&v<=(g.mx||1e9), seen=new Set([A]), W=[];
  const add=v=>{ if(ok(v)&&!seen.has(v)&&W.length<3){ seen.add(v); W.push(v); } };
  r.s(g.w).forEach(add);
  const big=Math.abs(A), D=g.mx?[1,-1,2,-2,3,-3,4,-4]:big>=200?[10,-10,20,-20,100,-100]:big>=30?[10,-10,2,-2,5,-5]:[1,-1,2,-2,3,-3,4,5];
  D.forEach(d=>add(A+d));
  const o=r.s([A,...W]), u=g.u||'';
  return {k:key,q:H(g.q),o:o.map(v=>dg(v)+u),a:o.indexOf(A),e:H(g.e),c:g.c,v:A};
}
/* day (দিনের ক্রমিক) দিলে প্রতিটি জায়গায় সব ধরন পালা করে আসে — একই ধরন পরপর দিনে আসে না; না দিলে (অনুশীলন) এলোমেলো */
const mcDayNo=iso=>Math.round(Date.UTC(+iso.slice(0,4),+iso.slice(5,7)-1,+iso.slice(8,10))/864e5);
function mcSet(seed,L,day){ const r=mcRng(seed); return mcPlan(L).map((opts,j)=>{ if(day===undefined) return mcMake(r,L,r.p(opts));
  const all=[]; [...new Set(opts)].forEach(k=>mcPool(k,L).forEach(x=>all.push([k,x]))); const V=all.length, [k,x]=mcRng(`${L}|${j}|${Math.floor(day/V)}`).s(all)[day%V]; return mcMake(r,L,k,x); }); }
/*MC-CORE-END*/
/* ---------- পাতা ---------- */
S.mc=saved.mc&&typeof saved.mc==='object'?saved.mc:{}; S.mcr=null;
let MC_T=null;
const mcDate=i=>{ const d=new Date(); d.setDate(d.getDate()+(i||0)); return isoD(d); };
const mcRec=d=>{ const x=(S.mc||{})[d]; if(typeof x!=='string') return null; const [l,s,t]=x.split('|'); return {l,s:+s,t:+t}; };
const mcLv=()=>{ const k=(S.mc||{}).L; if(MC_LV.some(x=>x[0]===k)) return k; return {p5:'p5',c6:'c6',c7:'c7',c8:'c8',jb:'c8',c9:'ssc',c10:'ssc',h11:'hsc',h12:'hsc',adm:'hsc'}[S.stuCls]||''; };
const mcName=k=>(MC_LV.find(x=>x[0]===k)||['',''])[1];
const mcStreak=()=>{ let n=0,i=mcRec(mcDate(0))?0:-1; while(mcRec(mcDate(i))){ n++; i--; } return n; };
function mcSave(r){ if(!r.live) return; const old=mcDate(-370); Object.keys(S.mc).forEach(k=>{ if(/^\d{4}-/.test(k)&&k<old) delete S.mc[k]; }); S.mc[r.date]=`${r.l}|${r.pick.filter((p,i)=>p===r.qs[i].a).length}|${Math.min(MC_SEC,Math.round((Date.now()-r.t0)/1000))}`; persist(); }
function mcHomeCard(){ const t=mcRec(mcDate(0)), n=mcStreak();
  return `<button class="mc-card" data-go="mc"><span class="mc-clock" aria-hidden="true">⏱️</span><span class="mc-ct"><b>ডেইলি ১ মিনিট চ্যালেঞ্জ</b><small>${t?`আজ পেয়েছ ${bn(t.s)}/${bn(MC_N)} · কাল নতুন ৪টি প্রশ্ন`:'গণিতের ৪টি টেকনিক প্রশ্ন, সময় ৬০ সেকেন্ড'}</small></span><span class="mc-stk">${n?`🔥 ${bn(n)}<small>দিন টানা</small>`:'শুরু'}</span></button>`; }
function mcStart(){
  const l=mcLv(); if(!l) return toast('আগে শ্রেণি বেছে নাও');
  const date=mcDate(0), live=!mcRec(date), L=MC_LV.findIndex(x=>x[0]===l);
  S.mc.L=l; S.mcr={l,date,live,qs:live?mcSet(`${date}|${l}`,L,mcDayNo(date)):mcSet(`p|${Date.now()}|${Math.random()}`,L),i:0,pick:[],lock:false,done:false,t0:Date.now(),end:Date.now()+MC_SEC*1000,sec:0};
  mcSave(S.mcr); clearInterval(MC_T); MC_T=setInterval(mcTick,200); render(); window.scrollTo(0,0);
}
function mcTick(){ const r=S.mcr; if(!r||r.done){ clearInterval(MC_T); return; }
  if(S.view!=='mc'){ clearInterval(MC_T); mcSave(r); S.mcr=null; return; }   /* মাঝপথে বের হলে যতটুকু হয়েছে সেটাই থাকে */
  if(r.end===Infinity) return;
  const left=r.end-Date.now(); if(left<=0) return mcEnd(true);
  const n=document.getElementById('mcLeft'), b=document.getElementById('mcBar'); if(n){ n.textContent=bn(Math.ceil(left/1000)); n.parentNode.classList.toggle('low',left<=10000); } if(b) b.style.width=(left/MC_SEC/10)+'%'; }
function mcEnd(out){ const r=S.mcr; if(!r||r.done) return; clearInterval(MC_T); r.done=true; r.out=!!out; r.sec=out?MC_SEC:Math.min(MC_SEC,Math.max(1,Math.round((Date.now()-r.t0)/1000))); mcSave(r); if(S.view==='mc'){ render(); window.scrollTo(0,0); } }
function mcPick(k){ const r=S.mcr; if(!r||r.done||r.lock) return; if(Date.now()>=r.end) return mcEnd(true);
  r.lock=true; r.pick[r.i]=k; mcSave(r); const last=r.i===r.qs.length-1; if(last) r.end=Infinity;
  if(last) r.t0b=Date.now(); render();
  setTimeout(()=>{ if(S.mcr!==r||r.done) return; if(last){ r.t0+=Date.now()-r.t0b; return mcEnd(false); } r.i++; r.lock=false; if(S.view==='mc') render(); },450); }
function vMc(){
  const r=S.mcr, top=t=>`<div class="topbar"><button class="iconbtn" data-go="home" aria-label="হোমে ফিরে যাও">${svg('back','width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"')}</button><h1 style="font-size:19px">${t}</h1></div>`;
  if(r&&!r.done){ const q=r.qs[r.i], p=r.pick[r.i], left=Math.max(0,Math.min(MC_SEC*1000,r.end===Infinity?1000:r.end-Date.now()));
    return `<div class="screen mc">${top(r.live?'১ মিনিট চ্যালেঞ্জ':'অনুশীলন')}
      <div class="mc-hud"><span class="mc-dots">${r.qs.map((x,i)=>`<i class="${r.pick[i]===undefined?(i===r.i?'on':''):r.pick[i]===x.a?'ok':'no'}"></i>`).join('')}</span><span class="mc-time${left<=10000?' low':''}" role="timer"><b id="mcLeft">${bn(Math.ceil(left/1000))}</b> সেকেন্ড</span></div>
      <div class="mc-bar"><i id="mcBar" style="width:${left/MC_SEC/10}%"></i></div>
      <div class="mc-q"><small>প্রশ্ন ${bn(r.i+1)}/${bn(r.qs.length)} · ${MC_G[q.k][0]}</small><p>${q.q}</p></div>
      <div class="mc-ops">${q.o.map((o,i)=>`<button data-mcpick="${i}" ${r.lock?'disabled':''} class="${r.lock?(i===q.a?'ok':i===p?'no':''):''}">${o}</button>`).join('')}</div></div>`; }
  if(r&&r.done){ const s=r.pick.filter((p,i)=>p===r.qs[i].a).length;
    return `<div class="screen mc">${top(r.live?'আজকের ফলাফল':'অনুশীলনের ফলাফল')}
      <div class="mc-res"><b>${bn(s)}/${bn(r.qs.length)}</b><p>${s===r.qs.length?'দারুণ! সবগুলো সঠিক 🎉':s>=r.qs.length/2?'ভালো করেছ! টেকনিকগুলো আরেকবার দেখে নাও':'টেকনিকগুলো শিখে আবার চেষ্টা করো, পারবে'}</p><small>${r.out?'সময় শেষ হয়ে গেছে':`সময় লেগেছে ${bn(r.sec)} সেকেন্ড`}${r.live?` · 🔥 টানা ${bn(mcStreak())} দিন`:' · অনুশীলন, আজকের স্কোরে যোগ হয়নি'}</small></div>
      ${r.qs.map((q,i)=>{ const p=r.pick[i], ok=p===q.a; return `<article class="mc-rev ${ok?'ok':'no'}"><small>${ok?'✓ সঠিক':p===undefined?'– উত্তর দেওয়া হয়নি':'✗ ভুল'} · ${MC_G[q.k][0]}</small><p>${q.q}</p><div class="mc-an">${!ok&&p!==undefined?`<span class="bad">তোমার উত্তর: ${q.o[p]}</span>`:''}<span class="good">সঠিক উত্তর: ${q.o[q.a]}</span></div><div class="mc-tip"><b>💡 টেকনিক</b> ${q.e}</div></article>`; }).join('')}
      <button class="btn" data-mcstart style="width:100%">নতুন প্রশ্নে অনুশীলন করো</button><button class="btn ghost" data-mcback style="width:100%">চ্যালেঞ্জের পাতায় যাও</button></div>`; }
  const l=mcLv(), t=mcRec(mcDate(0)), W=[-6,-5,-4,-3,-2,-1,0].map(i=>[i,mcRec(mcDate(i))]), DN=['রবি','সোম','মঙ্গল','বুধ','বৃহ','শুক্র','শনি'];
  return `<div class="screen mc">${top('ডেইলি ১ মিনিট চ্যালেঞ্জ')}
    <div class="mc-hero"><span aria-hidden="true">⏱️</span><div><b>৬০ সেকেন্ডে ৪টি অঙ্ক</b><small>লম্বা হিসাব নয়, টেকনিক জানলেই উত্তর</small></div></div>
    <h2 class="mc-h">তোমার শ্রেণি</h2><div class="mc-lv">${MC_LV.map(([k,n])=>`<button data-mclv="${k}" aria-pressed="${k===l}">${n}</button>`).join('')}</div>
    ${t?`<div class="mc-done"><b>আজকের স্কোর ${bn(t.s)}/${bn(MC_N)}</b><small>${esc(mcName(t.l))} · ${bn(t.t)} সেকেন্ড · কাল নতুন প্রশ্ন আসবে</small></div>`:''}
    <button class="btn" data-mcstart style="width:100%" ${l?'':'disabled'}>${t?'অনুশীলন শুরু করো':l?'আজকের চ্যালেঞ্জ শুরু করো':'আগে শ্রেণি বেছে নাও'}</button>
    <h2 class="mc-h">এই সাত দিন ${mcStreak()?`<span>🔥 টানা ${bn(mcStreak())} দিন</span>`:''}</h2>
    <div class="mc-week">${W.map(([i,x])=>`<span class="${x?(x.s===MC_N?'full':'got'):''}${i?'':' today'}"><small>${i?DN[parseD(mcDate(i)).getDay()]:'আজ'}</small><b>${x?bn(x.s):'–'}</b></span>`).join('')}</div>
    <ul class="mc-rules"><li>প্রতিদিন তোমার শ্রেণির সবাই একই ৪টি প্রশ্ন পায়, পরদিন নতুন প্রশ্ন আসে।</li><li>শুরু করলেই ঘড়ি চলবে। দিনের প্রথমবারের স্কোরটাই গোনা হয়, মাঝপথে বের হলেও।</li><li>শেষে প্রতিটি প্রশ্নের টেকনিক দেখতে পাবে। এরপর যত খুশি অনুশীলন করতে পারো।</li></ul></div>`;
}
