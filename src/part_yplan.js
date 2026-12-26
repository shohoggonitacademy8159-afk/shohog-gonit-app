/* ===== বার্ষিক পরীক্ষা রুটিন =====
   প্রতিটি বিষয়ের পুরো বছরের পরীক্ষা একটি ডকুমেন্টে: syllabus/yplan_<কোর্স> {type:'yplan', course, pub, cfg, rows:[{d:'YYYY-MM-DD',u:['1.1',…],p:'1'|'r'|'2'|'R',f:1}]}
   (প্রতি পরীক্ষায় আলাদা ডকুমেন্ট নয় — শিক্ষার্থীর ফোনে Firestore পড়ার খরচ বাড়ে না)। examsFor() এগুলোকে দৈনিক পরীক্ষার মতোই দেখায়,
   একই দিনে 'routines'-এ হাতে লেখা রুটিন থাকলে সেটাই চলে। শুক্রবারের রিভিশন আগের মতো নিজে থেকে।
   পর্ব: 1 = প্রথম ভাগ, r = প্রথম ভাগের রিভিশন, 2 = দ্বিতীয় ভাগ, R = শেষ রিভিশন (ঐচ্ছিক)। */
const YP_PH={1:'প্রথম ভাগের সিলেবাস',r:'রিভিশন পরীক্ষা',2:'দ্বিতীয় ভাগের সিলেবাস',R:'শেষ রিভিশন'};
const YP_WD=[[6,'শনি'],[0,'রবি'],[1,'সোম'],[2,'মঙ্গল'],[3,'বুধ'],[4,'বৃহঃ']];
/* শাখা: পাটিগণিত, বীজগণিত, জ্যামিতি, তথ্য-উপাত্ত… — প্রতি সপ্তাহে ভিন্ন শাখা মিশিয়ে পরীক্ষা বসে */
const YP_STR={p5:[[1,2,3,4,5,6,7],[8,9],[10]],c6:[[1,2,3],[4,5],[6,7],[8]],c7:[[1,2,3],[4,5,6,7],[8,9,10],[11]],c8:[[1,2,3],[4,5,6,7],[8,9,10],[11]],
  c9:[[1,2,3,4,5,11,12,13],[6,7,8,14,15],[9,10,16],[17]],c9h:[[1,2,5,6,7,9,10],[3,4,11,12,13],[8],[14]]};
YP_STR.c10=YP_STR.c9; YP_STR.c10h=YP_STR.c9h;
/* ৬ষ্ঠ: বীজগণিতের আগে পূর্ণসংখ্যা লাগে, তাই ১ → ৩ → ৪ এক সারিতে; ভগ্নাংশের অংশ (1.4–1.6) দ্বিতীয় ভাগে। তথ্য-উপাত্ত দুই ভাগেই */
const YP_HALF={c6:{t1:['1.1','1.2','1.3','3','4','6','8'],t2:['1.4','1.5','1.6','2','5','7','8'],s1:[[1,3,4],[6],[8]]},
  c7:{t1:['1','2','4','8','9','11'],t2:['3','5','6','7','10','11']}, c8:{t1:['1','2','4','8','11'],t2:['3','5','6','7','9','10','11']}};
const YP_ONE={c10:['01-02','02-18','02-20','03-11'],c10h:['01-02','02-18','02-20','03-11'],h12:['01-02','04-29','05-01','06-03']};   /* এ বছরের এসএসসি/এইচএসসি: এক ভাগেই পুরো সিলেবাস */
const ypId=cid=>'yplan_'+cid;
const ypChs=cid=>COURSES[cid].chapters.map((_,i)=>i+1).filter(c=>!chHid(cid,c)&&unitPool(cid,{ch:c,ex:null}).length);
/* অধ্যায়ের অংশগুলো (কম প্রশ্নের অনুশীলনী আগেরটির সাথে জোড়া) */
function ypGroups(cid,ch,only){ const xs=exList(cid,ch).filter(x=>!only||only.includes(x)); if(!xs.length) return only?[]:[[String(ch)]];
  const G=[]; let cur=[],n=0; xs.forEach(x=>{ cur.push(x); n+=unitPool(cid,{ch,ex:x}).length; if(n>=20){ G.push(cur); cur=[]; n=0; } });
  if(cur.length){ if(G.length) G[G.length-1].push(...cur); else return [[String(ch)]]; } return G; }
function ypSt(cid){ const c=COURSES[cid]; if(YP_STR[cid]) return YP_STR[cid];
  if(c.cqGrp) return c.cqGrp.map(([a,b])=>Array.from({length:b-a+1},(_,i)=>a+i)); return [c.chapters.map((_,i)=>i+1)]; }
function ypDays(cid){ if(cid==='c10'||cid==='c10h') return [[6,0,1,2,3,4],[6,0,1,2,3,4]]; if(cid==='h11'||cid==='h12') return [[6,1,3],[6,1,3]];
  const A=[[6,2],[6,1,3]],B=[[0,3],[0,2,4]],C=[[1,4],[1,4,6]]; return ({c9h:B,c9b1:C,c9b:B,c9e1:A,c9e:C})[cid]||(/s$/.test(cid)?B:/e1$/.test(cid)?C:/e$/.test(cid)?B:A); }
