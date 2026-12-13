// QR Code Generator: uses the small "qrcode-generator" library (loaded before this file) and draws the code on a canvas.
const area = $('#qrbox'), dl = $('#qdl'), msg = $('#msg');
function draw() {
  const text = $('#qt').value.trim(); area.innerHTML = ''; dl.hidden = true; msg.textContent = ''; msg.className = '';
  if (!text) return;
  if (typeof qrcode === 'undefined') { msg.textContent = 'QR engine failed to load. Reload the page.'; msg.className = 'err'; return; }
  try {
    const qr = qrcode(0, 'M'); qr.addData(text); qr.make();
    const n = qr.getModuleCount(), size = +$('#qs').value, cell = Math.max(2, Math.floor(size / (n + 8)));   // +8 = white border
    const c = document.createElement('canvas'); c.width = c.height = cell * (n + 8);
    c.setAttribute('role', 'img'); c.setAttribute('aria-label', 'QR code');
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.fillStyle = '#000';
    for (let r = 0; r < n; r++) for (let k = 0; k < n; k++) if (qr.isDark(r, k)) x.fillRect((k + 4) * cell, (r + 4) * cell, cell, cell);
    area.appendChild(c); dl.href = c.toDataURL('image/png'); dl.hidden = false;
  } catch (e) { msg.textContent = 'That text is too long for a QR code.'; msg.className = 'err'; }
}
$('#qt').addEventListener('input', draw);
$('#qs').addEventListener('change', draw);
