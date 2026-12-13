"""Generates the animated SVG cards in assets/. Run: python scripts/build_cards.py"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
AMBER, INK, SUB, MUTE, LINE, BG, PANEL, EDGE = "#ffb547", "#f2efe9", "#a9b1bc", "#5d6672", "#1f242c", "#0c0e12", "#12161b", "#262c35"
FONTS = """.sans{font-family:'Segoe UI',-apple-system,'Helvetica Neue',Inter,Arial,sans-serif}
    .mono{font-family:ui-monospace,'SF Mono','Cascadia Code',Consolas,Menlo,monospace}
    @media (prefers-reduced-motion:reduce){*{animation:none!important}}"""

# ---------------------------------------------------------------- card art
# every art block lives in the box x 318..456, y 22..98
SCREEN = f'<rect x="318" y="22" width="138" height="76" rx="7" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>'

def art_cast():
    css = ".v{transform-box:fill-box;transform-origin:center;animation:v 1.1s ease-in-out infinite alternate}@keyframes v{from{transform:scaleY(.2)}to{transform:scaleY(1)}}"
    rows, colors = [], [AMBER, SUB, MUTE, "#d98e2b"]
    for r, c in enumerate(colors):
        y = 34 + r * 18
        rows.append(f'<text class="mono" x="320" y="{y+4}" font-size="9" fill="{MUTE}">v{r+1}</text>')
        for i in range(14):
            h = 4 + (i * 7 + r * 5) % 11
            rows.append(f'<rect class="v" style="animation-delay:-{(i*0.13+r*0.31)%1.1:.2f}s" x="{340+i*8}" y="{y-h/2:.1f}" width="4" height="{h}" rx="2" fill="{c}"/>')
    return css, "\n".join(rows)

def art_offline():
    css = ".x{animation:x 2.4s ease-in-out infinite}@keyframes x{0%,100%{opacity:.35}50%{opacity:1}}.l{transform-box:fill-box;transform-origin:left;animation:l 5s ease-in-out infinite}@keyframes l{0%{transform:scaleX(0)}20%,85%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
    lines = "".join(f'<rect class="l" style="animation-delay:{i*.3}s" x="332" y="{40+i*11}" width="{w}" height="4" rx="2" fill="{c}"/>' for i, (w, c) in enumerate([(56, AMBER), (66, MUTE), (48, MUTE), (60, MUTE), (38, MUTE)]))
    body = f'''<rect x="320" y="24" width="84" height="74" rx="6" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>{lines}
    <g class="x" transform="translate(430 52)" fill="none" stroke="{AMBER}" stroke-width="2" stroke-linecap="round">
      <path d="M-15 -4a22 22 0 0 1 30 0"/><path d="M-9 3a13 13 0 0 1 18 0"/><circle cx="0" cy="10" r="1.8" fill="{AMBER}"/><path d="M-16 -14L16 18"/></g>
    <text class="mono" x="430" y="90" font-size="9" fill="{AMBER}" text-anchor="middle" letter-spacing="1">OFFLINE</text>'''
    return css, body

def art_interview():
    css = ".b1{animation:a 4s infinite}.b2{animation:a 4s 1.3s infinite both}.b3{animation:a 4s 2.6s infinite both}@keyframes a{0%{opacity:0;transform:translateY(5px)}10%,80%{opacity:1;transform:none}95%,100%{opacity:0}}"
    body = f'''{SCREEN}
    <g class="b1"><rect x="328" y="32" width="78" height="16" rx="8" fill="{EDGE}"/><rect x="336" y="38" width="50" height="4" rx="2" fill="{SUB}"/></g>
    <g class="b2"><rect x="366" y="54" width="80" height="16" rx="8" fill="{AMBER}" fill-opacity=".18" stroke="{AMBER}" stroke-opacity=".5"/><rect x="376" y="60" width="56" height="4" rx="2" fill="{AMBER}"/></g>
    <g class="b3"><rect x="328" y="76" width="62" height="16" rx="8" fill="{EDGE}"/><rect x="336" y="82" width="34" height="4" rx="2" fill="{SUB}"/></g>'''
    return css, body

def art_gauge():
    css = ".n{transform-origin:387px 84px;animation:n 3.2s cubic-bezier(.5,0,.3,1) infinite alternate}@keyframes n{from{transform:rotate(-70deg)}to{transform:rotate(62deg)}}"
    ticks = "".join(f'<line x1="387" y1="34" x2="387" y2="{40 if i%3 else 44}" stroke="{MUTE if i<8 else AMBER}" stroke-width="2" transform="rotate({-80+i*16} 387 84)"/>' for i in range(11))
    body = f'''<path d="M335 84a52 52 0 0 1 104 0" fill="none" stroke="{EDGE}" stroke-width="6" stroke-linecap="round"/>
    <path d="M422 47a52 52 0 0 1 17 37" fill="none" stroke="{AMBER}" stroke-width="6" stroke-linecap="round"/>{ticks}
    <g class="n"><line x1="387" y1="84" x2="387" y2="44" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/></g>
    <circle cx="387" cy="84" r="5" fill="{BG}" stroke="{INK}" stroke-width="2"/>
    <text class="mono" x="387" y="99" font-size="9" fill="{MUTE}" text-anchor="middle">25 signals</text>'''
    return css, body

def art_face():
    css = ".e{transform-box:fill-box;transform-origin:center;animation:e 4s infinite}@keyframes e{0%,44%,50%,100%{transform:scaleY(1)}47%{transform:scaleY(.1)}}.m{transform-box:fill-box;transform-origin:center;animation:m .5s ease-in-out infinite alternate}@keyframes m{from{transform:scaleY(.3)}to{transform:scaleY(1)}}"
    mouth = "".join(f'<rect class="m" style="animation-delay:-{i*.11:.2f}s" x="{373+i*6}" y="70" width="3" height="12" rx="1.5" fill="{AMBER}"/>' for i in range(5))
    body = f'''<rect x="338" y="24" width="98" height="70" rx="8" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>
    <rect x="344" y="30" width="86" height="58" rx="4" fill="#07080a"/>
    <rect class="e" x="364" y="42" width="12" height="18" rx="5" fill="{INK}"/><rect class="e" x="398" y="42" width="12" height="18" rx="5" fill="{INK}"/>{mouth}
    <rect x="330" y="40" width="8" height="4" fill="{MUTE}"/><rect x="330" y="52" width="8" height="4" fill="{MUTE}"/><rect x="330" y="64" width="8" height="4" fill="{MUTE}"/>'''
    return css, body

def art_sos():
    css = (".s{fill:%s;stroke:%s;animation:s 3.6s infinite}@keyframes s{0%%,100%%{fill:%s;stroke:%s}8%%,30%%{fill:#2a2110;stroke:%s}}"
           ".alert{animation:al 3.6s infinite}@keyframes al{0%%,62%%{opacity:0}70%%,92%%{opacity:1}100%%{opacity:0}}") % (PANEL, EDGE, PANEL, EDGE, AMBER)
    steps = []
    for i, word in enumerate(["palm", "thumb", "fist"]):
        x = 320 + i * 46
        steps.append(f'<rect class="s" style="animation-delay:{i*.9}s" x="{x}" y="26" width="40" height="40" rx="8" stroke-width="1.5"/><text class="mono" x="{x+20}" y="50" font-size="10" fill="{SUB}" text-anchor="middle">{word}</text>')
    body = "\n".join(steps) + f'''
    <path d="M342 66v6M388 66v6M434 66v6M342 72H434" fill="none" stroke="{EDGE}" stroke-width="1.5"/>
    <g class="alert"><rect x="360" y="78" width="56" height="18" rx="9" fill="{AMBER}"/><text class="mono" x="388" y="91" font-size="10" font-weight="700" fill="{BG}" text-anchor="middle">SOS ↑</text></g>'''
    return css, body

def art_rings():
    css = ".r{transform-box:fill-box;transform-origin:center;animation:r 2.4s ease-out infinite}@keyframes r{from{opacity:.9;transform:scale(.4)}to{opacity:0;transform:scale(1.6)}}"
    pins = "".join(f'<rect x="{352+i*8}" y="80" width="3" height="8" fill="{MUTE}"/>' for i in range(6))
    body = f'''<circle class="r" cx="420" cy="42" r="18" fill="none" stroke="{AMBER}" stroke-width="1.5"/>
    <circle class="r" style="animation-delay:-1.2s" cx="420" cy="42" r="18" fill="none" stroke="{AMBER}" stroke-width="1.5"/>
    <rect x="340" y="40" width="60" height="42" rx="4" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>{pins}
    <rect x="356" y="50" width="28" height="22" rx="2" fill="#07080a" stroke="{MUTE}"/>
    <text class="mono" x="370" y="64" font-size="7" fill="{SUB}" text-anchor="middle">ESP32</text>
    <path d="M400 52L414 46" stroke="{MUTE}" stroke-width="1.5"/><circle cx="420" cy="42" r="3" fill="{AMBER}"/>'''
    return css, body

def art_link():
    css = ".pk{animation:pk 1.6s linear infinite}@keyframes pk{from{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}to{transform:translateX(52px);opacity:0}}"
    body = f'''<rect x="322" y="28" width="26" height="22" rx="5" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/><text class="mono" x="335" y="43" font-size="7" fill="{SUB}" text-anchor="middle">hand</text>
    <rect x="322" y="68" width="26" height="22" rx="5" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/><text class="mono" x="335" y="83" font-size="7" fill="{SUB}" text-anchor="middle">leg</text>
    <path d="M348 39H362V59H372M348 79H362V59" fill="none" stroke="{EDGE}" stroke-width="1.5"/>
    <circle class="pk" cx="358" cy="59" r="3" fill="{AMBER}"/><circle class="pk" style="animation-delay:-.8s" cx="358" cy="59" r="3" fill="{AMBER}"/>
    <rect x="410" y="36" width="46" height="46" rx="5" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>
    <path d="M372 59H410" stroke="{EDGE}" stroke-width="1.5" stroke-dasharray="3 3"/>
    <rect x="420" y="62" width="10" height="10" fill="{AMBER}"/><rect x="438" y="50" width="10" height="22" fill="{MUTE}"/>'''
    return css, body

def art_asm():
    css = ".t{animation:t 6s steps(1) infinite both}@keyframes t{0%{opacity:0}5%,88%{opacity:1}100%{opacity:0}}.ok{animation:ok 6s infinite}@keyframes ok{0%,55%{opacity:0}60%,88%{opacity:1}100%{opacity:0}}"
    code = [("mov", " x8, #198"), ("svc", " #0"), ("mov", " x8, #202"), ("svc", " #0")]
    lines = "".join(f'<text class="mono t" style="animation-delay:{i*.5}s" x="328" y="{40+i*12}" font-size="9.5"><tspan fill="{AMBER}">{op}</tspan><tspan fill="{SUB}">{arg}</tspan></text>' for i, (op, arg) in enumerate(code))
    body = f'''{SCREEN}{lines}
    <g class="ok"><rect x="326" y="82" width="122" height="12" rx="3" fill="{AMBER}" fill-opacity=".15"/><text class="mono" x="330" y="91" font-size="9" fill="{AMBER}">HTTP/1.1 200 OK</text></g>'''
    return css, body

def art_launcher():
    css = ".st{animation:tw 2.2s ease-in-out infinite alternate}@keyframes tw{from{opacity:.15}to{opacity:1}}.c{animation:c 1s steps(1) infinite}@keyframes c{50%{opacity:0}}"
    stars = "".join(f'<circle class="st" style="animation-delay:-{(i*.37)%2.2:.2f}s" cx="{332+(i*37)%110}" cy="{32+(i*23)%34}" r="{1 if i%3 else 1.5}" fill="{INK}"/>' for i in range(16))
    body = f'''<rect x="322" y="24" width="130" height="74" rx="8" fill="#07080a" stroke="{EDGE}" stroke-width="2"/>
    <ellipse cx="387" cy="100" rx="70" ry="22" fill="{AMBER}" fill-opacity=".12"/>{stars}
    <text class="mono" x="332" y="88" font-size="10" fill="{SUB}">~ $ <tspan fill="{AMBER}">_</tspan></text>
    <rect class="c" x="366" y="80" width="6" height="10" fill="{AMBER}"/>'''
    return css, body

def art_morse():
    seq = [6, 6, 6, 0, 16, 16, 16, 0, 6, 6, 6]  # S O S
    css = ".mx{animation:mx 2.6s linear infinite}@keyframes mx{from{transform:translateX(0)}to{transform:translateX(-118px)}}.tc{animation:tc .45s steps(1) infinite}@keyframes tc{50%{opacity:.2}}"
    x, marks = 360, []
    for rep in range(2):
        for w in seq:
            if w:
                marks.append(f'<rect x="{x}" y="57" width="{w}" height="6" rx="3" fill="{AMBER}"/>')
            x += (w or 8) + 4
    body = f'''<defs><clipPath id="beam"><rect x="352" y="40" width="68" height="40"/></clipPath></defs>
    <rect x="320" y="46" width="30" height="28" rx="5" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/><circle class="tc" cx="341" cy="60" r="5" fill="{AMBER}"/>
    <g clip-path="url(#beam)"><g class="mx">{"".join(marks)}</g></g>
    <rect x="422" y="44" width="34" height="32" rx="6" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/><circle cx="439" cy="60" r="8" fill="none" stroke="{SUB}" stroke-width="1.5"/><circle cx="439" cy="60" r="3" fill="{SUB}"/>
    <text class="mono" x="388" y="94" font-size="9" fill="{MUTE}" text-anchor="middle">... --- ...</text>'''
    return css, body

def art_heatmap():
    css = ".h{animation:h 3s ease-in-out infinite alternate}@keyframes h{from{opacity:.15}to{opacity:1}}"
    cells = []
    for i in range(36):
        r, c = divmod(i, 9)
        hot = (i * 17) % 7 == 0
        cells.append(f'<rect class="h" style="animation-delay:-{(i*.41)%3:.2f}s" x="{322+c*15}" y="{30+r*15}" width="12" height="12" rx="2" fill="{AMBER if hot else MUTE}"/>')
    return css, "".join(cells) + f'<text class="mono" x="322" y="98" font-size="9" fill="{MUTE}">layer 0 → 35</text>'

# ---------------------------------------------------------------- cards
CARDS = [
    ("nigixmosha", "agentic ai / audio", "Nigixmosha", 28, art_cast, "→ nigixmosha",
     ["Turns a novel chapter into a full-cast audiobook. An AI",
      "director finds every character, casts a voice that fits",
      "them, and performs each line with emotion. 40+ languages."]),
    ("crimegpt", "agentic ai / public safety", "CrimeGPT", 28, art_offline, "→ Crime-Gpt",
     ["Offline AI crime documentation and legal intelligence",
      "for police. No internet, no cloud, no data leak. Built for",
      "Kanad S.H.I.E.L.D. 2026, Ahmedabad Cyber Crime Branch."]),
    ("knoc-interview", "agentic ai / voice", "Knoc Interview", 28, art_interview, "→ knoc_interview",
     ["AI interview prep for Android: live voice interviews,",
      "adaptive follow-up questions, hints, and a performance",
      "summary at the end. FastAPI + MongoDB Atlas backend."]),
    ("trust-ai", "ai / security", "trust-ai", 28, art_gauge, "→ Trust",
     ["Fraud, risk and account-takeover detection for Node.js.",
      "A rule engine scores 25 signals across 6 categories; the",
      "model only explains the decision. Zero dependencies."]),
    ("voice-assistant", "ai + hardware", "ESP32 Voice Assistant", 24, art_face, "→ voice_assistant_upgrade",
     ["Talk to a tiny ESP32 gadget with an OLED face. It thinks",
      "on a FastAPI server over WebSocket and answers out loud:",
      "the device is the ears and mouth, the server is the brain."]),
    ("sos-detection", "ai + vision / safety", "SOS Signal Detection", 24, art_sos, "→ video_sos_detection",
     ["Watches a camera for the silent Signal for Help gesture",
      "(palm, thumb tucked, fist) with MediaPipe hand tracking",
      "and pushes an SOS alert to a live dashboard."]),
    ("crash-alert", "iot / emergency", "Crash Alert Device", 26, art_rings, "→ crashing_alert_devices-",
     ["An ESP32 in the vehicle streams telemetry. When it reports",
      "a crash, the backend logs the alert and sends a WhatsApp",
      "message to the driver's emergency contacts."]),
    ("gesture-controller", "iot / real-time", "Motion Controller", 26, art_link, "→ gesture_control_game",
     ["Play with your hands and legs: two ESP32 + MPU6050 nodes",
      "send motion over ESP-NOW to a receiver, then over USB",
      "serial and WebSocket into a Next.js game."]),
    ("arm64-server", "systems / assembly", "ARM64 Web Server", 28, art_asm, "→ assemble_web_server_library",
     ["An HTTP/JSON API server library in pure ARM64 assembly.",
      "No libc, no C runtime, just raw Linux syscalls, with",
      "route-based handlers out of the box."]),
    ("ai-launcher", "systems / android", "AI Launcher", 28, art_launcher, "→ ai_launcher",
     ["A terminal-style Android home screen for 2 GB tablets.",
      "~50 KB release APK, zero dependencies, ~4 MB heap at",
      "idle, and a wallpaper drawn in code, not loaded."]),
    ("morse-chat", "systems / optical link", "Morse-Chat", 28, art_morse, "→ Morse-Chat",
     ["Two phones talk with light. One torch blinks Morse, the",
      "other phone's camera decodes it in real time. No internet,",
      "no Bluetooth, no SIM."]),
    ("qwen-sensitivity", "ml research", "Layer Sensitivity", 26, art_heatmap, "→ transformer-parameter-sensitivity",
     ["Perturbing Qwen2.5-3B one layer at a time to see which",
      "of its 36 layers matter for which kinds of task.",
      "Experiment 1, the full layer scan: done."]),
]

def card(slug, label, title, size, art, foot, desc):
    css, body = art()
    lines = "\n  ".join(f'<text class="sans" x="28" y="{118+i*21}" font-size="14.5" fill="{SUB}">{escape(l)}</text>' for i, l in enumerate(desc))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 214" width="480" height="214" role="img" aria-label="{escape(title)}">
  <style>
    {FONTS}
    {css}
  </style>
  <rect x="1" y="1" width="478" height="212" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
  {body}
  <text class="mono" x="28" y="42" font-size="12" fill="{AMBER}" letter-spacing=".5">{escape(label)}</text>
  <text class="sans" x="27" y="82" font-size="{size}" font-weight="700" fill="{INK}" letter-spacing="-.5">{escape(title)}</text>
  {lines}
  <line x1="28" y1="174" x2="452" y2="174" stroke="#1a1f26"/>
  <text class="mono" x="28" y="196" font-size="12.5" fill="{MUTE}">{escape(foot)}</text>
</svg>
'''

# ---------------------------------------------------------------- KNOC8 stack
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
        x = 272
        for title, status, lvl in items:
            tw = int(len(title) * 8.7)
            sw = pill_w(status.replace("&amp;", "&"), 6.6)
            fill = AMBER if lvl == 2 else "none"
            stroke = AMBER if lvl >= 1 else MUTE
            tcol = BG if lvl == 2 else (AMBER if lvl == 1 else SUB)
            pulse = ' class="live"' if lvl == 2 else ""
            rows.append(f'<text class="sans" x="{x}" y="{y+38}" font-size="16" font-weight="600" fill="{INK}">{title}</text>')
            rows.append(f'<g{pulse}><rect x="{x+tw+10}" y="{y+22}" width="{sw}" height="22" rx="11" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
                        f'<text class="mono" x="{x+tw+10+sw/2}" y="{y+37}" font-size="11" fill="{tcol}" text-anchor="middle">{status}</text></g>')
            x += tw + sw + 24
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
  <text class="sans rise" x="38" y="100" font-size="38" font-weight="700" fill="{INK}" letter-spacing="-1">From intelligence to silicon.</text>
  <text class="sans" x="600" y="70" font-size="14.5" fill="{SUB}">The company I started to build across the whole</text>
  <text class="sans" x="600" y="92" font-size="14.5" fill="{SUB}">stack: models, the software around them, and the</text>
  <text class="sans" x="600" y="114" font-size="14.5" fill="{SUB}">hardware they will run on.</text>
  {bus}
  {"".join(rows)}
  <text class="mono" x="96" y="418" font-size="11.5" fill="{MUTE}">an honest status on each: later layers are direction, not shipped technology.</text>
</svg>
'''

# ---------------------------------------------------------------- Knoc8 hardware agent
def agent():
    steps = ["listening…", "opening YouTube", "searching Google", "asking an AI"]
    step_svg = "".join(f'<text class="mono step s{i}" style="animation-delay:{i*2}s" x="734" y="63" font-size="13" fill="{INK}">{s}</text>' for i, s in enumerate(steps))
    bars = "".join(f'<rect class="vb" style="animation-delay:-{i*.13:.2f}s" x="{872+i*7}" y="50" width="3.5" height="16" rx="1.75" fill="{AMBER}"/>' for i in range(5))
    chips = ["works offline", "never types a password", "page text is never a command"]
    cx, chip_svg = 56, []
    for c in chips:
        w = pill_w(c, 7.3)
        chip_svg.append(f'<rect x="{cx}" y="236" width="{w}" height="28" rx="14" fill="{PANEL}" stroke="{EDGE}"/><text class="mono" x="{cx+w/2}" y="254" font-size="12" fill="{SUB}" text-anchor="middle">{c}</text>')
        cx += w + 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="1000" height="300" role="img" aria-label="Knoc8 Hardware AI Agent: a desk companion that runs your Windows PC by voice">
  <style>
    {FONTS}
    .step{{animation:step 8s infinite both}}
    @media (prefers-reduced-motion:reduce){{.step{{opacity:0}}.s0{{opacity:1}}}}
    @keyframes step{{0%{{opacity:0;transform:translateY(4px)}}3%,22%{{opacity:1;transform:none}}25%,100%{{opacity:0}}}}
    .vb{{transform-box:fill-box;transform-origin:center;animation:vb .55s ease-in-out infinite alternate}}@keyframes vb{{from{{transform:scaleY(.25)}}to{{transform:scaleY(1)}}}}
    .eye{{transform-box:fill-box;transform-origin:center;animation:eye 5s infinite}}@keyframes eye{{0%,46%,52%,100%{{transform:scaleY(1)}}49%{{transform:scaleY(.1)}}}}
    .glow{{animation:glow 2.6s ease-in-out infinite}}@keyframes glow{{50%{{opacity:.35}}}}
    .wire{{fill:none;stroke:{AMBER};stroke-width:2;stroke-dasharray:5 90;stroke-linecap:round;animation:wire 2.4s linear infinite}}@keyframes wire{{from{{stroke-dashoffset:95}}to{{stroke-dashoffset:0}}}}
    .dot{{animation:dot 1.2s ease-in-out infinite}}@keyframes dot{{50%{{opacity:.2}}}}
  </style>
  <defs><radialGradient id="g" cx="800" cy="190" r="170" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{AMBER}" stop-opacity=".13"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient></defs>
  <rect x="1" y="1" width="998" height="298" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
  <rect x="2" y="2" width="996" height="296" rx="13" fill="url(#g)"/>

  <text class="mono" x="56" y="58" font-size="13" fill="{AMBER}" letter-spacing="2">FLAGSHIP · HARDWARE AI AGENT</text>
  <rect x="346" y="42" width="52" height="22" rx="11" fill="{AMBER}"/><text class="mono" x="372" y="57" font-size="11" font-weight="700" fill="{BG}" text-anchor="middle">BETA</text>
  <text class="sans" x="54" y="118" font-size="52" font-weight="700" fill="{INK}" letter-spacing="-1.5">Knoc8</text>
  <text class="sans" x="56" y="160" font-size="18" fill="{SUB}">A tiny desk companion that runs your Windows PC by voice.</text>
  <text class="sans" x="56" y="186" font-size="18" fill="{SUB}">Private, fully local, and a little bit alive. Hold the button, ask,</text>
  <text class="sans" x="56" y="212" font-size="18" fill="{SUB}">and it opens YouTube, searches Google, asks an AI.</text>
  {"".join(chip_svg)}

  <!-- on-screen pill -->
  <rect x="708" y="40" width="200" height="36" rx="18" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>
  <circle class="dot" cx="722" cy="58" r="4" fill="{AMBER}"/>
  {step_svg}{bars}
  <path class="wire" pathLength="100" d="M800 116V80"/>
  <path d="M800 116V80" stroke="{EDGE}" stroke-dasharray="2 4" stroke-width="1.5"/>

  <!-- the cube -->
  <ellipse class="glow" cx="800" cy="262" rx="78" ry="12" fill="{AMBER}" fill-opacity=".14"/>
  <path d="M800 122L862 153L800 184L738 153Z" fill="#1b2027" stroke="#323a45" stroke-width="1.5"/>
  <path d="M738 153L800 184V256L738 225Z" fill="#11151a" stroke="#2a313b" stroke-width="1.5"/>
  <path d="M800 184L862 153V225L800 256Z" fill="#161a20" stroke="#2a313b" stroke-width="1.5"/>
  <g transform="matrix(1 -.5 0 1 800 184)">
    <rect x="8" y="10" width="46" height="46" rx="6" fill="#07080a"/>
    <rect class="eye" x="17" y="22" width="8" height="14" rx="4" fill="{AMBER}"/>
    <rect class="eye" x="37" y="22" width="8" height="14" rx="4" fill="{AMBER}"/>
    <path d="M24 44q7 5 14 0" fill="none" stroke="{AMBER}" stroke-width="2" stroke-linecap="round"/>
  </g>
  <path d="M770 240C770 270 860 285 930 270S980 250 998 252" fill="none" stroke="#2a313b" stroke-width="4" stroke-linecap="round"/>
  <text class="mono" x="900" y="232" font-size="10" fill="{MUTE}">USB-C</text>
</svg>
'''

if __name__ == "__main__":
    for slug, *rest in CARDS:
        (OUT / f"{slug}.svg").write_text(card(slug, *rest), encoding="utf-8")
    (OUT / "knoc8.svg").write_text(knoc8(), encoding="utf-8")
    (OUT / "knoc8-agent.svg").write_text(agent(), encoding="utf-8")
    print("wrote", len(CARDS) + 2, "files")