function ypDefCfg(cid){ const n=new Date(), y=n.getFullYear()+(n.getMonth()>=10?1:0), A=ypChs(cid), [wd,wr]=ypDays(cid), base={wd:wd.slice(),wr:wr.slice(),off:[]};
  if(YP_ONE[cid]){ const [a,b,c,d]=YP_ONE[cid].map(x=>`${y}-${x}`); return Object.assign(base,{a1:a,b1:b,ar:c,br:d,a2:'',b2:'',aR:'',bR:'',t1:A.map(String),t2:[]}); }
  let t1,t2; const H=YP_HALF[cid];
  if(H){ t1=H.t1.slice(); t2=H.t2.slice(); } else { t1=[]; ypSt(cid).forEach(s=>{ const L=s.filter(c=>A.includes(c)); t1.push(...L.slice(0,Math.ceil(L.length/2))); }); t2=A.filter(c=>!t1.includes(c)).map(String); t1=t1.map(String);
    if(!t2.length) t2=t1.slice(); }
  return Object.assign(base,{a1:`${y}-01-09`,b1:`${y}-04-30`,ar:`${y}-05-01`,br:`${y}-05-31`,a2:`${y}-06-15`,b2:`${y}-11-30`,aR:'',bR:'',t1,t2}); }
const ypOk=d=>/^\d{4}-\d{2}-\d{2}$/.test(String(d||''))&&!isNaN(parseD(d));
const ypOffDay=(cfg,k)=>(cfg.off||[]).some(o=>ypOk(o.a)&&k>=o.a&&k<=(ypOk(o.b)?o.b:o.a));
function ypSlots(cfg,a,b,wd){ const out=[]; if(!ypOk(a)||!ypOk(b)) return out; for(let d=parseD(a),i=0;i<400;i++,d=addD(d,1)){ const k=isoD(d); if(k>b) break; if(d.getDay()!==5&&wd.includes(d.getDay())&&!ypOffDay(cfg,k)) out.push(k); } return out; }
/* ভাগে থাকা অধ্যায় → {ch, G:[[অংশ]…], all} */
function ypItems(cid,t){ const A=ypChs(cid); return A.map(ch=>{ const full=t.includes(String(ch)), xs=exList(cid,ch).filter(x=>t.includes(x)); if(!full&&!xs.length) return null;
  const all=full||xs.length===exList(cid,ch).length; return {ch,all,G:ypGroups(cid,ch,all?null:xs)}; }).filter(Boolean); }
const ypWhole=it=>it.all?[String(it.ch)]:it.G.flat();
function ypSess(it,d){ const n=it.G.length, chunk=k=>Array.from({length:k},(_,i)=>it.G.slice(Math.floor(i*n/k),Math.floor((i+1)*n/k)).flat());
  if(n===1) return Array.from({length:d},()=>it.G[0]); if(d===n) return it.G.slice(); if(d<n) return d>=3?[...chunk(d-1),ypWhole(it)]:d===1?[ypWhole(it)]:chunk(d);
  const out=[], r=d-1; it.G.forEach((g,i)=>{ const c=Math.floor((i+1)*r/n)-Math.floor(i*r/n); for(let k=0;k<c;k++) out.push(g); }); out.push(ypWhole(it)); return out; }
