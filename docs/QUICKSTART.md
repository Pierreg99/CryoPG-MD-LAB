# Quick start / Schnellstart

Requires Python 3.10+ and Node.js for the syntax check. No dependency installation.

```sh
python -m unittest discover -s tests
python -m packages.cli README.md
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/apps/studio/. The CLI renders headings and paragraphs only, escaping raw HTML; other syntax is literal. Files must be UTF-8, max 1 MB; invalid input returns exit code 2. Browser and Python parity is not verified. Do not expose the development server to the network.

Öffne http://127.0.0.1:8000/apps/studio/. Die CLI rendert nur Überschriften und Absätze, maskiert rohes HTML; andere Syntax bleibt Text. UTF-8, höchstens 1 MB, ungültige Eingaben liefern Exitcode 2. Browser-/Python-Parität ist nicht verifiziert. Entwicklungsserver nicht im Netzwerk freigeben.

[Home](../README.md) · [Roadmap](ROADMAP.md) · [Evidence](PROGRESS.md)
