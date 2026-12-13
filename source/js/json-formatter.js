// JSON Formatter: parse the text, then print it again indented (or on one line). Errors show the parser's message.
const box = $('#jt'), msg = $('#msg');
function run(minify) {
  try {
    const v = JSON.parse(box.value);
    box.value = minify ? JSON.stringify(v) : JSON.stringify(v, null, 2);
    msg.textContent = 'Valid JSON.'; msg.className = 'ok';
  } catch (e) { msg.textContent = e.message; msg.className = 'err'; }
}
$('#fmt2').onclick = () => run(false);
$('#fmt0').onclick = () => run(true);
$('#cp').onclick = async () => {
  try { await navigator.clipboard.writeText(box.value); msg.textContent = 'Copied.'; msg.className = ''; }
  catch { box.select(); msg.textContent = 'Press Ctrl+C to copy.'; msg.className = ''; }
};
