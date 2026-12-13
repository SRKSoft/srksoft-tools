// HEIC to JPG: the heic2any library (loaded before this file) decodes iPhone photos inside the browser.
Core.start({ ext: /\.(heic|heif)$/i, each: async f => {
  if (!window.heic2any) throw new Error('HEIC engine failed to load. Check your connection and reload.');
  let blob = await heic2any({ blob: f, toType: 'image/jpeg', quality: $('#hq').value / 100 });
  if (Array.isArray(blob)) blob = blob[0];                  // a photo with several frames gives a list: keep the first
  return { blob, name: baseName(f.name) + '.jpg', old: f.size };
} });
