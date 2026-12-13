// Word Counter: the numbers update while you type.
const box = $('#t');
box.addEventListener('input', () => {
  const s = box.value, words = (s.trim().match(/\S+/g) || []).length;
  const set = (id, v) => $('#' + id).textContent = v.toLocaleString();
  set('sw', words); set('sc', s.length); set('sn', s.replace(/\s/g, '').length);
  set('ss', (s.match(/[^.!?]+[.!?]+/g) || (s.trim() ? [s] : [])).length);
  set('sp', s.split(/\n\s*\n/).filter(p => p.trim()).length);
  $('#sr').textContent = words ? Math.max(1, Math.round(words / 200)) : 0;   // about 200 words per minute
});
