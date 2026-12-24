/* ডেইলি ১ মিনিট চ্যালেঞ্জের প্রশ্ন যাচাই: node src/test_daily.js — উত্তর আলাদা হিসাবে মিলিয়ে দেখে */
const fs=require('fs'),s=fs.readFileSync(__dirname+'/part_daily.js','utf8');
const core=s.slice(s.indexOf('/*MC-CORE-START*/'),s.indexOf('/*MC-CORE-END*/'));
const {MC_G,MC_LV,mcSet,mcMake,mcRng,mcDayNo}=new Function(core+';return {MC_G,MC_LV,mcSet,mcMake,mcRng,mcDayNo};')();
let n=0,bad=0; const err=(...a)=>{ if(bad++<15) console.log('ভুল',...a); };
const strip=x=>x.replace(/<[^>]+>/g,' ').replace(/[০-৯]/g,d=>'০১২৩৪৫৬৭৮৯'.indexOf(d)).replace(/−/g,'-');
function chk(q,L){ n++; const v=eval(q.c);
  if(Math.abs(v-q.v)>1e-6) err('উত্তর',L,q.q,q.c,v,q.v);
  if(q.o.length!==4||new Set(q.o).size!==4||q.a<0||q.a>3) err('অপশন',L,q.q,q.o,q.a);
  if(/NaN|undefined|Infinity|null|\d\.\d{4,}/.test(q.q+q.o+q.e)) err('লেখা',L,q.q,q.o,q.e);
  const t=strip(q.o[q.a]).match(/-?[\d.]+/g); if(!strip(q.e).replace(/ /g,'').includes(t[t.length-1])) err('ব্যাখ্যায় উত্তর নেই',L,q.q,q.o[q.a],q.e); }
MC_LV.forEach(([k,nm],L)=>{ Object.keys(MC_G).forEach(g=>{ const P=MC_G[g][1].filter(x=>x[0]<=L&&x[1]>=L); if(!P.length) return; for(let i=0;i<3000;i++) chk(mcMake(mcRng(`${k}${g}${i}`),L,g),nm); });
  const seen={}; let rep=0; const cnt={};
  for(let i=0;i<365;i++){ const iso=new Date(Date.UTC(2026,11,24+i)).toISOString().slice(0,10), Q=mcSet(`${iso}|${k}`,L,mcDayNo(iso)); Q.forEach(q=>{ chk(q,nm); if(i-(seen[q.q]??-99)<30) rep++; seen[q.q]=i; cnt[q.k]=(cnt[q.k]||0)+1; }); if(new Set(Q.map(q=>q.k)).size<3) err('একঘেয়ে',nm,i); }
  console.log(nm,'এক বছরের ১৪৬০ প্রশ্নে ৩০ দিনের মধ্যে হুবহু ফিরে আসা',rep,JSON.stringify(cnt)); });
console.log('যাচাই',n,'ভুল',bad); process.exit(bad?1:0);
