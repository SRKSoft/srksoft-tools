// Percentage Calculator: three common questions, answered live as you type.
const num = id => parseFloat($('#' + id).value);
const fmt = v => Number.isFinite(v) ? (+v.toFixed(4)).toLocaleString() : '-';
const pct = v => Number.isFinite(v) ? fmt(v) + '%' : '-';
function calc() {
  $('#r1').textContent = fmt(num('p1') / 100 * num('p2'));                           // X% of Y
  $('#r2').textContent = num('q2') ? pct(num('q1') / num('q2') * 100) : '-';          // X is what % of Y
  $('#r3').textContent = num('c1') ? pct((num('c2') - num('c1')) / Math.abs(num('c1')) * 100) : '-';   // change from X to Y
}
document.querySelectorAll('.row input').forEach(i => i.addEventListener('input', calc));
