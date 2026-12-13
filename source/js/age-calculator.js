// Age Calculator: exact years, months and days between two dates.
const parse = v => { const [y, m, d] = v.split('-').map(Number); return new Date(y, m - 1, d); };   // local date, no time-zone surprises
const local = d => new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
$('#on').value = local(new Date());
$('#calc').onclick = () => {
  const msg = $('#msg'), fail = t => { msg.textContent = t; msg.className = 'err'; $('#res').innerHTML = ''; };
  if (!$('#dob').value || !$('#on').value) return fail('Choose both dates.');
  const b = parse($('#dob').value), t = parse($('#on').value);
  if (t < b) return fail('The date of birth must be before the second date.');
  msg.textContent = ''; msg.className = '';
  let y = t.getFullYear() - b.getFullYear(), m = t.getMonth() - b.getMonth(), d = t.getDate() - b.getDate();
  if (d < 0) { m--; d += new Date(t.getFullYear(), t.getMonth(), 0).getDate(); }   // borrow days of the previous month
  if (m < 0) { y--; m += 12; }
  const total = Math.round((t - b) / 864e5);
  let next = new Date(t.getFullYear(), b.getMonth(), b.getDate());
  if (next < t) next.setFullYear(t.getFullYear() + 1);
  const left = Math.round((next - t) / 864e5);
  $('#res').innerHTML = [[y, 'Years'], [m, 'Months'], [d, 'Days'], [total.toLocaleString(), 'Total days'], [left, 'Days to next birthday']]
    .map(([v, l]) => `<div class="stat"><b>${v}</b><span>${l}</span></div>`).join('');
};
