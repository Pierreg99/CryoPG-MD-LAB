# Quick start / Schnellstart

## English

Install with `python -m pip install -r requirements.txt`; start `python -m packages.server`; open http://127.0.0.1:8000/. The README template replaces current text only after confirmation. Export saves Markdown, not HTML. Preview does not load external images or follow links. Run `python -m packages.cli README.md --mode gfm` for HTML and `python -m packages.cli README.md --lint` for advisory heading warnings (exit 1 for warnings, 2 for input errors). Legacy mode remains default. Run `python -m unittest discover -s tests`.

## Deutsch

Installation: `python -m pip install -r requirements.txt`. Start: `python -m packages.server`. Öffne http://127.0.0.1:8000/. Die README-Vorlage ersetzt den Text nur nach Bestätigung. Export speichert Markdown, nicht HTML. Die Vorschau lädt keine externen Bilder und folgt keinen Links. HTML: `python -m packages.cli README.md --mode gfm`; Überschriftenprüfung: `python -m packages.cli README.md --lint` (Exit 1 bei Warnungen, 2 bei Eingabefehlern). Legacy bleibt Standard. Tests: `python -m unittest discover -s tests`.

Browser E2E: install Playwright 1.57.0 and Chromium, then `python tests/browser_e2e.py`. Not a public web server.