function ypLearn(cid,items,N,str){ if(!items.length||!N) return [];
  if(N<items.length){ const o=[]; for(let i=0;i<N;i++) o.push(items.slice(Math.floor(i*items.length/N),Math.floor((i+1)*items.length/N)).flatMap(ypWhole)); return o; }
  /* প্রতি অনুশীলনীতে সর্বোচ্চ ২টি + পুরো অধ্যায়ে ১টি; বাকি দিন (অন্তত ৬ ভাগের ১ ভাগ) সব শাখার মিশ্র পরীক্ষা */
  const w=items.map(x=>1+x.G.length), cap=items.map(x=>2*x.G.length+1), M=Math.min(N-items.length,Math.max(Math.round(N/6),N-cap.reduce((a,b)=>a+b,0))), K=N-M, b=items.map(()=>1);
  for(let k=K-items.length;k>0;k--){ let j=-1; w.forEach((x,i)=>{ if(b[i]<cap[i]&&(j<0||x/(b[i]+.5)>w[j]/(b[j]+.5))) j=i; }); if(j<0) break; b[j]++; }
  const by=new Map(items.map((x,i)=>[x.ch,ypSess(x,b[i])])), used=new Set(), Q=str.map(s=>s.filter(c=>by.has(c)&&!used.has(c)&&used.add(c)).flatMap(c=>by.get(c).map(u=>({c,u}))));
  const more=items.filter(x=>!used.has(x.ch)).flatMap(x=>by.get(x.ch).map(u=>({c:x.ch,u}))); if(more.length) Q.push(more);
  const L=Q.filter(x=>x.length), p=L.map(()=>0), out=[], mix=new Set(Array.from({length:M},(_,j)=>Math.round((j+1)*N/M)-1)), cov=L.map(()=>new Map()); let last=-1, mn=0, run=0;
  while(out.length<N){ const c=L.map((x,i)=>[(p[i]+.5)/x.length,i]).filter(([,i])=>p[i]<L[i].length).sort((x,y)=>x[0]-y[0]);
    if((mix.has(out.length)&&out.length&&(L.length===1||cov.filter(m=>m.size).length>1))||!c.length){ mn++; const g=cov.flatMap(m=>{ const a=[...m.keys()]; if(!a.length) return []; if(L.length===1) return mn%2?a.slice(-2):[...new Set([a[(mn>>1)%a.length],a[a.length-1]])]; return [mn%2?a[a.length-1]:a[(mn>>1)%a.length]]; });
      out.push(g.sort((x,y)=>x-y).flatMap(ch=>{ const u=new Set(cov.flatMap(m=>m.has(ch)?[...m.get(ch)]:[])), it=items.find(x=>x.ch===ch); return u.has(String(ch))||(it.all&&it.G.flat().every(x=>u.has(x)))?[String(ch)]:it.G.flat().filter(x=>u.has(x)); })); continue; }
    let k=c[0][1]; if(k===last&&c[1]&&(run>1||!p[c[1][1]]||c[1][0]-c[0][0]<.25)) k=c[1][1]; run=k===last?run+1:1; const x=L[k][p[k]++]; if(!cov[k].has(x.c)) cov[k].set(x.c,new Set()); x.u.forEach(v=>cov[k].get(x.c).add(v)); out.push(x.u); last=k; }
  return out; }
/* রিভিশন: প্রতি পরীক্ষায় সব শাখা থেকে পালা করে অধ্যায়; শেষের দুটি পুরো ভাগের উপর */
function ypRev(items,N,str){ if(!items.length||!N) return []; const S2=str.map(s=>items.filter(x=>s.includes(x.ch))).filter(x=>x.length), more=items.filter(x=>!str.some(s=>s.includes(x.ch))); if(more.length) S2.push(more);
  const full=N>=4?2:1, out=[]; for(let i=0;i<N-full;i++){ let g;
    if(S2.length>1) g=S2.map((s,j)=>s[(i+Math.floor(i/s.length)*j)%s.length]); else { const L=S2[0], z=Math.min(L.length,Math.max(2,Math.ceil(L.length/4))); g=Array.from({length:z},(_,j)=>L[(i*z+j)%L.length]); }
    out.push({u:g.sort((a,b)=>a.ch-b.ch).flatMap(ypWhole)}); }
  for(let i=0;i<full;i++) out.push({u:items.flatMap(ypWhole),f:1}); return out; }
function ypBuild(cid,cfg){ const rows=[], H=YP_HALF[cid]||{}, str=ypSt(cid), I1=ypItems(cid,cfg.t1), I2=ypItems(cid,cfg.t2);
  const put=(s,L,p)=>s.forEach((d,i)=>{ const x=L[i]; if(!x) return; rows.push(Array.isArray(x)?{d,u:x,p}:Object.assign({d,u:x.u,p},x.f?{f:1}:{})); });
  let s=ypSlots(cfg,cfg.a1,cfg.b1,cfg.wd); put(s,ypLearn(cid,I1,s.length,H.s1||str),'1');
  s=ypSlots(cfg,cfg.ar,cfg.br,cfg.wr); put(s,ypRev(I1,s.length,str),'r');
  s=ypSlots(cfg,cfg.a2,cfg.b2,cfg.wd); { const L=ypLearn(cid,I2,s.length,str); if(L.length>I2.length+2) L[L.length-1]={u:I2.flatMap(ypWhole),f:1}; put(s,L,'2'); }
  if(ypOk(cfg.aR)&&ypOk(cfg.bR)){ const J=ypItems(cid,[...new Set([...cfg.t1,...cfg.t2])]); s=ypSlots(cfg,cfg.aR,cfg.bR,cfg.wr); put(s,ypRev(J,s.length,str),'R'); }
  const sn=new Set(); return rows.filter(r=>!sn.has(r.d)&&sn.add(r.d)).sort((a,b)=>a.d<b.d?-1:1); }
/* পরীক্ষার সিলেবাসের লেখা */
function ypTxt(cid,r){ const by=new Map(); r.u.map(valUnit).forEach(u=>{ if(!by.has(u.ch)) by.set(u.ch,[]); if(u.ex) by.get(u.ch).push(u.ex); });
  if(r.f) return r.p==='R'?'পুরো বইয়ের সিলেবাস':YP_ONE[cid]?'সম্পূর্ণ সিলেবাস':r.p==='2'?'দ্বিতীয় ভাগের সম্পূর্ণ সিলেবাস':'প্রথম ভাগের সম্পূর্ণ সিলেবাস';
  const T=by.size>2, C=COURSES[cid], num=(ch,x)=>C.lessons?String((C.lessons[x]||[x])[0]).replace(/^পাঠ\s*/,''):exName(x);
  return [...by].map(([ch,xs])=>`${isEnx(cid)?'Topic '+ch:'অধ্যায় '+bn(ch)}: ${C.chapters[ch-1]}${xs.length?` (${C.lessons?'পাঠ':unitWord(cid)} ${xs.map(x=>num(ch,x)).join(', ')})`:''}`).join(T?'; ':' + '); }
