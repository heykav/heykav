#!/usr/bin/env python3
"""Cards for live products that have no public repo, in the same style as the repo cards."""
from pathlib import Path
import render_cards as rc

ROOT = Path(__file__).resolve().parent.parent
PRODUCTS = [
    {"name": "Tend", "tags": ["macOS", "Local-first"],
     "summary": "A free, local-first care tool for Apple silicon Macs. It measures what slows your Mac, explains it, and moves files to the Trash only after you approve."},
    {"name": "krishnaanubhav.com", "tags": ["Writing", "Newsletter"],
     "summary": "My site and newsletter: how businesses are valued and how deals work, in normal-human language."},
]
for pr in PRODUCTS:
    slug = pr["name"].lower().replace(".", "-")
    for suf, pal in (("", rc.DARK), ("-light", rc.LIGHT)):
        (ROOT / "assets" / "cards" / f"{slug}{suf}.svg").write_text(rc.card(pr, pal))
        print("wrote", slug + suf)
