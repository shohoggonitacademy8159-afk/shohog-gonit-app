/* প্রশ্নব্যাংক খোলা (src/encjs.py এর উল্টো): base64 → XOR → inflate (fflate, MIT) → JSON → window.SOHOG_* */
function SOHOG_DEC(b){ try{
  var s=atob(b), n=s.length, u=new Uint8Array(n), x=0x5A17C3B9>>>0;
  for(var i=0;i<n;i++){ x^=(x<<13)>>>0; x>>>=0; x^=x>>>17; x^=(x<<5)>>>0; x>>>=0; u[i]=s.charCodeAt(i)^(x&255); }
  var o=JSON.parse(new TextDecoder('utf-8').decode(fflate.inflateSync(u)));
  for(var k in o) window[k]=o[k];
  }catch(e){ console.error('SOHOG_DEC',e); } }