/* প্রকাশিত রুটিন → দৈনিক পরীক্ষার সারি (ROUT-এর মতো গঠন); ডকুমেন্ট না বদলালে আবার হিসাব হয় না */
const YP_CACHE=new WeakMap();
function ypRows(cid){ const r=SYL[ypId(cid)]; if(!r||r.type!=='yplan'||!r.pub||!Array.isArray(r.rows)) return [];
  let c=YP_CACHE.get(r); if(!c){ const n=COURSES[cid].chapters.length; c=r.rows.filter(x=>x&&ypOk(x.d)&&Array.isArray(x.u)&&x.u.length).map(x=>{ const u=x.u.map(String).filter(v=>+exCh(v)>=1&&+exCh(v)<=n); return {course:cid,date:x.d,units:u.map(valUnit),syllabus:ypTxt(cid,{u,p:x.p,f:x.f}),rev:x.p==='r'||x.p==='R'?1:0,_yp:1}; }).filter(x=>x.units.length); YP_CACHE.set(r,c); }
  return c; }
/* রুটিনের সপ্তাহের শুক্রবার: পর্ব শেষ হয়ে গেলে বা ছুটিতে পড়লে বাদ */
function ypFriOk(cid,fri){ const r=SYL[ypId(cid)], c=r&&r.cfg; if(!c) return true; if(ypOffDay(c,fri)) return false; const e=[c.br,c.b1].filter(ypOk).sort().pop()||'', z=[c.bR,c.b2].filter(ypOk).sort().pop()||'';
  if(!z) return !e||fri<=e; const s=[c.a2,c.aR].filter(ypOk).sort()[0]||''; return fri<=e||(fri>=s&&fri<=z); }

/* ---------- অ্যাডমিন পাতা ---------- */
const YP_GRP=[['৬ষ্ঠ শ্রেণি',/^c6/],['৭ম শ্রেণি',/^c7/],['৮ম শ্রেণি',/^c8/],['৫ম শ্রেণি',/^p5/],['নবম / নবম-দশম',/^c9/],['দশম (এসএসসি)',/^c10/],['একাদশ-দ্বাদশ',/^h1/]];
const YP_ALL678=()=>OFFER_IDS().filter(k=>/^c[678]/.test(k));
const ypDoc=cid=>{ const r=SYL[ypId(cid)]; return r&&r.type==='yplan'?r:null; };
const ypClone=x=>JSON.parse(JSON.stringify(x));
function ypLoad(cid){ const r=ypDoc(cid), cfg=Object.assign(ypDefCfg(cid),r&&r.cfg?ypClone(r.cfg):{}); S.yp={cid,cfg,rows:r&&Array.isArray(r.rows)?ypClone(r.rows):ypBuild(cid,cfg),dirty:!r,stale:false,ed:-1,mo:'',arm:'',busy:false}; return S.yp; }
const ypInit=()=>S.yp||ypLoad('c6');
function ypBad(rows){ const n={}; rows.forEach(r=>n[r.d]=(n[r.d]||0)+1); return rows.map(r=>!ypOk(r.d)?'তারিখ নেই':n[r.d]>1?'এই তারিখে দুটি পরীক্ষা':parseD(r.d).getDay()===5?'শুক্রবারে সাপ্তাহিক রিভিশন থাকে':!r.u.length?'সিলেবাস দেওয়া হয়নি':''); }
const ypStat=cid=>{ const r=ypDoc(cid); return !r?'':r.pub?'pub':'dr'; };
function ypPhase(cfg,d){ return ypOk(cfg.aR)&&d>=cfg.aR?'R':ypOk(cfg.a2)&&d>=cfg.a2?'2':ypOk(cfg.ar)&&d>=cfg.ar?'r':'1'; }
function ypChips(yp){ const cid=yp.cid, C=COURSES[cid], c=yp.cfg, st=(v,ch)=>{ const a=c.t1.includes(v)||c.t1.includes(ch), b=c.t2.includes(v)||c.t2.includes(ch); return a&&b?3:a?1:b?2:0; };
  const L={0:'বাদ',1:'১ম ভাগ',2:'২য় ভাগ',3:'দুই ভাগেই'}, one=!!YP_ONE[cid];
  return `<div class="yp-chs">${ypChs(cid).map(ch=>{ const xs=C.lessons?[]:exList(cid,ch), v=String(ch), s=xs.map(x=>st(x,v)), z=xs.length?(s.every(k=>k===s[0])?s[0]:9):st(v,v);
    return `<div class="yp-ch"><button type="button" class="yp-c k${z}" data-ypch="${v}"><b>${bn(ch)}. ${esc(C.chapters[ch-1])}</b><i>${z===9?'মিশ্র':one&&z===1?'আছে':L[z]}</i></button>${xs.length?`<div class="yp-xs">${xs.map((x,i)=>`<button type="button" class="yp-x k${s[i]}" data-ypch="${x}" aria-label="${unitWord(cid)} ${exName(x)}: ${L[s[i]]}">${exName(x)}</button>`).join('')}</div>`:''}</div>`; }).join('')}</div>`; }
