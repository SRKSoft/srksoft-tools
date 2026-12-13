/* core.js - shared helpers + the engine for FILE tools (drop zone, file list, progress, results).
   A tool script only says WHAT to do:
     Core.start({ each: async file  => ({ blob, name, old, warn }) })   one result per file
     Core.start({ all:  async files => ({ blob, name }) })              one result from all files (e.g. a PDF) */
(() => {
const MAX = 25 * 1048576;                                   // size limit per file: 25 MB
const $ = window.$ = s => document.querySelector(s);
window.kb = n => n < 1048576 ? (n / 1024).toFixed(1) + ' KB' : (n / 1048576).toFixed(2) + ' MB';
window.baseName = n => n.replace(/\.[^.]+$/, '');           // "photo.jpg" -> "photo"
window.extOf = b => ({ 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'image/bmp': 'bmp', 'image/x-icon': 'ico' }[b.type] || 'img');
window.loadImage = f => new Promise((ok, no) => {           // File -> <img> element
  const i = new Image();
  i.onload = () => ok(i);
  i.onerror = () => no(new Error(/\.tiff?$/i.test(f.name) ? 'Browsers cannot open TIFF files: ' + f.name : 'Could not read ' + f.name));
  i.src = URL.createObjectURL(f);
});
window.canvasBlob = (img, type, q, scale = 1, flat = false) => {   // draw image on a canvas -> Blob
  const c = document.createElement('canvas');
  c.width = Math.max(1, Math.round(img.naturalWidth * scale));
  c.height = Math.max(1, Math.round(img.naturalHeight * scale));
  const x = c.getContext('2d');
  if (flat) { x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); }   // JPEG has no transparency
  x.drawImage(img, 0, 0, c.width, c.height);
  return canvasOut(c, type, q);
};
// ---- extra output formats the browser cannot make by itself: BMP and ICO (written by hand) ----
function encodeBmp(c) {                                     // 24-bit BMP: 54-byte header, then rows from bottom to top, each row padded to 4 bytes
  const w = c.width, h = c.height, d = c.getContext('2d').getImageData(0, 0, w, h).data;
  const row = (w * 3 + 3) & ~3, size = 54 + row * h, buf = new ArrayBuffer(size), v = new DataView(buf), u = new Uint8Array(buf);
  v.setUint16(0, 0x4D42, true); v.setUint32(2, size, true); v.setUint32(10, 54, true); v.setUint32(14, 40, true);
  v.setInt32(18, w, true); v.setInt32(22, h, true); v.setUint16(26, 1, true); v.setUint16(28, 24, true); v.setUint32(34, row * h, true);
  for (let y = 0; y < h; y++) {
    let o = 54 + (h - 1 - y) * row;
    for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4, a = d[i + 3] / 255;        // BMP has no transparency here, so blend onto white
      u[o++] = d[i + 2] * a + 255 * (1 - a); u[o++] = d[i + 1] * a + 255 * (1 - a); u[o++] = d[i] * a + 255 * (1 - a);
    }
  }
  return new Blob([buf], { type: 'image/bmp' });
}
async function encodeIco(c) {                               // ICO file = small header + one PNG picture (max 256 x 256)
  const k = Math.min(1, 256 / Math.max(c.width, c.height)), s = document.createElement('canvas');
  s.width = Math.max(1, Math.round(c.width * k)); s.height = Math.max(1, Math.round(c.height * k));
  s.getContext('2d').drawImage(c, 0, 0, s.width, s.height);
  const png = new Uint8Array(await (await new Promise(r => s.toBlob(r, 'image/png'))).arrayBuffer());
  const head = new DataView(new ArrayBuffer(22));
  head.setUint16(2, 1, true); head.setUint16(4, 1, true);   // type 1 = icon, one picture
  head.setUint8(6, s.width % 256); head.setUint8(7, s.height % 256);   // 0 means 256
  head.setUint16(10, 1, true); head.setUint16(12, 32, true); head.setUint32(14, png.length, true); head.setUint32(18, 22, true);
  return new Blob([head, png], { type: 'image/x-icon' });
}
window.canvasOut = (c, type, q) => type === 'image/bmp' ? Promise.resolve(encodeBmp(c)) : type === 'image/x-icon' ? encodeIco(c) : new Promise(r => c.toBlob(r, type, q));
// every slider shows its number in the <output> next to it
document.querySelectorAll('input[type=range]').forEach(r => {
  const o = r.parentElement.querySelector('output');
  if (o) r.oninput = () => o.textContent = r.value + (r.dataset.unit || '');
});
function thumb(box, f) {                                    // small preview: picture, or red "PDF" badge
  if (f.type.startsWith('image/')) { const m = new Image(); m.alt = ''; m.onerror = () => { m.remove(); box.textContent = 'IMG'; box.classList.add('pdf'); }; m.src = f._u || (f._u = URL.createObjectURL(f)); box.appendChild(m); }
  else { box.textContent = 'PDF'; box.classList.add('pdf'); }
}
window.Core = { start(cfg) {
  const drop = $('#drop'), inp = $('#file'), list = $('#list'), out = $('#out'), msg = $('#msg'), go = $('#go'), bar = $('#prog'), fill = bar.firstChild;
  let files = [];
  const say = (t, err) => { msg.textContent = t; msg.className = err ? 'err' : ''; };
  const wait = () => new Promise(r => requestAnimationFrame(r));   // lets the browser repaint

  function add(picked) {                                    // check chosen files, then keep them
    const skipped = [], before = files.length;
    for (const f of picked) {
      const ok = cfg.pdf ? (f.type === 'application/pdf' || /\.pdf$/i.test(f.name)) : (f.type.startsWith('image/') || (cfg.ext && cfg.ext.test(f.name)));
      if (!ok) skipped.push(f.name + ' (unsupported type)');
      else if (f.size > MAX) skipped.push(f.name + ' (over 25 MB)');
      else files.push(f);
    }
    const n = files.length - before;
    say(skipped.length ? 'Skipped: ' + skipped.join(', ')
      : n ? `${n} file${n > 1 ? 's' : ''} added (${files.length} total). Press ${go.textContent} when ready.` : '', !!skipped.length);
    draw();
  }
  function draw() {                                         // the list under the drop zone
    list.innerHTML = '';
    files.forEach((f, i) => {
      const li = document.createElement('li');
      li.innerHTML = '<span class="th"></span><span class="n"></span><span></span><button aria-label="Move up">↑</button><button aria-label="Move down">↓</button><button aria-label="Remove">✕</button>';
      thumb(li.children[0], f); li.children[1].textContent = f.name; li.children[2].textContent = kb(f.size);
      const [up, down, del] = li.querySelectorAll('button');
      up.onclick = () => { if (i) { [files[i - 1], files[i]] = [files[i], files[i - 1]]; draw(); } };
      down.onclick = () => { if (i < files.length - 1) { [files[i + 1], files[i]] = [files[i], files[i + 1]]; draw(); } };
      del.onclick = () => { files.splice(i, 1); draw(); };
      list.appendChild(li);
    });
    go.disabled = !files.length;
    if (cfg.onChange) cfg.onChange(files);              // lets a tool react when files are added or removed (used by the passport preview)
  }
  function result({ blob, name, old }) {                    // one finished file with a Download button
    const li = document.createElement('li'), th = document.createElement('span'), nm = document.createElement('span'),
          info = document.createElement('span'), a = document.createElement('a');
    th.className = 'th'; thumb(th, blob); nm.className = 'n'; nm.textContent = name;
    a.className = 'dl'; a.textContent = 'Download'; a.href = URL.createObjectURL(blob); a.download = name;
    if (old) {
      const pct = Math.round((1 - blob.size / old) * 100);
      info.innerHTML = `${kb(old)} → <b>${kb(blob.size)}</b> (${pct >= 0 ? '−' + pct : '+' + -pct}%)<i class="bar"><i style="width:${Math.min(100, Math.max(3, 100 - pct))}%"></i></i>`;
    } else info.innerHTML = `<b>${kb(blob.size)}</b>`;
    li.append(th, nm, info, a); out.appendChild(li);
  }
  async function run() {
    go.disabled = true; out.innerHTML = ''; const problems = [], nx = $('#next'); if (nx) nx.hidden = true;
    bar.hidden = false; bar.className = 'prog' + (cfg.all ? ' ind' : ''); fill.style.width = '0';
    say('Working… this stays on your device.'); await wait();
    try {
      if (cfg.all) result(await cfg.all(files));
      else for (const [k, f] of files.entries()) {
        say(`Processing ${k + 1} of ${files.length}…`); fill.style.width = (k / files.length * 100) + '%'; await wait();
        try { const r = await cfg.each(f); result(r); if (r.warn) problems.push(r.warn); }
        catch (e) { problems.push(e.message); }            // one bad file does not stop the others
      }
      bar.className = 'prog done'; fill.style.width = '100%';
      say(problems.length ? problems.join('. ') : `Done: ${out.children.length} file${out.children.length > 1 ? 's' : ''} ready. Nothing was uploaded.`, !!problems.length);
      if (!problems.length) { msg.className = 'ok'; if (nx) nx.hidden = false; }   // success state + 'what next?' links
    } catch (e) { bar.hidden = true; say(e.message, true); }
    go.disabled = !files.length;
  }
  drop.onclick = () => inp.click();
  drop.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); inp.click(); } };
  inp.onchange = () => { add([...inp.files]); inp.value = ''; };
  ['dragenter', 'dragover'].forEach(v => drop.addEventListener(v, e => { e.preventDefault(); drop.classList.add('on'); }));
  ['dragleave', 'drop'].forEach(v => drop.addEventListener(v, e => { e.preventDefault(); drop.classList.remove('on'); }));
  drop.addEventListener('drop', e => add([...e.dataTransfer.files]));
  addEventListener('paste', e => { const f = [...(e.clipboardData?.files || [])]; if (f.length) add(f); });
  $('#clear').onclick = () => { files = []; out.innerHTML = ''; bar.hidden = true; if ($('#next')) $('#next').hidden = true; say(''); draw(); };
  go.onclick = run;
} };
})();
