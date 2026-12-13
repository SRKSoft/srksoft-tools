// EMI Calculator: EMI = P * r * (1+r)^n / ((1+r)^n - 1), where r = monthly rate and n = number of months.
function calc() {
  const P = parseFloat($('#la').value), rate = parseFloat($('#lr').value), t = parseFloat($('#lt').value);
  const n = Math.round($('#lu').value === 'y' ? t * 12 : t), r = rate / 12 / 100;
  if (!(P > 0) || !(n > 0) || !(rate >= 0)) { $('#res').innerHTML = ''; return; }
  const emi = r === 0 ? P / n : P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1);
  const money = v => Math.round(v).toLocaleString();
  $('#res').innerHTML = [[money(emi), 'Monthly payment (EMI)'], [money(emi * n - P), 'Total interest'], [money(emi * n), 'Total to pay']]
    .map(([v, l]) => `<div class="stat"><b>${v}</b><span>${l}</span></div>`).join('');
}
['la', 'lr', 'lt', 'lu'].forEach(id => $('#' + id).addEventListener('input', calc));