function vYplan(){ if(!CAN_EDIT) return `<div class="screen">${backTop('🗓️ বার্ষিক পরীক্ষা রুটিন','admin')}<div class="empty">শুধু অ্যাডমিন।</div></div>`;
  const yp=ypInit(), cid=yp.cid, C=COURSES[cid], c=yp.cfg, bad=ypBad(yp.rows), nb=bad.filter(Boolean).length, st=ypStat(cid), one=!!YP_ONE[cid], today=todayISO();
  const df=(k,l)=>`<div class="field"><label for="yp_${k}">${l}</label><input class="input" type="date" id="yp_${k}" data-ypd="${k}" value="${esc(c[k]||'')}"></div>`;
  const wdr=(k,l)=>`<div class="field"><span class="yp-l">${l}</span><div class="yp-wd">${YP_WD.map(([d,n])=>`<button type="button" class="yp-x ${c[k].includes(d)?'k1':'k0'}" aria-pressed="${c[k].includes(d)}" data-ypwd="${k}|${d}">${n}</button>`).join('')}</div></div>`;
  const ms=[...new Set(yp.rows.map(r=>String(r.d).slice(0,7)))], mo=ms.includes(yp.mo)?yp.mo:(ms.find(m=>m>=today.slice(0,7))||ms[0]||'');
  const all=YP_ALL678(), np=all.filter(k=>ypStat(k)==='pub').length;
  const row=(r,i)=>{ const d=ypOk(r.d)?parseD(r.d):null, ed=yp.ed===i;
    return `<li class="sp-day ${r.p==='r'||r.p==='R'?'rev':''} ${bad[i]?'yp-bad':''}"><div class="sp-body"><div class="sp-dh"><b>${d?bn(d.getDate())+' '+MONN[d.getMonth()]:'তারিখ দিন'}</b><span>${d?DAYN[d.getDay()]:''}</span>${r.p==='r'||r.p==='R'?'<em>রিভিশন</em>':''}</div>
      <p class="yp-t">${esc(r.u.length?ypTxt(cid,r):'সিলেবাস দেওয়া হয়নি')}</p>${bad[i]?`<p class="error" style="margin:2px 0 0">⚠ ${bad[i]}</p>`:''}
      ${ed?`<div class="yp-ed"><div class="field"><label for="ypRd">পরীক্ষার তারিখ</label><input class="input" type="date" id="ypRd" data-yprd="${i}" value="${esc(r.d)}"></div>
        <button type="button" class="btn outline" data-ypflow="${i}">↧ এর পরের পরীক্ষাগুলোও এই তারিখ থেকে সাজাও</button>
        ${unitChips(cid,r.u,'yprm',i)}<select class="input" data-ypadd="${i}" aria-label="অধ্যায় বা ${unitWord(cid)} যোগ"><option value="">+ অধ্যায়/${unitWord(cid)} যোগ</option>${unitOptions(cid,'')}</select>
        <button type="button" class="link del" data-ypdel="${i}">এই পরীক্ষা মুছুন</button></div>`:''}</div>
      <button type="button" class="yp-e" data-yped="${i}" aria-expanded="${ed}">${ed?'বন্ধ':'বদলান'}</button></li>`; };
  return `<div class="screen sp yp">${backTop('🗓️ বার্ষিক পরীক্ষা রুটিন','admin')}
    <section class="admin yp-bulk"><b>৬ষ্ঠ–৮ম শ্রেণির সব বিষয় একসাথে</b><p class="muted" style="margin:0;font-size:14px">${bn(all.length)}টি বিষয়ের মধ্যে ${bn(np)}টি প্রকাশিত। প্রকাশ চাপলে বাকিগুলোর রুটিন শিক্ষার্থীদের অ্যাপে চলে যাবে; পরেও যেকোনো তারিখ বদলানো যাবে।</p>
      <button class="btn" data-ypall ${yp.busy||np===all.length?'disabled':''}>${yp.busy?'প্রকাশ হচ্ছে…':np===all.length?'✓ সব প্রকাশিত':yp.arm==='all'?'নিশ্চিত? আবার চাপুন':`বাকি ${bn(all.length-np)}টি একসাথে প্রকাশ কর`}</button></section>
    <div class="field"><label for="ypCid">শ্রেণি ও বিষয়</label><select class="input" id="ypCid" data-ypcid>${YP_GRP.map(([g,re])=>{ const L=OFFER_IDS().filter(k=>re.test(k)); return L.length?`<optgroup label="${g}">${L.map(k=>`<option value="${k}" ${k===cid?'selected':''}>${esc(COURSES[k].name)} · ${esc(COURSES[k].subj||'')}${ypStat(k)==='pub'?' ✓ প্রকাশিত':ypStat(k)==='dr'?' (খসড়া)':''}</option>`).join('')}</optgroup>`:''; }).join('')}</select></div>
    <div class="sp-head"><b>${esc(C.name)} · ${esc(C.subj||'')}</b><small>${bn(yp.rows.length)}টি পরীক্ষা + প্রতি শুক্রবার সাপ্তাহিক রিভিশন</small>
      <p class="sp-start">${st==='pub'?'✅ প্রকাশিত — শিক্ষার্থীরা দেখছে':st==='dr'?'⏸ প্রকাশ বন্ধ — শিক্ষার্থীরা দেখছে না':'📝 তৈরি আছে, এখনো প্রকাশ হয়নি'}${st&&yp.dirty?' · <b>বদলেছেন, প্রকাশ চাপলে কার্যকর হবে</b>':''}</p></div>
    <details class="yp-set" ${yp.setOpen?'open':''}><summary data-ypset>⚙️ তারিখ, দিন ও সিলেবাস ভাগ</summary><div class="yp-in">
      <b class="yp-l">${one?'পুরো সিলেবাস':'প্রথম ভাগ (অর্ধেক সিলেবাস)'}</b><div class="yp-2">${df('a1','শুরু')}${df('b1','শেষ')}</div>
      <b class="yp-l">রিভিশন পরীক্ষা</b><div class="yp-2">${df('ar','শুরু')}${df('br','শেষ')}</div>
      ${one?'':`<b class="yp-l">দ্বিতীয় ভাগ (বাকি সিলেবাস)</b><div class="yp-2">${df('a2','শুরু')}${df('b2','শেষ')}</div>
      <b class="yp-l">পুরো বইয়ের শেষ রিভিশন (ঐচ্ছিক, ফাঁকা রাখা যায়)</b><div class="yp-2">${df('aR','শুরু')}${df('bR','শেষ')}</div>`}
      ${wdr('wd','পরীক্ষার দিন')}${wdr('wr','রিভিশনের সময় পরীক্ষার দিন')}
      <div class="field"><span class="yp-l">ছুটি (এই দিনগুলোতে পরীক্ষা বসবে না)</span>${(c.off||[]).map((o,i)=>`<div class="yp-2 yp-off"><input class="input" type="date" data-ypoff="${i}|a" value="${esc(o.a||'')}" aria-label="ছুটি শুরু"><input class="input" type="date" data-ypoff="${i}|b" value="${esc(o.b||'')}" aria-label="ছুটি শেষ"><button type="button" class="link del" data-ypoffx="${i}" aria-label="ছুটি বাদ দিন">×</button></div>`).join('')}<button type="button" class="btn outline" data-ypoffadd>+ ছুটি যোগ</button></div>
      <div class="field"><span class="yp-l">কোন অধ্যায় কোন ভাগে — চাপলে বদলাবে</span>${ypChips(yp)}</div>
      <button class="btn" data-ypgen>${yp.arm==='gen'?'হাতে বদলানো তারিখ মুছে যাবে — নিশ্চিত?':'এই সেটিং দিয়ে রুটিন সাজাও'}</button>
      <p class="muted" style="margin:0;font-size:13px">যে পরীক্ষাগুলোর দিন পার হয়ে গেছে, সেগুলো বদলাবে না।</p></div></details>
    ${yp.stale?'<div class="hub-banner">সেটিং বদলেছেন। "এই সেটিং দিয়ে রুটিন সাজাও" চাপলে নিচের তালিকায় আসবে।</div>':''}
    <div class="yp-mo">${ms.map(m=>`<button type="button" class="yp-x ${m===mo?'k1':'k0'}" data-ypmo="${m}">${MONN[+m.slice(5)-1]||'তারিখহীন'}${yp.rows.some((r,i)=>bad[i]&&String(r.d).slice(0,7)===m)?' ⚠':''}</button>`).join('')}</div>
    <ol class="sp-days">${yp.rows.map((r,i)=>String(r.d).slice(0,7)===mo?row(r,i):'').join('')||'<div class="empty">কোনো পরীক্ষা নেই। সেটিং থেকে তারিখ দেখে রুটিন সাজান।</div>'}</ol>
    <button class="btn outline" data-ypnew>+ এই মাসে একটি পরীক্ষা যোগ</button>
    <div class="error" role="alert">${nb?`${bn(nb)}টি পরীক্ষায় ⚠ চিহ্ন আছে, ঠিক করে প্রকাশ করুন।`:''}</div>
    <button class="btn" data-yppub ${yp.busy||nb||!yp.rows.length||(st==='pub'&&!yp.dirty)?'disabled':''}>${yp.busy?'প্রকাশ হচ্ছে…':st==='pub'?(yp.dirty?'✅ পরিবর্তন প্রকাশ কর':'✓ প্রকাশিত আছে'):'✅ এই রুটিন প্রকাশ কর'}</button>
    ${st==='pub'?`<button class="btn ghost" data-ypoffpub ${yp.busy?'disabled':''}>${yp.arm==='off'?'নিশ্চিত? শিক্ষার্থীরা আর দেখবে না':'প্রকাশ বন্ধ কর'}</button>`:''}</div>`; }
