#!/usr/bin/env python3
"""Render the futuristic HUD assets for the profile and for each repo README.

Self-made SVG with CSS animation, no external fonts, images or services.
Every word on these images is written here by hand; no numbers are invented.

    python3 scripts/render_hud.py profile          # writes assets/hud/*
    python3 scripts/render_hud.py repo <slug> <out_dir>   # banner + social preview SVGs
"""
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "Georgia,'Times New Roman',serif"

DARK = dict(bg="#090A09", bg2="#0d0f0d", ink="#F4F5F2", dim="#9a9c96", grid="#1a1b1a",
            c1="#00FF66", c2="#B6FF2E", c3="#00FF66", warn="#B6FF2E", glow=1)
LIGHT = dict(bg="#F4F5F2", bg2="#eceeea", ink="#111211", dim="#54564f", grid="#e2e3df",
             c1="#00A84A", c2="#5f9a00", c3="#00A84A", warn="#5f9a00", glow=0)

# name, repo (None = private), demo, accent, tags, tagline (true, plain, no numbers we cannot back)
PROJECTS = [
    ("Tend", None, "https://tend.krishnaanubhav.com", "c3", ["macOS", "local-first"],
     "A free, local-first care tool for Apple silicon Macs: measures what slows it, explains it, and changes nothing until you approve."),
    ("AuthPilot", "authpilot", "https://authpilot.krishnaanubhav.com", "c1", ["TypeScript", "AI agents"],
     "What it takes to let users connect an app to your AI agent: reviewed OAuth guides plus live checks with first-party sources."),
    ("volfit", "volfit", "https://heykav.github.io/volfit/", "c2", ["JavaScript", "options"],
     "Live Deribit option book to implied vols, a raw SVI smile per expiry, arbitrage checks and a 3D surface. All in the browser."),
    ("Rivet", "pe-financial-calculator", "https://heykav.github.io/pe-financial-calculator/", "c1", ["JavaScript", "LBO / DCF"],
     "A browser LBO and DCF calculator for a first-pass look at a deal. Illustrative: gross returns, no full three-statement model."),
    ("vanna", "vanna", "https://heykav.github.io/vanna/", "c2", ["Python", "derivatives"],
     "Black-Scholes and binomial pricing, with each trade's P&L split into Greeks and an honest residual."),
    ("QuantDeck", "quantdeck", "https://heykav.github.io/quantdeck/", "c3", ["Python", "backtesting"],
     "Event-driven backtesting: market orders filled at the next bar's open plus slippage. Offline on CSV, no live trading."),
    ("MicroPrice-Rust", "microprice-rust", "https://heykav.github.io/microprice-rust/", "c1", ["Rust", "market microstructure"],
     "A Markov-chain micro-price estimator. Research code on synthetic data; the README shows it does not beat the mid."),
    ("fpga-sim-core", "fpga-sim-core", None, "c2", ["C++20", "simulation"],
     "A cycle model of an FPGA-style tick-to-trade path: PCS framing, ITCH 5.0, order book, DMA. Simulated cycles, not hardware."),
    ("photoface", "photoface", None, "c3", ["Python", "desktop"],
     "A local desktop app that finds, clusters and lets you correct faces in a photo library. Fixes you make stay pinned."),
    ("OpenResume Live", "openresume-live", "https://heykav.github.io/openresume-live/", "c1", ["TypeScript", "no AI"],
     "A browser resume and portfolio editor with live preview. No account, no server; your draft stays on your device."),
    ("krishnaanubhav.com", None, "https://krishnaanubhav.com", "c2", ["writing", "finance"],
     "My site and newsletter: how businesses are valued, explained in normal-human language."),
]

STACK = ["Python", "TypeScript", "Rust", "C++20", "JavaScript", "React", "Next.js", "NumPy", "pandas",
         "PySide6", "OpenCV", "Playwright", "GitHub Actions", "SVG + CSS"]


def slug(name):
    return name.lower().replace(" ", "-").replace(".", "-")


def wrap(text, width):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def defs(p, w, h, extra=""):
    glow = ('<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>') if p["glow"] else \
           '<filter id="glow"><feOffset dx="0" dy="0"/></filter>'
    return f"""<defs>
<linearGradient id="bgG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p['bg']}"/><stop offset="1" stop-color="{p['bg2']}"/></linearGradient>
<linearGradient id="neon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p['c1']}"/><stop offset=".7" stop-color="{p['c2']}"/><stop offset="1" stop-color="{p['c2']}" stop-opacity=".2"/></linearGradient>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{p['grid']}" stroke-width="1"/></pattern>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{p['ink']}" opacity=".035"/></pattern>
<clipPath id="clip"><rect width="{w}" height="{h}" rx="16"/></clipPath>
{glow}{extra}
</defs>"""


