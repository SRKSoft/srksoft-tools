// Passport Photo Maker: live preview, drag-to-crop, optional plain-background replacement, 300 DPI output, optional 6 x 4 inch print sheet.
const SIZES = { a: [35, 45], b: [50.8, 50.8], c: [40, 60] };       // millimetres
const toPx = mm => Math.round(mm / 25.4 * 300);                    // 300 dots per inch

// Soften a 0/1 mask with a simple box blur (radius r) so edges are not jagged.
function blur(m, w, h, r) {
  const a = Float32Array.from(m), t = new Float32Array(a.length), n = 2 * r + 1;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = -r; k <= r; k++) s += a[y * w + Math.min(w - 1, Math.max(0, x + k))]; t[y * w + x] = s / n; }
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = -r; k <= r; k++) s += t[Math.min(h - 1, Math.max(0, y + k)) * w + x]; a[y * w + x] = s / n; }
  return a;
}
// Replace a PLAIN background: guess its color from the top and side edges, flood-fill inward from the edge, paint that area with `hex`.
// Returns a warning text when the edges are not plain enough for a good result.
function replaceBackground(ctx, w, h, tol, hex) {
  const img = ctx.getImageData(0, 0, w, h), d = img.data;
  const fill = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16));
  const samples = [], band = Math.max(4, Math.round(w * 0.03));
  const take = (x, y) => { const i = (y * w + x) * 4; samples.push([d[i], d[i + 1], d[i + 2]]); };
  for (let y = 0; y < Math.floor(h * 0.6); y += 3) for (let k = 0; k < band; k += 2) { take(k, y); take(w - 1 - k, y); }
  for (let x = 0; x < w; x += 3) for (let k = 0; k < band; k += 2) take(x, k);
  const med = c => samples.map(s => s[c]).sort((p, q) => p - q)[samples.length >> 1];
  const bg = [med(0), med(1), med(2)];
  const far = (i, c) => Math.hypot(d[i] - c[0], d[i + 1] - c[1], d[i + 2] - c[2]);
  const plain = samples.filter(s => Math.hypot(s[0] - bg[0], s[1] - bg[1], s[2] - bg[2]) < tol).length / samples.length;
  const mask = new Uint8Array(w * h), stack = [];
  const seed = (x, y) => { const p = y * w + x; if (!mask[p] && far(p * 4, bg) < tol) { mask[p] = 1; stack.push(p); } };
  for (let x = 0; x < w; x++) seed(x, 0);
  for (let y = 0; y < Math.floor(h * 0.8); y++) { seed(0, y); seed(w - 1, y); }
  while (stack.length) {                                            // a pixel is background if it is near the guessed color, or almost the same as its accepted neighbour (handles shading)
    const p = stack.pop(), x = p % w, y = (p / w) | 0, pi = p * 4;
    for (const q of [x > 0 ? p - 1 : -1, x < w - 1 ? p + 1 : -1, y > 0 ? p - w : -1, y < h - 1 ? p + w : -1]) {
      if (q < 0 || mask[q]) continue;
      const qi = q * 4;
      const f = far(qi, bg);   // near the guessed color, or (a bit further AND almost the same as its neighbour: soft shading). Never far from the wall color, so it cannot leak into the face.
      if (f < tol || (f < tol * 1.6 && Math.hypot(d[qi] - d[pi], d[qi + 1] - d[pi + 1], d[qi + 2] - d[pi + 2]) < tol * 0.25)) { mask[q] = 1; stack.push(q); }
    }
  }
  const alpha = blur(mask, w, h, 2);
  for (let p = 0; p < w * h; p++) { const a = alpha[p], i = p * 4; if (a > 0) for (let k = 0; k < 3; k++) d[i + k] = d[i + k] * (1 - a) + fill[k] * a; }
  ctx.putImageData(img, 0, 0);
  return plain < 0.5 ? 'The edges of this photo are not a plain color, so the new background may look rough. A photo taken in front of a plain wall works best.' : '';
}
// Crop to the chosen size and (optionally) replace the background. Used for the preview and for the final file.
function render(img) {
  const [mw, mh] = SIZES[$('#ps').value], w = toPx(mw), h = toPx(mh);
  const scale = Math.max(w / img.naturalWidth, h / img.naturalHeight) * $('#pz').value / 100;   // fill the frame, then zoom
  const dw = img.naturalWidth * scale, dh = img.naturalHeight * scale;
  const dx = (w - dw) / 2 + $('#px').value / 100 * (dw - w) / 2;   // sliders move the picture inside the frame
  const dy = (h - dh) / 2 + $('#py').value / 100 * (dh - h) / 2;
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const x = c.getContext('2d', { willReadFrequently: true });
  x.fillStyle = $('#pc').value; x.fillRect(0, 0, w, h);
  x.imageSmoothingQuality = 'high'; x.drawImage(img, dx, dy, dw, dh);
  const note = $('#pm').value === 'plain' ? replaceBackground(x, w, h, +$('#pt').value, $('#pc').value) : '';
  return { canvas: c, note, w, h, dw, dh, mw, mh };
}
Core.start({
  each: async f => {
    const r = render(await loadImage(f)), photo = r.canvas, w = r.w, h = r.h;
    let result = photo, tag = `${r.mw}x${r.mh}mm`;
    if ($('#po').value === 'sheet') {                              // sheet = 1800 x 1200 px (6 x 4 inch)
      const SW = 1800, SH = 1200, gap = 24;
      const cols = Math.max(1, Math.floor((SW + gap) / (w + gap))), rows = Math.max(1, Math.floor((SH + gap) / (h + gap)));
      result = document.createElement('canvas'); result.width = SW; result.height = SH;
      const s = result.getContext('2d'); s.fillStyle = '#fff'; s.fillRect(0, 0, SW, SH);
      const ox = (SW - (cols * w + (cols - 1) * gap)) / 2, oy = (SH - (rows * h + (rows - 1) * gap)) / 2;
      for (let i = 0; i < rows; i++) for (let j = 0; j < cols; j++) s.drawImage(photo, ox + j * (w + gap), oy + i * (h + gap));
      tag += '-sheet';
    }
    const blob = await new Promise(res => result.toBlob(res, 'image/jpeg', .95));
    return { blob, name: `${baseName(f.name)}-passport-${tag}.jpg` };
  },
  onChange: files => { first = files[0] || null; $('#pvwrap').hidden = !first; preview(); }    // called whenever the file list changes
});