const ypTouch=yp=>{ yp.dirty=true; yp.arm=''; };
function ypSort(yp,keep){ const o=keep!=null?yp.rows[keep]:null; yp.rows.sort((a,b)=>String(a.d)<String(b.d)?-1:String(a.d)>String(b.d)?1:0); if(o){ yp.ed=yp.rows.indexOf(o); yp.mo=String(o.d).slice(0,7); } }
async function ypSave(cid,cfg,rows,pub){ const doc={type:'yplan',course:cid,pub:!!pub,cfg:ypClone(cfg),rows:rows.map(r=>Object.assign({d:r.d,u:r.u.map(String),p:r.p||'1'},r.f?{f:1}:{})),updatedAt:new Date().toISOString()};
  await DB.collection('syllabus').doc(ypId(cid)).set(doc); SYL[ypId(cid)]=Object.assign({id:ypId(cid)},doc); }
async function ypRun(fn,ok){ const yp=ypInit(); if(!DB){ toast('ইন্টারনেট ও অ্যাডমিন লগইন দেখুন'); return; } yp.busy=true; yp.arm=''; render();
  try{ await fn(yp); toast(ok); }catch(e){ toast(e&&e.code==='permission_denied'?'প্রকাশের অনুমতি নেই — অ্যাডমিন লগইন করুন':'প্রকাশ হয়নি — ইন্টারনেট দেখে আবার চাপুন'); }
  (S.yp||yp).busy=false; render(); }
