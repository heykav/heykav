#!/usr/bin/env python3
"""Per-repo animated showreel, in the brand of render_cards.py / render_wow.py.

    python3 scripts/render_showreel.py <repo> <out_dir>   -> showreel.svg, showreel-light.svg
Stages restate each repo's README; nothing is measured or invented.
"""
import random
import sys
from html import escape
from pathlib import Path

import render_cards as rc
from render_wow import chrome, W

MONO, SERIF = rc.MONO, rc.SERIF
STAGES = {
    "vanna": ["price: Black-Scholes + binomial", "compute Greeks", "attribute P&L to Greeks", "report the residual", "backtest on simulated paths"],
    "pe-financial-calculator": ["load deal assumptions", "build the LBO", "run the DCF", "bridge entry to exit equity", "gross returns (illustrative)"],
    "microprice-rust": ["read best bid / ask", "bucket imbalance + spread", "count Q and G1", "solve G* = G1 + Q G*", "micro-price = mid + G*"],
    "quantdeck": ["load OHLCV from CSV", "replay bars into Strategy", "fill at next open + slippage", "build the equity curve", "risk metrics"],
    "fpga-sim-core": ["PCS block framing", "MAC framer", "ITCH 5.0 parse", "order book + OFI", "PCIe DMA model"],
    "photoface": ["scan the library locally", "detect faces (YuNet)", "embed faces (SFace)", "cluster people", "pin your fixes"],
    "volfit": ["fetch the Deribit book", "invert Black-76 vols", "fit raw SVI per expiry", "check butterfly + calendar", "draw the 3D surface"],
    "authpilot": ["resolve the app name", "open guide or live check", "read first-party docs", "quote the sources", "agent vs person steps"],
    "openresume-live": ["edit your profile", "live portfolio preview", "import PDF / DOCX locally", "resume layout to PDF", "export a JSON backup"],
}


def showreel(p, repo):
    h, T = 360, 12.0
    rnd = random.Random(repo)
    css = [f"""
.t{{font-family:{MONO};font-size:15px}}
.ln{{opacity:0;animation:ln {T}s steps(1) infinite}}@keyframes ln{{to{{opacity:1}}}}
.bar{{transform-box:fill-box;transform-origin:0 50%;transform:scaleX(0);animation:ln {T}s cubic-bezier(.3,.7,.2,1) infinite}}
.cur{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}
.rain{{animation:rain linear infinite}}@keyframes rain{{from{{transform:translateY(-380px)}}to{{transform:translateY(380px)}}}}
.glow{{animation:glow 3s ease-in-out infinite}}@keyframes glow{{50%{{opacity:.35}}}}
{rc.CSS}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;transform:none!important}}}}
"""]

    def show(at, cls="ln"):
        k = len(css)
        a = at / T * 100
        css.append(f".s{k}{{animation-name:s{k}}}@keyframes s{k}{{0%,{a:.2f}%{{opacity:0}}{a + .01:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}")
        return f"{cls} s{k}"

    body, y, t = [], 74, 0.3
    cmd = rc.FILES[repo]
    body.append(f'<text class="t {show(t)}" x="28" y="{y}"><tspan fill="{p["a"]}">krishna@heykav</tspan><tspan fill="{p["muted"]}">:~/{escape(repo)}$</tspan>'
                f'<tspan fill="{p["title"]}"> ./{escape(cmd)} --run</tspan></text>')
    y += 34; t += 0.9
    for i, st in enumerate(STAGES[repo]):
        a = t + i * 0.8
        d = 0.45 + rnd.random() * 0.4
        k = len(css)
        css.append(f".b{k}{{animation-name:b{k}}}@keyframes b{k}{{0%,{a / T * 100:.2f}%{{transform:scaleX(0)}}{(a + d) / T * 100:.2f}%,96%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}")
        body.append(f'<text class="t {show(a)}" x="28" y="{y}"><tspan fill="{p["muted"]}">[{i + 1}/5]</tspan><tspan fill="{p["title"]}"> {escape(st)}</tspan></text>'
                    f'<rect x="412" y="{y - 11}" width="150" height="10" rx="2" fill="{p["chip_bg"]}"/>'
                    f'<rect class="bar b{k}" x="412" y="{y - 11}" width="150" height="10" rx="2" fill="{p["b"] if i == 4 else p["a"]}"/>'
                    f'<text class="t {show(a + d)}" x="574" y="{y}" fill="{p["a"]}">OK</text>')
        y += 36
    t = t + 5 * 0.8 + 0.6
    body.append(f'<text class="t {show(t)}" x="28" y="{y + 6}" fill="{p["b"]}">done <tspan fill="{p["a"]}">●</tspan> <tspan fill="{p["muted"]}">see the README for what it does not do</tspan></text>')
    body.append(f'<rect class="cur" x="28" y="{y + 22}" width="9" height="16" fill="{p["a"]}"/>')

    glyphs = "0123456789ΔΓΘνσρ∂∑"
    rain = []
    for c in range(28):
        x = 640 + c * 20
        col = "".join(f'<tspan x="{x}" dy="18">{rnd.choice(glyphs)}</tspan>' for _ in range(20))
        dur = 3 + rnd.random() * 5
        rain.append(f'<text class="rain" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.random() * dur:.1f}s" '
                    f'font-family=\'{MONO}\' font-size="13" fill="{p["a"]}" fill-opacity="{0.08 + rnd.random() * 0.22:.2f}" y="0">{col}</text>')
    graphic = rc.GRAPHICS[repo](p)
    gx, gy, sc = 700, 70, 2.0
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">
<title id="t">{escape(repo)} --run</title><desc id="d">An animated terminal that walks through {escape(repo)}'s pipeline stage by stage, beside an animated sketch of what it does. Decorative, not output.</desc>
<defs><clipPath id="c"><rect width="{W}" height="{h}" rx="14"/></clipPath><clipPath id="rc"><rect x="620" y="35" width="{W - 620}" height="{h - 35}"/></clipPath>
<radialGradient id="o" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{p["a"]}" stop-opacity="{p["glow_op"]}"/><stop offset="1" stop-color="{p["a"]}" stop-opacity="0"/></radialGradient></defs>
<style>{''.join(css)}</style>
<g clip-path="url(#c)">{chrome(p, h, f"zsh — ~/{repo}")}
<g clip-path="url(#rc)">{''.join(rain)}</g>
<ellipse class="glow" cx="{gx + 220}" cy="{gy + 150}" rx="300" ry="160" fill="url(#o)"/>
<g transform="translate({gx} {gy}) scale({sc}) translate({-rc.VX} {-rc.VY})">{graphic}</g>
<rect x="620" y="35" width="1" height="{h}" fill="{p["bar_line"]}"/>
{''.join(body)}
<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="14" fill="none" stroke="{p["bar_line"]}"/></g></svg>"""


if __name__ == "__main__":
    repo, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    (out / "showreel.svg").write_text(showreel(rc.DARK, repo))
    (out / "showreel-light.svg").write_text(showreel(rc.LIGHT, repo))
    print("wrote", out)
