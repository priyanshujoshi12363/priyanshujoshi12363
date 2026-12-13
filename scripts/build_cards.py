"""Generates assets/knoc8.svg and embeds fonts into every SVG in assets/. Run: python scripts/build_cards.py"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
AMBER, INK, SUB, MUTE, LINE, BG, PANEL, EDGE = "#ffb547", "#f2efe9", "#a9b1bc", "#5d6672", "#1f242c", "#0c0e12", "#12161b", "#262c35"
FONTS = """.sans{font-family:'Segoe UI',-apple-system,'Helvetica Neue',Inter,Arial,sans-serif}
    .mono{font-family:ui-monospace,'SF Mono','Cascadia Code',Consolas,Menlo,monospace}
    @media (prefers-reduced-motion:reduce){*{animation:none!important}}"""

# ---------------------------------------------------------------- KNOC8 stack
from fontTools.ttLib import TTFont as _TT

def text_w(s, file="sans-600.ttf", size=16):
    """Real advance width of s in the embedded font, so layout matches what renders."""
    f = _TT(Path(__file__).parent / "fonts" / file)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return sum(hmtx[cmap.get(ord(c), cmap[32])][0] for c in s) * size / upm

def pill_w(s, px=7.2):
    return int(len(s) * px) + 22

def knoc8():
    layers = [
        ("01", "INTELLIGENCE", [("Hardware AI Agent", "beta", 2), ("Nigixmosha", "in development", 1), ("Layer-Memory", "experimental", 0)]),
        ("02", "SYSTEMS", [("KnocOS", "r&amp;d", 0), ("KnocLM Studio", "coming soon", 0)]),
        ("03", "SILICON", [("KNOC8 Silicon", "research", 0), ("Edge AI", "research", 0)]),
    ]
    rows = []
    for li, (num, name, items) in enumerate(layers):
        y = 150 + li * 82
        rows.append(f'<rect x="96" y="{y}" width="864" height="64" rx="10" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>')
        rows.append(f'<text class="mono" x="114" y="{y+38}" font-size="12" fill="{MUTE}" letter-spacing="1.2"><tspan fill="{AMBER}">{num}</tspan>  {name}</text>')
        x = 262
        for title, status, lvl in items:
            tw = round(text_w(title), 1)
            sw = round(text_w(status.replace("&amp;", "&"), "mono-400.ttf", 11) + 22, 1)
            fill = AMBER if lvl == 2 else "none"
            stroke = AMBER if lvl >= 1 else MUTE
            tcol = BG if lvl == 2 else (AMBER if lvl == 1 else SUB)
            pulse = ' class="live"' if lvl == 2 else ""
            rows.append(f'<text class="sans" x="{x}" y="{y+38}" font-size="16" font-weight="600" fill="{INK}">{title}</text>')
            rows.append(f'<g{pulse}><rect x="{x+tw+10}" y="{y+22}" width="{sw}" height="22" rx="11" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
                        f'<text class="mono" x="{x+tw+10+sw/2}" y="{y+37}" font-size="11" fill="{tcol}" text-anchor="middle">{status}</text></g>')
            x += tw + 10 + sw + 20
    bus = f'''<path d="M56 140V400" stroke="{LINE}" stroke-width="2"/>
    {"".join(f'<path d="M56 {182+i*82}H96" stroke="{LINE}" stroke-width="2"/><circle cx="56" cy="{182+i*82}" r="5" fill="{BG}" stroke="{AMBER}" stroke-width="2"/>' for i in range(3))}
    <path class="bus" pathLength="100" d="M56 140V400"/>
    <path class="bus" pathLength="100" style="animation-delay:-1.6s" d="M56 140V400"/>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 440" width="1000" height="440" role="img" aria-label="KNOC8: from intelligence to silicon">
  <style>
    {FONTS}
    .bus{{fill:none;stroke:{AMBER};stroke-width:2.5;stroke-linecap:round;stroke-dasharray:8 120;stroke-dashoffset:8;animation:bus 3.2s cubic-bezier(.45,0,.55,1) infinite}}
    @keyframes bus{{from{{stroke-dashoffset:8}}to{{stroke-dashoffset:-100}}}}
    .live{{animation:live 2s ease-in-out infinite}}@keyframes live{{50%{{opacity:.55}}}}
    .rise{{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}}@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
  </style>
  <rect x="1" y="1" width="998" height="438" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
  <text class="mono" x="40" y="56" font-size="13" fill="{AMBER}" letter-spacing="3">KNOC8 · FOUNDER</text>
  <text class="sans rise" x="38" y="100" font-size="38" font-weight="700" fill="{INK}" letter-spacing="-.2">From intelligence to silicon.</text>
  <text class="sans" x="600" y="70" font-size="14.5" fill="{SUB}">The company I started to build across the whole</text>
  <text class="sans" x="600" y="92" font-size="14.5" fill="{SUB}">stack: models, the software around them, and the</text>
  <text class="sans" x="600" y="114" font-size="14.5" fill="{SUB}">hardware they will run on.</text>
  {bus}
  {"".join(rows)}
  <text class="mono" x="96" y="418" font-size="11.5" fill="{MUTE}">an honest status on each: later layers are direction, not shipped technology.</text>
</svg>
'''

if __name__ == "__main__":
    (OUT / "knoc8.svg").write_text(knoc8(), encoding="utf-8")
    import embed_fonts  # every asset gets its fonts embedded, hand-written ones too
    for p in sorted(OUT.glob("*.svg")):
        embed_fonts.embed(p)
    print("built knoc8.svg, embedded fonts in", len(list(OUT.glob("*.svg"))), "files")