// ---- live preview and drag-to-move ----
let first = null, last = null, queued = false;
async function preview() {
  if (!first || queued) return;
  queued = true; await new Promise(r => requestAnimationFrame(r)); queued = false;
  if (!first) return;
  try {
    first._img = first._img || await loadImage(first);
    last = render(first._img);
    const pv = $('#pv'); pv.width = last.w; pv.height = last.h; pv.getContext('2d').drawImage(last.canvas, 0, 0);
    $('#pvnote').textContent = last.note;
  } catch (e) { $('#pvnote').textContent = e.message; }
}
['ps', 'po', 'pm', 'pc', 'pz', 'px', 'py', 'pt'].forEach(id => $('#' + id).addEventListener('input', preview));
document.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { $('#pc').value = b.dataset.c; $('#pm').value = 'plain'; preview(); });
function nudge(id, delta, overflow) {                               // dragging N pixels moves the picture N pixels
  if (overflow < 2) return;
  const r = $('#' + id); r.value = Math.max(-100, Math.min(100, +r.value + delta * 200 / overflow)); r.oninput && r.oninput();
}
let drag = null; const pv = $('#pv');
pv.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: e.clientY }; pv.setPointerCapture(e.pointerId); });
pv.addEventListener('pointermove', e => {
  if (!drag || !last) return;
  const k = pv.width / pv.getBoundingClientRect().width;            // screen pixels -> photo pixels
  nudge('px', (e.clientX - drag.x) * k, last.dw - last.w); nudge('py', (e.clientY - drag.y) * k, last.dh - last.h);
  drag = { x: e.clientX, y: e.clientY }; preview();
});
pv.addEventListener('pointerup', () => drag = null);
