# CryoPG MD LAB

![MD LAB](assets/icons/lab.svg)

Markdown Engineering Laboratory · DE / EN

[![CI](https://github.com/Pierreg99/CryoPG-MD-LAB/actions/workflows/ci.yml/badge.svg)](https://github.com/Pierreg99/CryoPG-MD-LAB/actions/workflows/ci.yml)

[Studio](apps/studio/index.html) · [Quick start / Schnellstart](docs/QUICKSTART.md) · [Roadmap](docs/ROADMAP.md) · [Deutsch](masterclass/de/README.md) · [English](masterclass/en/README.md) · [Evidence](docs/PROGRESS.md) · [Agent profiles](agents/README.md)

Experimental Markdown subset: headings and paragraphs only. Not CommonMark/GFM compliant. No remote AI or production release.

```sh
python -m unittest discover -s tests
python -m packages.cli README.md
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/apps/studio/. See the evidence ledger for verified results.