BASE_CSS = """
.f{font-family:%s}.s{font-family:%s}
.blink{animation:blink 1.1s steps(1) infinite}
.pulse{animation:pulse 2.6s ease-in-out infinite}
.sweep{animation:sweep 5.5s linear infinite}
.spin{transform-box:fill-box;transform-origin:center;animation:spin 22s linear infinite}
.spinr{transform-box:fill-box;transform-origin:center;animation:spin 34s linear infinite reverse}
.dash{stroke-dasharray:14 10;animation:dash 3s linear infinite}
.glitch{animation:glitch 6s steps(1) infinite}
@keyframes blink{50%%{opacity:0}}
@keyframes pulse{0%%,100%%{opacity:.35}50%%{opacity:1}}
@keyframes sweep{from{transform:translateX(-25%%)}to{transform:translateX(125%%)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes dash{to{stroke-dashoffset:-48}}
@keyframes glitch{0%%,92%%,100%%{transform:none;opacity:1}93%%{transform:translate(3px,-1px);opacity:.8}95%%{transform:translate(-3px,1px)}97%%{transform:translate(1px,0);opacity:.9}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % (MONO, SANS)


def brackets(p, w, h, inset=14, size=22, color=None):
    c = color or p["c1"]
    pts = [(inset, inset, 1, 1), (w - inset, inset, -1, 1), (inset, h - inset, 1, -1), (w - inset, h - inset, -1, -1)]
    return "".join(f'<path d="M{x} {y + size * sy}V{y}H{x + size * sx}" fill="none" stroke="{c}" stroke-width="2"/>'
                   for x, y, sx, sy in pts)


def floor(p, w, h, top):
    """Perspective grid floor that scrolls toward the viewer."""
    cx = w / 2
    lines = []
    for i in range(-14, 15):
        lines.append(f'<line x1="{cx + i * 18}" y1="{top}" x2="{cx + i * 120}" y2="{h}"/>')
    horiz = "".join(f'<line class="fl" x1="0" x2="{w}" y1="{top}" y2="{top}" style="animation-delay:-{k * 0.75}s"/>' for k in range(6))
    return f"""<style>.fl{{animation:fl 4.5s linear infinite}}@keyframes fl{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:.9}}100%{{transform:translateY({h - top}px);opacity:.9}}}}</style>
<g stroke="{p['c2']}" stroke-width="1" opacity=".45">{''.join(lines)}</g>
<g stroke="{p['c1']}" stroke-width="1" opacity=".5">{horiz}</g>
<rect y="{top - 2}" width="{w}" height="3" fill="url(#neon)" opacity=".9" filter="url(#glow)"/>"""


def hero(p):
    w, h = 1200, 400
    rings = f"""<g transform="translate(985 168)" opacity=".9">
