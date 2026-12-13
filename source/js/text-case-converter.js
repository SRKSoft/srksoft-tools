// Text Case Converter: each button applies one rule to the text in the box.
const box = $('#ct');
const RULES = {
  up: s => s.toUpperCase(),
  low: s => s.toLowerCase(),
  title: s => s.toLowerCase().replace(/(^|[\s(-])(\p{L})/gu, (m, a, b) => a + b.toUpperCase()),        // first letter of every word
  sent: s => s.toLowerCase().replace(/(^\s*|[.!?]\s+)(\p{L})/gu, (m, a, b) => a + b.toUpperCase())      // first letter of every sentence
};
document.querySelectorAll('[data-case]').forEach(b => b.onclick = () => { box.value = RULES[b.dataset.case](box.value); });
$('#cp').onclick = async () => {
  try { await navigator.clipboard.writeText(box.value); $('#msg').textContent = 'Copied.'; }
  catch { box.select(); $('#msg').textContent = 'Press Ctrl+C to copy.'; }
};
