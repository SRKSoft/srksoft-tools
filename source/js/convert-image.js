// Convert Image: any picture the browser can open (JPG, PNG, WebP, GIF, BMP, ICO, SVG, AVIF) -> PNG, JPG, WebP, BMP or ICO.
// HEIC photos (iPhone) cannot be opened by the browser itself, so the small heic2any helper is loaded only when a HEIC file is added.
const isHeic = f => /\.(heic|heif)$/i.test(f.name) || /hei[cf]/i.test(f.type);
function loadScript(urls) {                                  // try each address in turn: your own copy first, then the CDN
  return new Promise((ok, no) => {
    const [u, ...rest] = urls, el = document.createElement('script');
    el.src = u; el.onload = ok;
    el.onerror = () => rest.length ? loadScript(rest).then(ok, no) : no(new Error('Could not load the HEIC helper. Check your connection and try again.'));
    document.head.appendChild(el);
  });
}
const HEIC_SRC = (document.currentScript && document.currentScript.dataset.heic) || 'https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js';   // build.py sets this
async function readable(f) {                                 // HEIC -> PNG first; everything else is used as it is
  if (!isHeic(f)) return f;
  if (!window.heic2any) await loadScript([HEIC_SRC]);
  let png = await heic2any({ blob: f, toType: 'image/png' });
  if (Array.isArray(png)) png = png[0];
  png.name = f.name;
  return png;
}
Core.start({ ext: /\.(heic|heif)$/i, each: async f => {
  const img = await loadImage(await readable(f)), type = $('#fmt').value;
  if (!img.naturalWidth) { img.width = img.height = 1024; }   // an SVG without a size: draw it at 1024 px
  const blob = await canvasBlob(img, type, .92, 1, type === 'image/jpeg');
  return { blob, name: baseName(f.name) + '.' + extOf(blob) };
} });
