#!/usr/bin/env python3
"""Animated showpieces for the profile, in the same brand as render_cards.py.

assets/boot.svg      a terminal boot sequence that loads each project
assets/floor.svg     an illustrative trading-floor dashboard (no market data)
Each has a -light variant. Pure SVG + CSS, no scripts, no external resources.
"""
import random
from html import escape
from pathlib import Path

import render_cards as rc

ROOT = Path(__file__).resolve().parent.parent
MONO, SERIF = rc.MONO, rc.SERIF
W = 1200

PROJECTS = ["vanna", "rivet", "microprice-rust", "quantdeck", "fpga-sim-core",
            "photoface", "volfit", "authpilot", "openresume-live", "tend"]


def chrome(p, h, title):
    return (f'<rect width="{W}" height="{h}" rx="14" fill="{p["bg"]}"/>'
            f'<rect width="{W}" height="34" rx="14" fill="{p["bar"]}"/><rect y="20" width="{W}" height="14" fill="{p["bar"]}"/>'
            f'<circle cx="22" cy="17" r="6" fill="#FF5F57"/><circle cx="42" cy="17" r="6" fill="#FEBC2E"/><circle cx="62" cy="17" r="6" fill="#28C840"/>'
            f'<text x="{W / 2}" y="22" text-anchor="middle" font-family=\'{MONO}\' font-size="13" fill="{p["bar_text"]}">{escape(title)}</text>'
            f'<rect y="34" width="{W}" height="1" fill="{p["bar_line"]}"/>')


