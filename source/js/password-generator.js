// Password Generator: uses the browser's secure random generator (crypto.getRandomValues).
const SETS = { u: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', l: 'abcdefghijklmnopqrstuvwxyz', d: '0123456789', y: '!@#$%^&*()-_=+[]{};:,.?' };
const rnd = n => {                                          // fair random number from 0 to n-1
  const limit = 2 ** 32 - (2 ** 32 % n); let x;
  do x = crypto.getRandomValues(new Uint32Array(1))[0]; while (x >= limit);
  return x % n;
};
function generate() {
  const on = Object.keys(SETS).filter(k => $('#' + k).checked), len = +$('#len').value, msg = $('#msg');
  if (!on.length) { msg.textContent = 'Choose at least one character type.'; msg.className = 'err'; return; }
  msg.textContent = ''; msg.className = '';
  const chars = on.map(k => SETS[k][rnd(SETS[k].length)]);                 // one from each chosen type
  const all = on.map(k => SETS[k]).join('');
  while (chars.length < len) chars.push(all[rnd(all.length)]);              // fill the rest
  for (let i = chars.length - 1; i > 0; i--) { const j = rnd(i + 1); [chars[i], chars[j]] = [chars[j], chars[i]]; }   // shuffle
  $('#pw').value = chars.join('');
}
$('#gen').onclick = generate;
['u', 'l', 'd', 'y', 'len'].forEach(id => $('#' + id).addEventListener('input', generate));
$('#cp').onclick = async () => {
  try { await navigator.clipboard.writeText($('#pw').value); $('#msg').textContent = 'Copied.'; $('#msg').className = ''; }
  catch { $('#pw').select(); $('#msg').textContent = 'Press Ctrl+C to copy.'; }
};
generate();
