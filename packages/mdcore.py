"""Experimental safe heading and paragraph renderer, not CommonMark."""
import html
import re

def render(source: str) -> str:
    out = []
    for line in source.splitlines():
        match = re.fullmatch(r'(#{1,6}) (.+)', line)
        if match:
            level = len(match[1])
            out.append(f'<h{level}>{html.escape(match[2])}</h{level}>')
        elif line.strip():
            out.append(f'<p>{html.escape(line)}</p>')
    return '\n'.join(out)