def boot(p):
    h = 430
    T = 16.0  # loop length, seconds
    rnd = random.Random(7)
    css = [f"""
.t{{font-family:{MONO};font-size:14px}}
.ln{{opacity:0;animation:ln {T}s steps(1) infinite}}
@keyframes ln{{0%{{opacity:0}}100%{{opacity:1}}}}
.bar{{transform-box:fill-box;transform-origin:0 50%;transform:scaleX(0);animation:bar {T}s cubic-bezier(.3,.7,.2,1) infinite}}
.cur{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}
.rain{{animation:rain linear infinite}}@keyframes rain{{from{{transform:translateY(-420px)}}to{{transform:translateY(420px)}}}}
.scan{{animation:scan 4s linear infinite}}@keyframes scan{{from{{transform:translateY(0)}}to{{transform:translateY({h}px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;transform:none!important}}}}
"""]
    body = []
    y, t = 70, 0.3

    def line(txt, col, at, x=28):
        k = len(css)
        p0 = at / T * 100
        css.append(f".l{k}{{animation-name:l{k}}}@keyframes l{k}{{0%,{p0:.2f}%{{opacity:0}}{p0 + .01:.2f}%,97%{{opacity:1}}100%{{opacity:0}}}}")
        return f'<text class="t ln l{k}" x="{x}" y="{{y}}" fill="{col}">{txt}</text>'

    out = []
    out.append((line(f'<tspan fill="{p["a"]}">krishna@heykav</tspan><tspan fill="{p["muted"]}">:~$</tspan> ./krishna --boot --all', p["title"], t), 0)); t += .9
    out.append((line("initialising investment banking associate who builds products ...", p["muted"], t), 0)); t += .6
    for i, name in enumerate(PROJECTS):
        k = len(css)
        start = t + i * 0.55
        dur = 0.5 + rnd.random() * 0.6
        a, b = start / T * 100, (start + dur) / T * 100
        css.append(f".b{k}{{animation-name:b{k}}}@keyframes b{k}{{0%,{a:.2f}%{{transform:scaleX(0)}}{b:.2f}%,97%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}")
        lab = line(f'<tspan fill="{p["muted"]}">load</tspan> {escape(name)}', p["title"], start)
        ok = line("OK", p["a"], start + dur, x=640)
        bar = (f'<rect x="300" y="{{y0}}" width="320" height="10" rx="2" fill="{p["chip_bg"]}"/>'
               f'<rect class="bar b{k}" x="300" y="{{y0}}" width="320" height="10" rx="2" fill="{p["a"] if i % 3 else p["b"]}"/>')
        out.append((lab, ("BAR", bar, ok)))
    t = t + len(PROJECTS) * 0.55 + 1.2
    out.append((line(f'all systems nominal <tspan fill="{p["a"]}">●</tspan> rule: rebuild the model before trusting the number', p["b"], t), 0)); t += .8
    out.append((line(f'<tspan fill="{p["a"]}">krishna@heykav</tspan><tspan fill="{p["muted"]}">:~$</tspan> open krishnaanubhav.com', p["title"], t), 0))
    for txt, extra in out:
        body.append(txt.replace("{y}", str(y)))
        if extra and extra[0] == "BAR":
            body.append(extra[1].replace("{y0}", str(y - 10)))
            body.append(extra[2].replace("{y}", str(y)))
        y += 26 if not extra else 25
    body.append(f'<rect class="cur" x="28" y="{y - 14}" width="9" height="16" fill="{p["a"]}"/>')

    # code rain on the right, digits and greek letters only
    glyphs = "0123456789ΔΓΘνσρ∂∑"
    rain = []
    for c in range(22):
        x = 760 + c * 19
        col = "".join(f'<tspan x="{x}" dy="18">{rnd.choice(glyphs)}</tspan>' for _ in range(22))
        dur = 3 + rnd.random() * 5
        rain.append(f'<text class="rain" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.random() * dur:.1f}s" '
                    f'font-family=\'{MONO}\' font-size="14" fill="{p["a"]}" fill-opacity="{0.25 + rnd.random() * 0.5:.2f}" y="0">{col}</text>')
    fade = (f'<linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="{p["bg"]}"/><stop offset=".25" stop-color="{p["bg"]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="fv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["bg"]}"/><stop offset=".2" stop-color="{p["bg"]}" stop-opacity="0"/><stop offset=".8" stop-color="{p["bg"]}" stop-opacity="0"/><stop offset="1" stop-color="{p["bg"]}"/></linearGradient>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">
<title id="t">krishna --boot</title><desc id="d">An animated terminal boot sequence that loads each of my projects, with falling digits and Greek letters beside it. Decorative.</desc>
<defs><clipPath id="c"><rect width="{W}" height="{h}" rx="14"/></clipPath><clipPath id="rc"><rect x="740" y="35" width="{W - 740}" height="{h - 35}"/></clipPath>{fade}</defs>
<style>{''.join(css)}</style>
<g clip-path="url(#c)">{chrome(p, h, "zsh — ./krishna --boot")}
<g clip-path="url(#rc)">{''.join(rain)}<rect x="740" y="35" width="{W - 740}" height="{h}" fill="url(#fd)"/><rect x="740" y="35" width="{W - 740}" height="{h - 35}" fill="url(#fv)"/></g>
<text x="{W - 230}" y="{h / 2 + 8}" text-anchor="middle" font-family='{SERIF}' font-size="40" font-weight="700" fill="{p["title"]}" opacity=".92">heykav</text>
<text x="{W - 230}" y="{h / 2 + 34}" text-anchor="middle" font-family='{MONO}' font-size="12" fill="{p["a"]}" letter-spacing="3">MODEL · BUILD · SHIP</text>
{''.join(body)}
<rect class="scan" y="0" width="{W}" height="2" fill="{p["a"]}" fill-opacity=".08"/>
<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="14" fill="none" stroke="{p["bar_line"]}"/></g></svg>"""


def floor(p):
    h = 400
    rnd = random.Random(42)
    css = [f"""
.t{{font-family:{MONO}}}
.c{{opacity:0;animation:cin 12s steps(1) infinite}}
@keyframes cin{{0%{{opacity:0}}100%{{opacity:1}}}}
.fl{{transform-box:fill-box;transform-origin:100% 50%;animation:fl ease-in-out infinite alternate}}
@keyframes fl{{from{{transform:scaleX(.55)}}to{{transform:scaleX(1)}}}}
.fr{{transform-box:fill-box;transform-origin:0 50%;animation:fl ease-in-out infinite alternate}}
.dr{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr 6s ease-out infinite}}
@keyframes dr{{0%{{stroke-dashoffset:1}}70%,100%{{stroke-dashoffset:0}}}}
.dot{{animation:dot 6s ease-out infinite;offset-rotate:0deg}}
.tk{{animation:tk 30s linear infinite}}@keyframes tk{{to{{transform:translateX(-LOOPpx)}}}}
.pl{{animation:pl 1.6s ease-in-out infinite}}@keyframes pl{{50%{{opacity:.2}}}}
.sw{{animation:sw 3s linear infinite}}@keyframes sw{{from{{transform:translateX(0)}}to{{transform:translateX(370px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;transform:none!important;stroke-dashoffset:0!important}}}}
"""]
    g = []
    # panel frames
    panels = [(20, "candles.illustrative"), (415, "book.depth"), (810, "equity.curve")]
    for x, lab in panels:
        g.append(f'<rect x="{x}" y="50" width="370" height="268" rx="10" fill="none" stroke="{p["bar_line"]}"/>'
                 f'<text class="t" x="{x + 14}" y="72" font-size="11" fill="{p["muted"]}">{lab}</text>'
                 f'<circle class="pl" cx="{x + 352}" cy="68" r="4" fill="{p["a"]}"/>')
    # candles: a random walk, appearing one by one
    n, px, bars = 26, 200.0, []
    for i in range(n):
        o = px
        c = o + rnd.gauss(0.8, 6)
        bars.append((o, c, max(o, c) + rnd.random() * 4, min(o, c) - rnd.random() * 4))
        px = c
    lo_all, hi_all = min(b[3] for b in bars), max(b[2] for b in bars)
    Y = lambda v: 300 - (v - lo_all) / (hi_all - lo_all) * 200
    x = 40
    for i, (o, c, hi, lo) in enumerate(bars):
        col = p["a"] if c >= o else p["dim"]
        k = len(css)
        a = i / n * 70
        css.append(f".k{k}{{animation-name:k{k}}}@keyframes k{k}{{0%,{a:.1f}%{{opacity:0}}{a + .1:.1f}%,96%{{opacity:1}}100%{{opacity:0}}}}")
        g.append(f'<g class="c k{k}"><line x1="{x + 5}" x2="{x + 5}" y1="{Y(hi):.1f}" y2="{Y(lo):.1f}" stroke="{col}"/>'
                 f'<rect x="{x}" y="{Y(max(o, c)):.1f}" width="10" height="{max(2, Y(min(o, c)) - Y(max(o, c))):.1f}" fill="{col}"/></g>')
        x += 13
    # order book: bids/asks breathing
    cx = 600
    for i in range(9):
        y = 92 + i * 24
        wb = 40 + i * 14 + rnd.random() * 20
        wa = 40 + (8 - i) * 6 + rnd.random() * 40
        d = 0.8 + rnd.random() * 1.6
        if i < 4:
            g.append(f'<rect class="fr" style="animation-duration:{d:.2f}s" x="{cx + 4}" y="{y}" width="{wa:.0f}" height="16" rx="2" fill="{p["dim"]}"/>')
        elif i == 4:
            g.append(f'<line x1="{cx - 170}" x2="{cx + 170}" y1="{y + 8}" y2="{y + 8}" stroke="{p["b"]}" stroke-dasharray="4 4"/>'
                     f'<text class="t" x="{cx}" y="{y + 4}" text-anchor="middle" font-size="10" fill="{p["b"]}">micro-price</text>')
        else:
            g.append(f'<rect class="fl" style="animation-duration:{d:.2f}s" x="{cx - 4 - wb:.0f}" y="{y}" width="{wb:.0f}" height="16" rx="2" fill="{p["a"]}" fill-opacity="{0.95 - (i - 5) * 0.15:.2f}"/>')
    # equity curve drawing with a tracer dot
    pts, v = [], 0
    for i in range(40):
        v += rnd.gauss(1.1, 4)
        pts.append((830 + i * 8.6, 280 - v * 1.4))
    d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts))
    g.append(f'<path d="{d} L{pts[-1][0]:.1f},300 L830,300 Z" fill="{p["a"]}" fill-opacity=".07"/>'
             f'<path class="dr" pathLength="1" d="{d}" fill="none" stroke="{p["a"]}" stroke-width="2.4" stroke-linejoin="round"/>'
             f'<circle class="dot" r="5" fill="{p["b"]}" style="offset-path:path(\'{d}\');animation-name:dt"/>')
    css.append("@keyframes dt{0%{offset-distance:0%}70%,100%{offset-distance:100%}}")
    g.append(f'<rect class="sw" x="810" y="51" width="2" height="266" fill="{p["a"]}" fill-opacity=".25"/>')
    # ticker tape of projects (no prices, no invented numbers)
    items = ["VANNA ▲ greeks", "RIVET ▲ lbo/dcf", "MICROPRICE ▲ rust", "QUANTDECK ▲ backtest", "FPGA-SIM ▲ cycles",
             "VOLFIT ▲ svi", "AUTHPILOT ▲ oauth", "PHOTOFACE ▲ local", "OPENRESUME ▲ no-ai", "TEND ▲ macos"]
    tape, x = [], 20
    loop = sum(int(len(it) * 8.6) + 44 for it in items)
    for _ in range(2):
        for it in items:
            name, _, rest = it.partition(" ▲ ")
            tape.append(f'<text class="t" x="{x}" y="{h - 34}" font-size="14"><tspan fill="{p["title"]}">{name}</tspan>'
                        f'<tspan fill="{p["a"]}"> ▲ </tspan><tspan fill="{p["muted"]}">{rest}</tspan></text>')
            x += int(len(it) * 8.6) + 44
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">
<title id="t">Trading floor</title><desc id="d">An animated dashboard: candles drawing in, an order book breathing around a micro-price line, an equity curve tracing out, and a ticker tape of my projects. Illustrative random walk, not market data.</desc>
<defs><clipPath id="c"><rect width="{W}" height="{h}" rx="14"/></clipPath><clipPath id="tc"><rect x="0" y="{h - 62}" width="{W}" height="44"/></clipPath></defs>
<style>{''.join(css).replace("LOOP", str(loop))}</style>
<g clip-path="url(#c)">{chrome(p, h, "floor.live — illustrative, not market data")}
{''.join(g)}
<rect y="{h - 62}" width="{W}" height="1" fill="{p["bar_line"]}"/>
<g clip-path="url(#tc)"><g class="tk">{''.join(tape)}</g></g>
<text class="t" x="{W - 20}" y="{h - 8}" text-anchor="end" font-size="10" fill="{p["muted"]}">random walk · decorative</text>
<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="14" fill="none" stroke="{p["bar_line"]}"/></g></svg>"""


if __name__ == "__main__":
    for suf, pal in (("", rc.DARK), ("-light", rc.LIGHT)):
        (ROOT / "assets" / f"boot{suf}.svg").write_text(boot(pal))
        (ROOT / "assets" / f"floor{suf}.svg").write_text(floor(pal))
        print("wrote boot/floor" + suf)
