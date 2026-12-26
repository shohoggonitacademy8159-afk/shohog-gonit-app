/* সমাধান/ব্যাখ্যা দেখানোর সময় প্রতি লাইনে একটি করে ধাপ: "ক = ৩ × ৪ = ১২" → দুই লাইনে; ⇒, ; এবং আলাদা সমীকরণও নতুন লাইনে।
   শুধু দেখানোর নিয়ম — জমা রাখা লেখা বদলায় না, তাই আগের/অ্যাডমিনের সব প্রশ্নেও খাটে। বন্ধনীর ভেতরে কখনো ভাঙে না। */
const ansSteps=(()=>{
  const BNW='[\\u0981-\\u0983\\u0985-\\u09E3\\u09F0-\\u09FF]', MATH='[A-Za-z0-9০-৯∠Δ△√(|½⅓¼−∫Σαβγθ]';
  const REL=/^ (=|≈) /, isOp=t=>/[+×÷/√²³⁴⁵⁶⁷⁸⁹ⁿ·∫Σ∪∩½¼⅓⅔¾^%:]|\S ?− ?\S|\d[A-Za-zπ(]/.test(t.replace(/^[কখগঘ]\) /,''));
  /* বন্ধনীর বাইরের অবস্থানগুলো: d[i]=0 */
  const depth=l=>{ const d=new Uint8Array(l.length+1); let k=0; for(let i=0;i<l.length;i++){ const c=l[i]; if('([{'.includes(c)) k++; d[i]=k; if(')]}'.includes(c)&&k) k--; } return k?null:d; };
  const cut=(l,at)=>{ const o=[]; let p=0; at.forEach(([i,skip])=>{ o.push(l.slice(p,i)); p=i+skip; }); o.push(l.slice(p)); return o.map(x=>x.trim()).filter(Boolean); };
  const hasEq=t=>/[=≈⇒⇔<>≤≥≅]/.test(t);
  function split(l){   /* আলাদা বক্তব্য: ⇒ ; । এবং , */
    const d=depth(l); if(!d) return [l]; const at=[];
    for(let i=1;i<l.length-1;i++){ if(d[i]) continue;
      if(l.startsWith('⇒ ',i)&&l[i-1]===' '&&!/^[কখগঘ]\) *$/.test(l.slice(0,i))) at.push([i,0]);
      else if(l.startsWith('; ',i)) at.push([i,2]);
      else if(l.startsWith('। ',i)&&hasEq(l.slice(0,i))&&hasEq(l.slice(i))) at.push([i+1,1]); }
    return at.length?cut(l,at):[l]; }
  function joins(l){   /* "A = … = ৩, B = … = ৪" / "… এবং …": দুই পাশেই সমীকরণ আর অন্তত একটিতে হিসাব থাকলে */
    const d=depth(l); if(!d) return [l]; const at=[];
    for(let i=1;i<l.length-1;i++) if(!d[i]&&(l.startsWith(', ',i)||l.startsWith(' এবং ',i))) at.push([i,l[i]===','?2:1]);
    if(!at.length) return [l]; const ps=[]; let p=0; at.concat([[l.length,0]]).forEach(([i,s])=>{ ps.push([p,i,s]); p=i+s; });
    const eq=ps.map(([a,b])=>/ [=≈] /.test(l.slice(a,b))), ch=ps.map(([a,b])=>chain(l.slice(a,b)).length>1); if(!ch.some(Boolean)) return [l];
    const c2=[]; for(let j=1;j<ps.length;j++) if(eq[j]&&eq[j-1]&&(ch[j]||ch[j-1])) c2.push(at[j-1]);
    return c2.length?cut(l,c2):[l]; }
  function chain(l){   /* একটি হিসাবের শিকল: প্রথম = এর পরের প্রতিটি = নতুন লাইনে */
    const d=depth(l); if(!d) return [l]; const eq=[];
    for(let i=0;i<l.length-2;i++) if(!d[i]&&REL.test(l.slice(i,i+3))) eq.push(i);
    const head=/^(∴ |⇒ |বা, )?[=≈] /.test(l); if(eq.length+(head?1:0)<2) return [l];
    const at=[]; let st=head?0:-1, run=[];   /* run: একই শিকলের = */
    const flush=()=>{ if(run.length>(head&&run.h?0:1)||run.h&&run.length){ const a=run[0], z=run[run.length-1], e=run.end; if(isOp(l.slice(a,e))) run.slice(run.h?0:1).forEach(i=>at.push([i+1,0])); } run=[]; };
    if(head) run.h=1; run.end=l.length; let prev=head?0:null;
    eq.forEach(i=>{ if(prev!=null){ const seg=l.slice(prev+(prev?3:l.search(/[=≈]/)+2),i); 
        if(/\S: |(বসিয়ে|বসিয়ে|বসালে|হলে|ধরে|নিয়ে|নিয়ে|থেকে|তাই|যেখানে|যখন|সুতরাং|আবার|কারণ)( |$)/.test(seg)||new RegExp('(, |'+BNW+'[.।]? )(∴ )?'+MATH).test(seg.replace(/\s*\([^()]*\)/g,'').replace(/(এর|ও|গুণ|অংশ|গড়|কে) /g,m=>/^(এর|গুণ|অংশ)/.test(m)?'× ':m))){ run.end=i; flush(); } }
      run.push(i); run.end=l.length; prev=i; });
    flush(); return at.length?cut(l,at):[l]; }
  return s=>{ s=String(s==null?'':s); if(!/[=≈⇒]/.test(s)) return s;
    return s.split('\n').map(l=>{ if(!/[=≈⇒]/.test(l)||/ \| |\[\[|^\s*$/.test(l)) return l;
      return split(l).flatMap(joins).flatMap(chain).join('\n'); }).join('\n'); };
})();
