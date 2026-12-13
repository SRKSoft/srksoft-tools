// Image to PDF: we write the PDF file format by hand. Each image is stored as a JPEG on its own page.
Core.start({ all: async files => {
  const imgs = [];
  for (const f of files) {
    const img = await loadImage(f), jpg = await canvasBlob(img, 'image/jpeg', .92, 1, true);
    imgs.push({ w: img.naturalWidth, h: img.naturalHeight, bytes: new Uint8Array(await jpg.arrayBuffer()) });
  }
  return { blob: makePdf(imgs, $('#pg').value), name: 'images.pdf' };
} });
function makePdf(imgs, mode) {
  const enc = new TextEncoder(), parts = [], offsets = []; let len = 0;
  const put = d => { const u = typeof d === 'string' ? enc.encode(d) : d; parts.push(u); len += u.length; };
  const obj = (n, body) => { offsets[n] = len; put(`${n} 0 obj\n${body}\nendobj\n`); };   // remember where each object starts
  const N = imgs.length;                                    // objects: 1 catalog, 2 page list, then 3 per image
  put('%PDF-1.4\n');
  obj(1, '<</Type/Catalog/Pages 2 0 R>>');
  obj(2, `<</Type/Pages/Kids[${imgs.map((_, i) => `${3 + 3 * i} 0 R`).join(' ')}]/Count ${N}>>`);
  imgs.forEach((m, i) => {
    let pw, ph, dw, dh, dx = 0, dy = 0;
    if (mode === 'a4') { pw = 595; ph = 842; const s = Math.min((pw - 48) / m.w, (ph - 48) / m.h); dw = m.w * s; dh = m.h * s; dx = (pw - dw) / 2; dy = (ph - dh) / 2; }
    else { pw = dw = m.w * .75; ph = dh = m.h * .75; }      // page = image size (pixels -> points)
    const page = 3 + 3 * i, content = page + 1, image = page + 2;
    const draw = `q ${dw.toFixed(2)} 0 0 ${dh.toFixed(2)} ${dx.toFixed(2)} ${dy.toFixed(2)} cm /I Do Q`;
    obj(page, `<</Type/Page/Parent 2 0 R/MediaBox[0 0 ${pw.toFixed(2)} ${ph.toFixed(2)}]/Resources<</XObject<</I ${image} 0 R>>>>/Contents ${content} 0 R>>`);
    obj(content, `<</Length ${draw.length}>>\nstream\n${draw}\nendstream`);
    offsets[image] = len;
    put(`${image} 0 obj\n<</Type/XObject/Subtype/Image/Width ${m.w}/Height ${m.h}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${m.bytes.length}>>\nstream\n`);
    put(m.bytes); put('\nendstream\nendobj\n');
  });
  const total = 3 + 3 * N, xref = len;                      // cross-reference table: where every object starts
  let t = `xref\n0 ${total}\n0000000000 65535 f \n`;
  for (let n = 1; n < total; n++) t += String(offsets[n]).padStart(10, '0') + ' 00000 n \n';
  put(`${t}trailer\n<</Size ${total}/Root 1 0 R>>\nstartxref\n${xref}\n%%EOF`);
  return new Blob(parts, { type: 'application/pdf' });
}
