// কাস্টম প্রশ্নপত্র PDF: অ্যাপের ভেতরে তৈরি পাতাগুলো (A4, 794×1123 px) ছবি করে PDF বানায় — বাংলা যুক্তাক্ষর ও গণিত লেখা অ্যাপের মতোই থাকে।
// প্রয়োজনে আলাদা ফাইল (www/pdfgen.js) হিসেবে লোড হয়, তাই অ্যাপ খোলা ধীর হয় না।
import html2canvas from 'html2canvas-pro';
import { jsPDF } from 'jspdf';
import { zlibSync } from 'fflate';
import { Capacitor } from '@capacitor/core';
import { Filesystem, Directory } from '@capacitor/filesystem';
import { Share } from '@capacitor/share';

/* দ্রুত PDF: পাতার ছবি (canvas) সরাসরি ক্ষতিহীনভাবে PDF-এ বসে। আগে jsPDF-এ PNG বানিয়ে আবার খুলে আবার চাপা হতো — মোট সময়ের বেশির ভাগ সেখানেই যেত।
   পাতায় রঙ না থাকলে ধূসর (১ চ্যানেল), থাকলে RGB; চাপানো ব্রাউজারের নিজস্ব CompressionStream-এ (না থাকলে fflate) */
function pixels(cv) {
  const w = cv.width, h = cv.height, buf = cv.getContext('2d').getImageData(0, 0, w, h).data.buffer, v = new Uint32Array(buf), n = w * h;
  let color = false, out = new Uint8Array(n).fill(255);   // বেশির ভাগ বিন্দু সাদা, সেগুলোতে কিছু করতে হয় না
  for (let i = 0; i < n; i++) { const x = v[i]; if (x !== 0xffffffff) { const g = x & 255; if (((x >>> 8) & 255) !== g || ((x >>> 16) & 255) !== g) { color = true; break; } out[i] = g; } }
  if (color) { out = new Uint8Array(n * 3).fill(255); for (let i = 0, q = 0; i < n; i++, q += 3) { const x = v[i]; if (x !== 0xffffffff) { out[q] = x & 255; out[q + 1] = (x >>> 8) & 255; out[q + 2] = (x >>> 16) & 255; } } }
  return { w, h, color, raw: out };
}
async function deflate(u8) {
  if (typeof CompressionStream === 'function') {
    try { return new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer()); } catch (e) { /* নিচের পথে */ }
  }
  return zlibSync(u8, { level: 4 });
}
function buildPdf(imgs) {
  const enc = new TextEncoder(), parts = [], off = []; let len = 0;
  const put = x => { const u = typeof x === 'string' ? enc.encode(x) : x; parts.push(u); len += u.length; };
  const obj = (i, f) => { off[i] = len; put(`${i} 0 obj\n`); f(); put('\nendobj\n'); };
  put('%PDF-1.4\n'); put(new Uint8Array([37, 226, 227, 207, 211, 10]));
  obj(1, () => put('<</Type/Catalog/Pages 2 0 R>>'));
  obj(2, () => put(`<</Type/Pages/Count ${imgs.length}/Kids[${imgs.map((_, i) => `${3 + i * 3} 0 R`).join(' ')}]>>`));
  imgs.forEach((m, i) => {
    const k = 3 + i * 3, c = 'q 595.28 0 0 841.89 0 0 cm /I Do Q';
    obj(k, () => put(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 595.28 841.89]/Resources<</XObject<</I ${k + 2} 0 R>>>>/Contents ${k + 1} 0 R>>`));
    obj(k + 1, () => put(`<</Length ${c.length}>>stream\n${c}\nendstream`));
    obj(k + 2, () => { put(`<</Type/XObject/Subtype/Image/Width ${m.w}/Height ${m.h}/ColorSpace/${m.color ? 'DeviceRGB' : 'DeviceGray'}/BitsPerComponent 8/Filter/FlateDecode/Length ${m.z.length}>>stream\n`); put(m.z); put('\nendstream'); });
  });
  const n = 3 + imgs.length * 3, x = len;
  put(`xref\n0 ${n}\n0000000000 65535 f \n`);
  for (let i = 1; i < n; i++) put(`${String(off[i]).padStart(10, '0')} 00000 n \n`);
  put(`trailer\n<</Size ${n}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF\n`);
  return new Blob(parts, { type: 'application/pdf' });
}
const b64 = blob => new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(String(r.result).split(',')[1]); r.onerror = no; r.readAsDataURL(blob); });

window.SohogPDF = {
  async render(pages, onProgress) {
    const jobs = [];
    for (let i = 0; i < pages.length; i++) {
      const pg = pages[i];
      // ৩ গুণ রেজোলিউশন (প্রায় ২৮৮ dpi), ক্ষতিহীন: লেখার কিনারা ঝাপসা হয় না। শুধু এই পাতাটিই নকল হয় — অ্যাপের বাকি অংশ ও অন্য পাতা বাদ
      const cv = await html2canvas(pg, { scale: 3, backgroundColor: '#ffffff', logging: false, useCORS: true,
        ignoreElements: el => el !== pg && ((el.parentNode === document.body && !el.contains(pg)) || (el.classList && el.classList.contains('qp-page') && !el.contains(pg))) });
      const m = pixels(cv); cv.width = cv.height = 0;
      jobs.push(deflate(m.raw).then(z => { m.raw = null; m.z = z; return m; }));
      if (jobs.length > 1) await jobs[jobs.length - 2];   // একসাথে সর্বোচ্চ দুই পাতার কাঁচা ছবি মেমরিতে
      if (onProgress) onProgress(i + 1, pages.length);
    }
    return { blob: buildPdf(await Promise.all(jobs)) };
  },
  // লেকচার শীট (নিজের নামে): আগে থেকে আঁকা পাতার ছবি (JPEG dataURL) থেকে সরাসরি A4 PDF
  images(list) {
    let pdf = null;
    list.forEach(p => {
      const o = p.w > p.h ? 'l' : 'p';
      if (!pdf) pdf = new jsPDF({ unit: 'pt', format: 'a4', orientation: o, compress: true }); else pdf.addPage('a4', o);
      const W = o === 'p' ? 595.28 : 841.89, H = o === 'p' ? 841.89 : 595.28;
      pdf.addImage(p.data, 'JPEG', 0, 0, W, H, undefined, 'FAST');
    });
    return pdf;
  },
  async save(pdf, name) {
    if (Capacitor.isNativePlatform()) {
      const data = pdf.blob ? await b64(pdf.blob) : pdf.output('datauristring').split(',')[1];
      const safe = name.replace(/[^\wঀ-৿ .-]+/g, ' ').trim() || 'prosnopotro.pdf';
      const r = await Filesystem.writeFile({ path: safe, data, directory: Directory.Cache });
      await Share.share({ title: safe, url: r.uri, dialogTitle: 'PDF সংরক্ষণ বা শেয়ার করুন' });
      return 'shared';
    }
    if (pdf.blob) {
      const u = URL.createObjectURL(pdf.blob), a = document.createElement('a');
      a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 60000);
    } else pdf.save(name);
    return 'downloaded';
  }
};
