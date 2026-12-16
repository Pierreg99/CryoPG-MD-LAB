"""Safe CommonMark-based rendering and selected GFM extensions."""
from markdown_it import MarkdownIt

MODES = ("commonmark", "gfm")
MAX_BYTES = 1_000_000

def parser(mode="gfm"):
    if mode not in MODES:
        raise ValueError("unknown Markdown mode")
    engine = MarkdownIt("commonmark", {"html": False, "maxNesting": 20})
    if mode == "gfm":
        engine.enable(["table", "strikethrough"])
    return engine

def render(source, mode="gfm", *, preview=False):
    if len(source.encode("utf-8")) > MAX_BYTES:
        raise ValueError("input exceeds 1000000 bytes")
    engine = parser(mode)
    if preview:
        # Keep the local studio offline: no outbound links or image requests.
        engine.disable("image")
        engine.add_render_rule("link_open", lambda self, tokens, idx, options, env: "<a>")
    return engine.render(source)

def validate(source, mode="gfm"):
    """Return advisory heading-level diagnostics, not spec validity."""
    diagnostics = []
    previous = 0
    for token in parser(mode).parse(source):
        if token.type == "heading_open":
            level = int(token.tag[1:])
            if level > previous + 1:
                diagnostics.append({"line": token.map[0] + 1, "code": "heading-jump",
                                    "message": "Heading level skips a level"})
            previous = level
    return diagnostics
