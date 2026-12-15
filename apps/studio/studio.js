const source = document.getElementById('source');
const preview = document.getElementById('preview');
function render() {
  preview.replaceChildren();
  for (const line of source.value.split(/\r?\n/)) {
    if (!line.trim()) continue;
    const m = /^(#{1,6}) (.+)$/.exec(line);
    const el = document.createElement(m ? 'h' + m[1].length : 'p');
    el.textContent = m ? m[2] : line;
    preview.append(el);
  }
}
source.addEventListener('input', render);
render();
