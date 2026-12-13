"""Embeds subsetted Bricolage Grotesque + JetBrains Mono into every SVG in assets/.

GitHub shows README images in a sandbox that cannot fetch web fonts, so each SVG
carries its own fonts as base64 WOFF, cut down to only the characters it uses.
Safe to run again: the previous font block is replaced. Run: python scripts/embed_fonts.py
"""
import base64, io, re
from html import unescape
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
FACES = [("PJ Sans", 400, "sans-400.ttf"), ("PJ Sans", 600, "sans-600.ttf"), ("PJ Sans", 700, "sans-700.ttf"),
         ("PJ Mono", 400, "mono-400.ttf"), ("PJ Mono", 700, "mono-700.ttf")]
BLOCK = re.compile(r'\s*<style id="pj-fonts">.*?</style>', re.S)


def chars_in(svg: str) -> str:
    texts = re.findall(r"<text\b[^>]*>(.*?)</text>", svg, re.S)
    raw = unescape(re.sub(r"<[^>]+>", "", "".join(texts)))
    return "".join(sorted(set(raw) | set(" .,:-_/0123456789")))


def woff(file: str, text: str) -> str:
    font = TTFont(FONTS / file)
    opts = Options()
    opts.flavor = "woff"
    opts.layout_features = ["kern", "liga", "calt"]
    opts.name_IDs = []
    opts.notdef_outline = True
    sub = Subsetter(opts)
    sub.populate(text=text)
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def embed(path: Path):
    svg = BLOCK.sub("", path.read_text(encoding="utf-8"))
    if "<text" not in svg:
        path.write_text(svg, encoding="utf-8")
        return 0
    text = chars_in(svg)
    faces = "".join(
        f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff;base64,{woff(f, text)}) format('woff')}}"
        for fam, w, f in FACES)
    svg = re.sub(r"(<svg\b[^>]*>)", lambda m: m.group(1) + f'\n  <style id="pj-fonts">{faces}</style>', svg, count=1)
    svg = re.sub(r"\.sans\{font-family:(?!'PJ Sans')", ".sans{font-family:'PJ Sans',", svg)
    svg = re.sub(r"\.mono\{font-family:(?!'PJ Mono')", ".mono{font-family:'PJ Mono',", svg)
    path.write_text(svg, encoding="utf-8")
    return len(svg)


if __name__ == "__main__":
    for p in sorted((ROOT / "assets").glob("*.svg")):
        print(f"{p.name:28} {embed(p) // 1024:>4} KB")
