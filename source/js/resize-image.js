// Resize Image: new width/height in pixels. "Keep proportions" fits the picture inside the box.
Core.start({ each: async f => {
  const img = await loadImage(f), type = $('#fmt').value, ow = img.naturalWidth, oh = img.naturalHeight;
  let w = +$('#rw').value, h = +$('#rh').value;
  if (!w && !h) throw new Error('Enter a width or a height.');
  if ($('#keep').checked) { const s = Math.min(w ? w / ow : Infinity, h ? h / oh : Infinity); w = Math.round(ow * s); h = Math.round(oh * s); }
  else { w = w || ow; h = h || oh; }
  if (w * h > 36e6) throw new Error('That size is too large. Choose a smaller width or height.');
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const x = c.getContext('2d');
  if (type === 'image/jpeg') { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); }
  x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, w, h);
  const blob = await new Promise(r => c.toBlob(r, type, .92));
  return { blob, name: `${baseName(f.name)}-${w}x${h}.${extOf(blob)}` };
} });
