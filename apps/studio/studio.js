"use strict";
const source = document.getElementById("source");
const mode = document.getElementById("mode");
const preview = document.getElementById("preview");
const status = document.getElementById("status");
const diagnostics = document.getElementById("diagnostics");
let revision = 0;
let timer;
async function render(current) {
  try {
    const response = await fetch("/render", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({source:source.value,mode:mode.value})});
    if (!response.ok) throw new Error("Render request rejected");
    const result = await response.json();
    if (current !== revision) return;
    preview.srcdoc = '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; base-uri \'none\'; form-action \'none\'">' + result.html;
    diagnostics.replaceChildren(...result.diagnostics.map(d => {
      const li = document.createElement("li"); li.textContent = "Line " + d.line + ": " + d.message; return li;
    }));
    status.textContent = "Preview updated";
  } catch (error) {
    if (current === revision) status.textContent = "Preview unavailable: " + error.message;
  }
}
function schedule() {
  const current = ++revision;
  clearTimeout(timer);
  timer = setTimeout(() => render(current), 120);
}
source.addEventListener("input", schedule);
mode.addEventListener("change", schedule);
document.getElementById("template").addEventListener("click", () => {
  if (!confirm("Replace current source with README template?")) return;
  source.value = "# Project name\n\n## Overview\n\nDescribe your project.\n\n## Quick start\n\n```sh\n# install command\n```\n\n## Features\n\n- Feature one\n\n## License\n\nSpecify your license.\n";
  schedule();
});
document.getElementById("export").addEventListener("click", () => {
  const url = URL.createObjectURL(new Blob([source.value], {type:"text/markdown;charset=utf-8"}));
  const link = document.createElement("a"); link.href=url; link.download="README.md"; link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
schedule();
