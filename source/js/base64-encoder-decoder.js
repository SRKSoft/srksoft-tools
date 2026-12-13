// Base64: text <-> Base64, using UTF-8 so Urdu and emoji work too.
const box = $('#bt'), msg = $('#msg');
const ok = t => { msg.textContent = t; msg.className = ''; };
$('#enc').onclick = () => {
  let bin = ''; new TextEncoder().encode(box.value).forEach(b => bin += String.fromCharCode(b));
  box.value = btoa(bin); ok('Encoded.');
};
$('#dec').onclick = () => {
  try {
    box.value = new TextDecoder().decode(Uint8Array.from(atob(box.value.trim()), c => c.charCodeAt(0)));
    ok('Decoded.');
  } catch { msg.textContent = 'That is not valid Base64 text.'; msg.className = 'err'; }
};
$('#cp').onclick = async () => {
  try { await navigator.clipboard.writeText(box.value); ok('Copied.'); } catch { box.select(); ok('Press Ctrl+C to copy.'); }
};
