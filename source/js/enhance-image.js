// Enhance Image: brightness, contrast, color and sharpness on every pixel (no AI, all in the browser).
async function enhance(img, o) {
  const w = Math.round(img.naturalWidth * o.up), h = Math.round(img.naturalHeight * o.up);
  if (w * h > 36e6) throw new Error('Image is too large. Use Original size or a smaller photo.');
  const canvas = document.createElement('canvas'); canvas.width = w; canvas.height = h;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  ctx.imageSmoothingQuality = 'high';
  if (o.flat) { ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h); }
  ctx.drawImage(img, 0, 0, w, h);
  const imageData = ctx.getImageData(0, 0, w, h), d = imageData.data;     // d = r,g,b,a, r,g,b,a, ...
  const contrast = 1 + o.c / 100, color = 1 + o.s / 100, bright = o.b * 2.55;
  for (let i = 0; i < d.length; i += 4) {
    const gray = .299 * d[i] + .587 * d[i + 1] + .114 * d[i + 2];
    for (let k = 0; k < 3; k++) {
      const v = gray + (d[i + k] - gray) * color;                         // color
      d[i + k] = (v - 128) * contrast + 128 + bright;                     // contrast + brightness
    }
  }
  if (o.p) {                                                              // sharpen: push each pixel away from its neighbours' average
    const copy = new Uint8ClampedArray(d), amount = o.p / 100 * 1.5, row = w * 4;
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) for (let k = 0; k < 3; k++) {
      const p = y * row + x * 4 + k, blur = (copy[p - 4] + copy[p + 4] + copy[p - row] + copy[p + row] + copy[p]) / 5;
      d[p] = copy[p] + amount * (copy[p] - blur);
    }
  }
  ctx.putImageData(imageData, 0, 0);
  return new Promise(res => canvas.toBlob(res, o.type, .92));
}
Core.start({ each: async f => {
  const img = await loadImage(f), type = $('#fmt').value;
  const blob = await enhance(img, { up: +$('#eu').value, b: +$('#eb').value, c: +$('#ec').value, s: +$('#es').value, p: +$('#ep').value, type, flat: type === 'image/jpeg' });
  return { blob, name: baseName(f.name) + '-enhanced.' + extOf(blob) };
} });
const setSliders = v => ['eb', 'ec', 'es', 'ep'].forEach((id, i) => { const r = $('#' + id); r.value = v[i]; r.oninput(); });
$('#auto').onclick = () => setSliders([6, 12, 12, 40]);
$('#rst').onclick = () => setSliders([0, 0, 0, 0]);