/* একটি সেটিং দিয়ে সাজানো; পার হওয়া দিনের প্রকাশিত পরীক্ষা অক্ষত থাকে */
function ypRegen(yp){ const r=ypDoc(yp.cid), t=todayISO(), old=r&&r.pub?ypClone(r.rows).filter(x=>x.d<=t):[]; yp.rows=[...old,...ypBuild(yp.cid,yp.cfg).filter(x=>!old.length||x.d>t)]; yp.ed=-1; yp.mo=''; yp.stale=false; ypTouch(yp); }
function ypClick(t){ const D=t.dataset, has=k=>t.hasAttribute(k); if(S.view!=='yplan'||!CAN_EDIT) return false; const yp=ypInit(), arm=k=>{ if(yp.arm===k) return true; yp.arm=k; render(); return false; };
  if(has('data-ypall')){ if(!arm('all')) return true; const L=YP_ALL678().filter(k=>ypStat(k)!=='pub');
    ypRun(async()=>{ for(const k of L){ const r=ypDoc(k), cur=k===yp.cid&&!yp.stale&&!ypBad(yp.rows).some(Boolean)?yp:null, cfg=cur?cur.cfg:r?r.cfg:ypDefCfg(k); await ypSave(k,cfg,cur?cur.rows:r?r.rows:ypBuild(k,cfg),true); } ypLoad(yp.cid); },`${bn(L.length)}টি বিষয়ের রুটিন প্রকাশ হয়েছে`); return true; }
  if(has('data-yppub')){ if(ypBad(yp.rows).some(Boolean)) return true; ypRun(async()=>{ await ypSave(yp.cid,yp.cfg,yp.rows,true); yp.dirty=false; },'রুটিন প্রকাশ হয়েছে'); return true; }
  if(has('data-ypoffpub')){ if(!arm('off')) return true; const r=ypDoc(yp.cid); ypRun(async()=>{ await ypSave(yp.cid,r.cfg,r.rows,false); yp.dirty=true; },'প্রকাশ বন্ধ হয়েছে'); return true; }
  if(has('data-ypset')){ setTimeout(()=>{ const d=t.closest('details'); if(d) yp.setOpen=d.open; },0); return false; }
  if(D.ypwd){ const [k,d]=D.ypwd.split('|'), a=yp.cfg[k], i=a.indexOf(+d); if(i>=0){ if(a.length===1){ toast('অন্তত একটি দিন রাখুন'); return true; } a.splice(i,1); } else a.push(+d); yp.stale=true; ypTouch(yp); render(); return true; }
  if(D.ypch){ const v=D.ypch, c=yp.cfg, cid=yp.cid, ch=String(exCh(v)), one=!!YP_ONE[cid], xs=COURSES[cid].lessons?[]:exList(cid,+ch);
    ['t1','t2'].forEach(k=>{ if(xs.length&&c[k].includes(ch)) c[k]=c[k].filter(x=>x!==ch).concat(xs.filter(x=>!c[k].includes(x))); });   /* পুরো অধ্যায় → অনুশীলনী ধরে, যাতে আলাদা বদলানো যায় */
    const T=v===ch&&xs.length?xs:[v], a=T.every(x=>c.t1.includes(x)), b=T.every(x=>c.t2.includes(x)), s=a&&b?3:a?1:b?2:0, nx=one?(s?0:1):[1,2,3,0][s];
    [['t1',nx&1],['t2',nx&2]].forEach(([k,on])=>{ c[k]=c[k].filter(x=>!T.includes(x)); if(on) c[k].push(...T); });
    yp.stale=true; ypTouch(yp); render(); return true; }
  if(has('data-ypoffadd')){ yp.cfg.off=(yp.cfg.off||[]).concat({a:'',b:''}); render(); return true; }
  if(D.ypoffx!==undefined){ yp.cfg.off.splice(+D.ypoffx,1); yp.stale=true; ypTouch(yp); render(); return true; }
  if(has('data-ypgen')){ const c=yp.cfg, E=[['a1','b1'],['ar','br'],['a2','b2'],['aR','bR']].map(([a,b])=>c[a]||c[b]?[c[a],c[b]]:null).filter(Boolean);
    if(E.some(([a,b])=>!ypOk(a)||!ypOk(b)||a>b)){ toast('শুরু ও শেষের তারিখ ঠিক করুন'); return true; } for(let i=1;i<E.length;i++) if(E[i][0]<=E[i-1][1]){ toast('একটি ভাগ শেষ হওয়ার পর পরেরটি শুরু হবে — তারিখ দেখুন'); return true; }
    if(yp.hand&&!arm('gen')) return true; ypRegen(yp); yp.hand=false; toast('রুটিন সাজানো হয়েছে — দেখে প্রকাশ করুন'); render(); return true; }
  if(D.ypmo){ yp.mo=D.ypmo; yp.ed=-1; render(); return true; }
  if(D.yped!==undefined){ const i=+D.yped; yp.ed=yp.ed===i?-1:i; render(); return true; }
  if(D.ypdel!==undefined){ yp.mo=String(yp.rows[+D.ypdel].d).slice(0,7); yp.rows.splice(+D.ypdel,1); yp.ed=-1; yp.hand=true; ypTouch(yp); render(); return true; }
  if(D.yprm){ const [i,j]=D.yprm.split('|').map(Number); const r=yp.rows[i]; r.u.splice(j,1); delete r.f; yp.hand=true; ypTouch(yp); render(); return true; }
  if(D.ypflow!==undefined){ const i=+D.ypflow, r=yp.rows[i]; if(!ypOk(r.d)) return true; const L=yp.rows.slice(i+1).filter(x=>x.p===r.p), wd=r.p==='r'||r.p==='R'?yp.cfg.wr:yp.cfg.wd, S1=ypSlots(yp.cfg,isoD(addD(parseD(r.d),1)),isoD(addD(parseD(r.d),390)),wd);
    L.forEach((x,k)=>{ x.d=S1[k]; }); yp.hand=true; ypTouch(yp); ypSort(yp,i); const end={1:'b1',r:'br',2:'b2',R:'bR'}[r.p], ov=L.filter(x=>ypOk(yp.cfg[end])&&x.d>yp.cfg[end]).length;
    render(); toast(ov?`পরের ${bn(L.length)}টি সরেছে; ${bn(ov)}টি এই ভাগের শেষ তারিখ পার হয়েছে`:`পরের ${bn(L.length)}টি পরীক্ষার তারিখ সরেছে`); return true; }
  if(has('data-ypnew')){ const ms=yp.mo||String((yp.rows.find(r=>r.d>=todayISO())||yp.rows[0]||{d:todayISO()}).d).slice(0,7); const used=new Set(yp.rows.map(r=>r.d)); let d=parseD(ms+'-01'); for(let k=0;k<31&&(used.has(isoD(d))||d.getDay()===5||isoD(d)<todayISO());k++) d=addD(d,1);
    const r={d:isoD(d),u:[],p:ypPhase(yp.cfg,isoD(d))}; yp.rows.push(r); yp.hand=true; ypTouch(yp); ypSort(yp,yp.rows.length-1); render(); return true; }
  return false; }
