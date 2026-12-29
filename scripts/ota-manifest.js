// স্বয়ংক্রিয় আপডেটের ফাইল-তালিকা: ফোন শুধু বদলানো ফাইলগুলো নামায় (পুরো ২৭ MB নয়)।
// ব্যবহার: node scripts/ota-manifest.js <বান্ডেল ফোল্ডার> <www/ota> <সাইটের ঠিকানা> <বিল্ড নং>
const fs = require('fs'), path = require('path'), zlib = require('zlib'), crypto = require('crypto');
const [dir, out, base, build] = process.argv.slice(2);
fs.mkdirSync(path.join(out, 'f'), { recursive: true });
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
const files = walk(dir).map(f => path.relative(dir, f).split(path.sep).join('/')).sort().map(name => {
  const buf = fs.readFileSync(path.join(dir, name)), file_hash = crypto.createHash('sha256').update(buf).digest('hex');
  if (!/\.(js|html|css|json|svg|txt|xml|webmanifest)$/.test(name) || buf.length < 1024) {
    if (name === 'build.js' || name === 'index.html') { fs.writeFileSync(path.join(out, 'f', file_hash.slice(0, 20)), buf); return { file_name: name, file_hash, download_url: `${base}ota/f/${file_hash.slice(0, 20)}` }; }
    return { file_name: name, file_hash, download_url: base + name.split('/').map(encodeURIComponent).join('/') };
  }
  const br = zlib.brotliCompressSync(buf, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 11, [zlib.constants.BROTLI_PARAM_SIZE_HINT]: buf.length } });
  const n = file_hash.slice(0, 20) + '.br'; fs.writeFileSync(path.join(out, 'f', n), br);
  return { file_name: name + '.br', file_hash, download_url: `${base}ota/f/${n}`, size: br.length };
});
fs.writeFileSync(path.join(out, `m${build}.json`), JSON.stringify({ build: +build, files }));
console.log('ota:', files.length, 'ফাইল;', files.filter(f => f.size).sort((a, b) => b.size - a.size).slice(0, 8).map(f => `${f.file_name} ${Math.round(f.size / 1024)}KB`).join(', '));
