// Compress Image: lower the quality, or search for a target size in KB. Optionally limit the width.
async function fitToSize(img, type, target, scale, flat) {
  if (type === 'image/png') {                                // PNG is lossless: quality does nothing, so only a smaller picture gives a smaller file
    let b = await canvasBlob(img, type, 1, scale, false);
    for (let i = 0; i < 14 && b.size > target; i++) { scale *= .85; b = await canvasBlob(img, type, 1, scale, false); }
    return b;
  }
  let last;
  for (let round = 0; round < 12; round++) {
    let lo = .1, hi = .95, best = null;                     // binary search for the best quality that still fits
    for (let j = 0; j < 6; j++) {
      const mid = (lo + hi) / 2, b = await canvasBlob(img, type, mid, scale, flat);
      if (b.size <= target) { best = b; lo = mid; } else hi = mid;
    }
    if (best) return best;
    last = await canvasBlob(img, type, .1, scale, flat);    // still too big: shrink the picture and try again
    scale *= .85;
  }
  return last;
}
Core.start({ each: async f => {
  const img = await loadImage(f), type = $('#fmt').value, flat = type === 'image/jpeg';
  const target = +$('#tk').value * 1024, maxW = +$('#mw').value;
  const scale = maxW && img.naturalWidth > maxW ? maxW / img.naturalWidth : 1;
  const blob = target ? await fitToSize(img, type, target, scale, flat)
                      : await canvasBlob(img, type, $('#q').value / 100, scale, flat);
  return { blob, name: baseName(f.name) + '-compressed.' + extOf(blob), old: f.size,
    warn: target && blob.size > target ? f.name + ' could not reach ' + kb(target) + ' without becoming unreadable' : '' };
} });
document.querySelectorAll('[data-kb]').forEach(b => b.onclick = () => $('#tk').value = b.dataset.kb);   // 20/50/100/200 KB buttons
