# MD OMEGA — Markdown Engineering Lab

![MD LAB](assets/icons/lab.svg)

[![CI](https://github.com/Pierreg99/MD-Omega/actions/workflows/ci.yml/badge.svg)](https://github.com/Pierreg99/MD-Omega/actions/workflows/ci.yml)

[Quick start / Schnellstart](docs/QUICKSTART.md) · [Roadmap](docs/ROADMAP.md) · [Evidence](docs/PROGRESS.md) · [Deutsch](masterclass/de/README.md) · [English](masterclass/en/README.md) · [Agent profiles](agents/README.md)

## Local Studio / Lokales Studio

```sh
python -m pip install -r requirements.txt
python -m packages.server
```

Open http://127.0.0.1:8000/ — editor, isolated preview, README template, Markdown export and heading validator.

CLI: `python -m packages.cli README.md --mode gfm` or `--lint`.

Safe CommonMark-based parsing plus selected GFM extensions (tables, strikethrough). Raw HTML disabled; not a claim of full conformance. No paid AI providers. See evidence ledger.