<circle r="118" fill="none" stroke="{p['c1']}" stroke-opacity=".25"/>
<g class="spin"><circle r="96" fill="none" stroke="{p['c1']}" stroke-width="2" stroke-dasharray="40 14 4 14"/></g>
<g class="spinr"><circle r="72" fill="none" stroke="{p['c2']}" stroke-width="2" stroke-dasharray="90 30"/></g>
<g class="spin"><circle r="48" fill="none" stroke="{p['c3']}" stroke-width="1.5" stroke-dasharray="6 6"/></g>
<circle r="20" fill="{p['c2']}" opacity=".15" class="pulse"/><circle r="6" fill="{p['c2']}" filter="url(#glow)"/>
<g class="spin"><circle cx="96" r="5" fill="{p['c1']}" filter="url(#glow)"/></g>
<g class="spinr"><circle cx="-72" r="4" fill="{p['c3']}" filter="url(#glow)"/></g>
<text y="150" text-anchor="middle" class="f" font-size="11" fill="{p['dim']}" letter-spacing="3">MODEL · BUILD · SHIP</text>
</g>"""
    ticks = "".join(f'<rect x="{60 + i * 9}" y="330" width="5" height="{6 + (i * 37) % 22}" fill="{p["c1"]}" opacity=".6" class="pulse" style="animation-delay:-{(i % 7) * .3}s"/>' for i in range(34))
    name = "KRISHNA ANUBHAV"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">Krishna Anubhav: investment banking associate who builds products</title>
{defs(p, w, h)}<style>{BASE_CSS}</style>
<g clip-path="url(#clip)">
<rect width="{w}" height="{h}" fill="url(#bgG)"/>
<rect width="{w}" height="{h}" fill="url(#grid)" opacity=".55"/>
{floor(p, w, h, 300)}
<rect width="{w}" height="{h}" fill="url(#scan)"/>
<rect class="sweep" x="0" y="0" width="160" height="{h}" fill="{p['c1']}" opacity=".05"/>
{rings}
<text x="60" y="78" class="f" font-size="14" fill="{p['c1']}" letter-spacing="4">// SYS.ONLINE <tspan fill="{p['c3']}" class="blink">●</tspan>  USER: heykav</text>
<g class="glitch">
<text x="57" y="166" class="s" font-size="68" font-weight="800" fill="{p['c2']}" opacity=".25" letter-spacing="2">{name}</text>
<text x="63" y="162" class="s" font-size="68" font-weight="800" fill="{p['c1']}" opacity=".25" letter-spacing="2">{name}</text>
<text x="60" y="164" class="s" font-size="68" font-weight="800" fill="{p['ink']}" letter-spacing="2">{name}</text>
</g>
<text x="60" y="212" class="s" font-size="24" fill="{p['ink']}" opacity=".9">Investment banking associate who builds products.</text>
<text x="60" y="248" class="f" font-size="16" fill="{p['dim']}">Wall Street brain, normal-human language<tspan fill="{p['c2']}" class="blink"> ▌</tspan></text>
<text x="60" y="284" class="f" font-size="13" fill="{p['c1']}" letter-spacing="2">[ FINANCE ]  [ QUANT ]  [ PRODUCT ]  [ ENGINEERING ]</text>
{ticks}
{brackets(p, w, h)}
</g></svg>"""