function ypChange(t){ const D=t.dataset; if(S.view!=='yplan'||!CAN_EDIT) return false; const yp=ypInit();
  if(t.hasAttribute('data-ypcid')){ if(yp.dirty&&(yp.hand||yp.stale)&&yp.arm!=='cid'){ yp.arm='cid'; toast('এই বিষয়ের পরিবর্তন প্রকাশ করেননি — আবার বেছে নিলে মুছে যাবে'); render(); return true; } ypLoad(t.value); render(); return true; }
  if(D.ypd){ yp.cfg[D.ypd]=t.value; yp.stale=true; ypTouch(yp); render(); return true; }
  if(D.ypoff){ const [i,k]=D.ypoff.split('|'); yp.cfg.off[+i][k]=t.value; yp.stale=true; ypTouch(yp); render(); return true; }
  if(D.yprd!==undefined){ const i=+D.yprd; if(!ypOk(t.value)) return true; yp.rows[i].d=t.value; yp.hand=true; ypTouch(yp); ypSort(yp,i); render(); return true; }
  if(D.ypadd!==undefined){ const r=yp.rows[+D.ypadd], v=t.value; if(v&&!r.u.includes(v)){ r.u.push(v); delete r.f; yp.hand=true; ypTouch(yp); render(); } return true; }
  return false; }