def terminal(p):
    w, h = 1200, 270
    lines = [
        ("$", "whoami", "c1"),
        (">", "Krishna Anubhav · investment banking associate who builds products", "ink"),
        ("$", "cat focus.txt", "c1"),
        (">", "valuation, derivatives, market microstructure, tools people actually use", "ink"),
        ("$", "ls ./shipping", "c1"),
        (">", "tend  authpilot  volfit  rivet  vanna  quantdeck  microprice-rust  ...", "c3"),
        ("$", "echo $RULE", "c1"),
        (">", "don't trust a number until you've rebuilt the model behind it", "c2"),
    ]
    rows, css = [], []
    step = 1.1
    for i, (pr, txt, col) in enumerate(lines):
        y = 78 + i * 23
        width = (len(txt) + 2) * 8.6 + 6
        t0 = i * step
        css.append(f".r{i}{{animation:ty{i} 14s steps({len(txt) + 2}) infinite}}"
                   f"@keyframes ty{i}{{0%,{t0 / 14 * 100:.1f}%{{width:0}}{(t0 + step * .8) / 14 * 100:.1f}%,96%{{width:{width}px}}100%{{width:0}}}}")
        rows.append(f'<clipPath id="cp{i}"><rect class="r{i}" x="40" y="{y - 16}" height="22" width="{width}"/></clipPath>'
                    f'<g clip-path="url(#cp{i})"><text x="44" y="{y}" class="f" font-size="14.3">'
                    f'<tspan fill="{p["dim"]}">{pr}&#160;</tspan><tspan fill="{p[col]}">{escape(txt)}</tspan></text></g>')
    dots = "".join(f'<circle cx="{40 + i * 20}" cy="26" r="6" fill="{c}"/>' for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">Terminal: whoami. Krishna Anubhav, investment banking associate who builds products. Focus: valuation, derivatives, market microstructure, tools people actually use. Rule: do not trust a number until you have rebuilt the model behind it.</title>
{defs(p, w, h)}<style>{BASE_CSS}{''.join(css)}</style>
<g clip-path="url(#clip)">
<rect width="{w}" height="{h}" fill="url(#bgG)"/><rect width="{w}" height="{h}" fill="url(#scan)"/>
<rect width="{w}" height="52" fill="{p['grid']}" opacity=".45"/>{dots}
<text x="{w / 2}" y="31" text-anchor="middle" class="f" font-size="13" fill="{p['dim']}">heykav@github: ~ (zsh)</text>
{''.join(rows)}
<text x="{w - 40}" y="{h - 20}" text-anchor="end" class="f" font-size="11" fill="{p['dim']}" letter-spacing="2">UPLINK <tspan fill="{p['c3']}" class="pulse">■■■■□</tspan></text>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="url(#neon)" stroke-opacity=".7"/>
</svg>"""


def card(p, proj, idx):
    name, repo, demo, acc, tags, tag = proj
    w, h = 600, 220
    a = p[acc]
    body = "".join(f'<text x="28" y="{108 + i * 22}" class="f" font-size="13" fill="{p["ink"]}" opacity=".8">{escape(l)}</text>'
                   for i, l in enumerate(wrap(tag, 62)[:3]))
    x = 28
    chips = ""
    for t in tags:
        tw = len(t) * 7.4 + 20
        chips += f'<rect x="{x}" y="176" width="{tw}" height="24" rx="12" fill="{a}" fill-opacity=".12" stroke="{a}" stroke-opacity=".5"/><text x="{x + 10}" y="192" class="f" font-size="12" fill="{a}">{escape(t)}</text>'
        x += tw + 8
    status = "LIVE" if demo else "SOURCE"
    scol = p["c3"] if demo else p["dim"]
    where = "private repo · site only" if not repo else f"github.com/heykav/{repo}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{escape(name)}</title><desc id="d">{escape(tag)}</desc>
{defs(p, w, h)}<style>{BASE_CSS}</style>
<g clip-path="url(#clip)">
<rect width="{w}" height="{h}" fill="url(#bgG)"/><rect width="{w}" height="{h}" fill="url(#grid)" opacity=".35"/><rect width="{w}" height="{h}" fill="url(#scan)"/>
<rect class="sweep" style="animation-delay:-{idx * .7}s" width="90" height="{h}" fill="{a}" opacity=".06"/>
<rect width="6" height="{h}" fill="{a}" filter="url(#glow)"/>
<text x="28" y="40" class="f" font-size="11" fill="{p['dim']}" letter-spacing="3">MODULE_{idx + 1:02d} · {escape(where)}</text>
<text x="28" y="76" class="s" font-size="30" font-weight="800" fill="{p['ink']}">{escape(name)}</text>
<g transform="translate({w - 108} 26)"><rect width="84" height="24" rx="4" fill="none" stroke="{scol}"/><circle cx="14" cy="12" r="4" fill="{scol}" class="pulse"/><text x="26" y="17" class="f" font-size="12" fill="{scol}" letter-spacing="2">{status}</text></g>
{body}{chips}
<text x="{w - 26}" y="194" text-anchor="end" class="f blink" font-size="18" fill="{a}">→</text>
</g>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="15" fill="none" stroke="{a}" stroke-opacity=".75" stroke-width="1.5" class="dash"/>
</svg>"""


def stack(p):
    w, h = 1200, 64
    items, x = [], 96
    for s in STACK:
        items.append(f'<text x="{x}" y="38" class="f" font-size="16" fill="{p["ink"]}">{escape(s)}</text><text x="{x + len(s) * 9.6 + 14}" y="38" class="f" font-size="16" fill="{p["c2"]}">◆</text>')
        x += len(s) * 9.6 + 44
    x -= 96
    band = "".join(items)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">Tools I build with: {escape(', '.join(STACK))}</title>
{defs(p, w, h)}<style>{BASE_CSS}.mq{{animation:mq 40s linear infinite}}@keyframes mq{{to{{transform:translateX(-{x}px)}}}}</style>
<g clip-path="url(#clip)"><rect width="{w}" height="{h}" fill="url(#bgG)"/><rect width="{w}" height="{h}" fill="url(#scan)"/>
<g class="mq" transform="translate(0 0)"><g>{band}</g><g transform="translate({x} 0)">{band}</g></g>
<rect width="70" height="{h}" fill="{p['bg']}"/><text x="18" y="38" class="f" font-size="13" fill="{p['c1']}" letter-spacing="2">STACK</text>
</g><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="url(#neon)" stroke-opacity=".6"/></svg>"""


def divider(p, label):
    w, h = 1200, 44
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{escape(label)}</title>{defs(p, w, h)}<style>{BASE_CSS}</style>
<text x="0" y="28" class="f" font-size="15" fill="{p['c1']}" letter-spacing="5">▸ {escape(label.upper())}</text>
<rect x="{len(label) * 13 + 60}" y="21" width="{w - len(label) * 13 - 60}" height="2" fill="url(#neon)" opacity=".8"/>
<rect class="sweep" x="0" y="17" width="60" height="10" fill="{p['c2']}" opacity=".7" filter="url(#glow)"/>
</svg>"""


# ---------- per-repo assets ----------

def repo_strip(p, title, kicker, w=1280, h=96):
    """Compact HUD bar for repos that already have their own hero image."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{escape(title)}, part of github.com/heykav</title>
{defs(p, w, h)}<style>{BASE_CSS}</style>
<g clip-path="url(#clip)">
<rect width="{w}" height="{h}" fill="url(#bgG)"/><rect width="{w}" height="{h}" fill="url(#grid)" opacity=".5"/><rect width="{w}" height="{h}" fill="url(#scan)"/>
<rect class="sweep" width="160" height="{h}" fill="{p['c1']}" opacity=".07"/>
<rect y="{h - 3}" width="{w}" height="3" fill="url(#neon)"/>
<text x="40" y="38" class="f" font-size="13" fill="{p['c1']}" letter-spacing="4">// {escape(kicker.upper())}<tspan fill="{p['c3']}" class="blink"> ●</tspan></text>
<text x="40" y="72" class="s" font-size="28" font-weight="800" fill="{p['ink']}">{escape(title)}</text>
<text x="{w - 40}" y="58" text-anchor="end" class="f" font-size="13" fill="{p['dim']}" letter-spacing="2">HEYKAV / LAUNCH BAY  <tspan fill="{p['c2']}">◆</tspan></text>
<g transform="translate({w - 340} 48)"><g class="spin"><circle r="26" fill="none" stroke="{p['c2']}" stroke-width="2" stroke-dasharray="30 10"/></g><circle r="4" fill="{p['c1']}" filter="url(#glow)"/></g>
</g></svg>"""


def repo_banner(p, title, tagline, kicker, w=1280, h=320, animated=True):
    big = 64 if len(title) <= 16 else 52
    sub = "".join(f'<text x="64" y="{200 + i * 30}" class="s" font-size="22" fill="{p["ink"]}" opacity=".9">{escape(l)}</text>'
                  for i, l in enumerate(wrap(tagline, 70)[:2]))
    anim_bits = f"""<rect class="sweep" width="200" height="{h}" fill="{p['c1']}" opacity=".05"/>""" if animated else ""
    rings = f"""<g transform="translate({w - 170} {h / 2})" opacity=".85">
<g class="spin"><circle r="92" fill="none" stroke="{p['c1']}" stroke-width="2" stroke-dasharray="40 14 4 14"/></g>
<g class="spinr"><circle r="66" fill="none" stroke="{p['c2']}" stroke-width="2" stroke-dasharray="80 26"/></g>
<circle r="40" fill="none" stroke="{p['c3']}" stroke-dasharray="5 6"/><circle r="6" fill="{p['c2']}" filter="url(#glow)"/></g>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title><desc id="d">{escape(tagline)}</desc>
{defs(p, w, h)}<style>{BASE_CSS if animated else '.f{font-family:%s}.s{font-family:%s}' % (MONO, SANS)}</style>
<g clip-path="url(#clip)">
<rect width="{w}" height="{h}" fill="url(#bgG)"/><rect width="{w}" height="{h}" fill="url(#grid)" opacity=".5"/>
{floor(p, w, h, h - 64) if animated else f'<rect y="{h - 4}" width="{w}" height="4" fill="url(#neon)"/>'}
<rect width="{w}" height="{h}" fill="url(#scan)"/>{anim_bits}{rings}
<text x="64" y="72" class="f" font-size="15" fill="{p['c1']}" letter-spacing="4">// {escape(kicker.upper())}<tspan fill="{p['c3']}" class="blink"> ●</tspan></text>
<g class="glitch"><text x="61" y="{150}" class="s" font-size="{big}" font-weight="800" fill="{p['c1']}" opacity=".22">{escape(title)}</text>
<text x="64" y="{148}" class="s" font-size="{big}" font-weight="800" fill="{p['ink']}">{escape(title)}</text></g>
{sub}
<text x="64" y="{h - 22}" class="f" font-size="13" fill="{p['dim']}" letter-spacing="2">github.com/heykav · krishnaanubhav.com</text>
{brackets(p, w, h)}
</g></svg>"""


def social(title, tagline, kicker):
    """Static 1280x640 social preview (GitHub needs PNG/JPG; convert with rsvg-convert)."""
    p = DARK
    w, h = 1280, 640
    lines = "".join(f'<text x="80" y="{360 + i * 44}" font-family="{SANS}" font-size="34" fill="{p["ink"]}" opacity=".9">{escape(l)}</text>'
                    for i, l in enumerate(wrap(tagline, 52)[:3]))
    big = 96 if len(title) <= 14 else 76
    cx = w / 2
    fl = "".join(f'<line x1="{cx + i * 18}" y1="540" x2="{cx + i * 130}" y2="{h}"/>' for i in range(-14, 15))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{defs(p, w, h)}
<rect width="{w}" height="{h}" fill="url(#bgG)"/><rect width="{w}" height="{h}" fill="url(#grid)" opacity=".55"/>
<g stroke="{p['c2']}" opacity=".45">{fl}</g><rect y="538" width="{w}" height="4" fill="url(#neon)"/>
<g transform="translate(1060 230)"><circle r="130" fill="none" stroke="{p['c1']}" stroke-width="3" stroke-dasharray="50 18 6 18"/>
<circle r="92" fill="none" stroke="{p['c2']}" stroke-width="3" stroke-dasharray="110 36"/><circle r="56" fill="none" stroke="{p['c3']}" stroke-width="2" stroke-dasharray="8 8"/><circle r="9" fill="{p['c2']}"/></g>
<text x="80" y="140" font-family="{MONO}" font-size="24" fill="{p['c1']}" letter-spacing="6">// {escape(kicker.upper())}</text>
<text x="76" y="{260}" font-family="{SANS}" font-size="{big}" font-weight="800" fill="{p['c1']}" opacity=".22">{escape(title)}</text>
<text x="80" y="{256}" font-family="{SANS}" font-size="{big}" font-weight="800" fill="{p['ink']}">{escape(title)}</text>
{lines}
<text x="80" y="600" font-family="{MONO}" font-size="22" fill="{p['dim']}" letter-spacing="3">github.com/heykav</text>
{brackets(p, w, h, 24, 36)}
</svg>"""


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    print("wrote", path)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "profile"
    if mode == "profile":
        out = ROOT / "assets" / "hud"
        for suf, p in (("", DARK), ("-light", LIGHT)):
            write(out / f"hero{suf}.svg", hero(p))
            write(out / f"terminal{suf}.svg", terminal(p))
            write(out / f"stack{suf}.svg", stack(p))
            for lbl in ("Launch bay", "Signal", "Uplink"):
                write(out / f"div-{slug(lbl)}{suf}.svg", divider(p, lbl))
            for i, proj in enumerate(PROJECTS):
                write(out / "cards" / f"{slug(proj[0])}{suf}.svg", card(p, proj, i))
        write(out / "social-preview.svg", social("Krishna Anubhav", "Investment banking associate who builds products.", "heykav"))
    elif mode == "repo":
        _, _, key, outdir = sys.argv[:4]
        title, tagline, kicker = REPOS[key]
        out = Path(outdir)
        write(out / "banner.svg", repo_banner(DARK, title, tagline, kicker))
        write(out / "banner-light.svg", repo_banner(LIGHT, title, tagline, kicker))
        write(out / "social-preview.svg", social(title, tagline, kicker))
        write(out / "strip.svg", repo_strip(DARK, title, kicker))
        write(out / "strip-light.svg", repo_strip(LIGHT, title, kicker))


# repo key -> (title, tagline, kicker). Taglines restate each README, nothing more.
REPOS = {
    "authpilot": ("AuthPilot", "What it takes to let users connect an app to your AI agent, with first-party sources.", "agent auth recon"),
    "volfit": ("volfit", "Live Deribit options to implied vols, SVI smiles, arbitrage checks and a 3D surface. In your browser.", "volatility surface lab"),
    "pe-financial-calculator": ("Rivet", "A browser LBO and DCF calculator for a first-pass look at a deal.", "deal math terminal"),
    "vanna": ("vanna", "Options pricing, Greeks and Greek-attributed P&L with an honest residual.", "derivatives engine"),
    "quantdeck": ("QuantDeck", "Event-driven backtesting in Python. Zero-config, offline on CSV.", "backtest deck"),
    "microprice-rust": ("MicroPrice-Rust", "Markov-chain limit-order-book micro-price estimation in Rust.", "microstructure research"),
    "fpga-sim-core": ("fpga-sim-core", "A cycle-accurate C++20 model of an FPGA-style tick-to-trade path.", "cycle-level simulation"),
    "photoface": ("photoface", "Local desktop face detection, clustering and cataloging for your photo library.", "local vision"),
    "openresume-live": ("OpenResume Live", "A no-AI browser resume and portfolio editor with live preview.", "resume studio"),
}

if __name__ == "__main__":
    main()
