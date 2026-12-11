# Applies color schemes to the Acro finalists. Reuses ../finalists/generate.py's drawing code with
# each palette swapped in, writes <scheme>/*.svg and sheet.svg. Usage: python3 generate.py
# Previews: see the qlmanage line at the bottom of ../logo-ideas.md's "Color schemes" section.
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = open(os.path.join(HERE, "..", "finalists", "generate.py")).read()
# The drawing code and the FILES table, without the palette lines and without writing anything.
CODE = SOURCE[:SOURCE.index("for name, body in FILES.items():")]
CODE = re.sub(r'^LIGHT, MID, DARK, INK, CREAM, NAVY = .*$|^TILE_TOP, GLOW, RIM = .*$', '', CODE, flags=re.M)

# name: (title, mood, LIGHT, MID, DARK, INK, CREAM, NAVY, TILE_TOP, GLOW, RIM)
SCHEMES = {
    "ember":     ("Ember", "The current palette: warm orange on midnight blue. Friendly, energetic, high contrast.",
                  "#FFC15E", "#F2803A", "#C9502E", "#1B2343", "#FFF4E0", "#161D38", "#34457A", "#5A6FB8", "#6C7FC4"),
    "glacier":   ("Glacier", "Ice blues on deep teal. Calm, technical, clean; reads as \"precise tool\".",
                  "#E3F8FF", "#7FD3E6", "#2C8FAE", "#0B2530", "#F2FCFF", "#071A22", "#12455A", "#3FA3C4", "#6CC4DF"),
    "synthwave": ("Synthwave", "Pink to violet on deep purple. Retro-future, arcade nights, very \"games\".",
                  "#FF7AD9", "#B45CFF", "#5B34E0", "#1B0B33", "#FDF0FF", "#120428", "#3A1468", "#C24DFF", "#E08CFF"),
    "forest":    ("Forest", "Leaf greens on dark pine. Organic and approachable; stands out among blue/orange tools.",
                  "#E4F2B5", "#9CCB62", "#3E7F4F", "#14261B", "#F5F1E3", "#0C1A12", "#24432F", "#5E9A60", "#8CBF83"),
    "graphite":  ("Graphite", "Neutral grays with one signal-red accent. Pro, minimal, lets games' colors take the stage.",
                  "#F4F4F6", "#FF4D3D", "#8A8A94", "#18181B", "#F4F4F6", "#121214", "#34343A", "#6A6A75", "#8A8A94"),
    "sunrise":   ("Sunrise", "A light tile: warm reds and orange on cream, dark text. Stands out in a dark Dock.",
                  "#FFB547", "#F2603A", "#B8322A", "#2A1A14", "#2A1A14", "#FFD9A8", "#FFF6E8", "#FFFFFF", "#FFFFFF"),
    "arcade":    ("Arcade", "Yellow, magenta and cyan on near-black: three loud primaries, like a cabinet marquee.",
                  "#FFE14D", "#FF3E8A", "#22C7F0", "#111111", "#FFFFFF", "#0A0A0F", "#1E1E28", "#3A3A55", "#4A4A66"),
    "royal":     ("Royal", "Sky and cobalt blues with a gold accent on navy. Confident and premium.",
                  "#BFD9FF", "#FFC15E", "#3D6BE0", "#0D1B3E", "#F3F7FF", "#08133A", "#1A3480", "#4F7BEA", "#7FA0F0"),
}
KEEP = ["apex-icon", "mesh-icon", "monoline-icon", "monoline-small", "apex-lockup-light", "apex-lockup-dark",
        "split-icon", "split-duo-icon", "split-accent-icon", "split-small", "split-lockup-light", "split-lockup-dark"]

files = {}
for scheme, (title, mood, *colors) in SCHEMES.items():
    ns = {"__file__": os.path.join(HERE, "..", "finalists", "generate.py")}
    names = ["LIGHT", "MID", "DARK", "INK", "CREAM", "NAVY", "TILE_TOP", "GLOW", "RIM"]
    exec("\n".join(f'{n} = "{c}"' for n, c in zip(names, colors)) + "\n" + CODE, ns)
    os.makedirs(os.path.join(HERE, scheme), exist_ok=True)
    for name in KEEP:
        open(os.path.join(HERE, scheme, name + ".svg"), "w").write(ns["FILES"][name])
        files[(scheme, name)] = ns["FILES"][name]

def nested(body, x, y, w, h, pref):
    vb = re.search(r'viewBox="([^"]+)"', body).group(1)
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', body, flags=re.S)
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{pref}{m.group(1)}"', inner)
    inner = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pref}{m.group(1)})', inner)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}</svg>'

def text(x, y, t, size, color, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Avenir Next, Helvetica Neue, Arial" font-size="{size}" font-weight="{weight}" fill="{color}">{t}</text>'

row_h, size = 178, 1560
s = f'<rect width="{size}" height="{size}" fill="#0E1326"/>'
s += text(30, 66, "Acro color schemes", 40, "#FFFFFF", 600)
s += text(30, 100, "Apex · Mesh · Monoline · Monoline small · Apex lockup (light, dark) · palette", 18, "#C9D2F0")
n = 0
for r, (scheme, (title, mood, *colors)) in enumerate(SCHEMES.items()):
    y = 130 + r * row_h
    s += text(30, y + 70, title, 24, "#FFFFFF", 600)
    for i, c in enumerate(colors[:6]):
        s += f'<rect x="{30 + i * 22}" y="{y + 88}" width="18" height="18" rx="4" fill="{c}" stroke="#FFFFFF" stroke-opacity="0.25"/>'
    for c, name in enumerate(["apex-icon", "mesh-icon", "monoline-icon", "monoline-small"]):
        s += nested(files[(scheme, name)], 190 + c * 165, y, 165, 165, f"n{n}_"); n += 1
    s += nested(files[(scheme, "apex-lockup-light")], 870, y + 8, 330, 110, f"n{n}_"); n += 1
    s += nested(files[(scheme, "apex-lockup-dark")], 1210, y + 8, 330, 110, f"n{n}_"); n += 1
    s += text(870, y + 146, mood, 15, "#AEB8DA")
open(os.path.join(HERE, "sheet.svg"), "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">\n{s}\n</svg>\n')
print("\n".join(SCHEMES))

# Apex Split in every scheme: plain, two-tone, accent arrowhead, small cut, lockups.
s = f'<rect width="{size}" height="{size}" fill="#0E1326"/>'
s += text(30, 66, "Apex Split color schemes", 40, "#FFFFFF", 600)
s += text(30, 100, "Split · two-tone · accent arrowhead · small cut · lockup (light, dark) · palette", 18, "#C9D2F0")
for r, (scheme, (title, mood, *colors)) in enumerate(SCHEMES.items()):
    y = 130 + r * row_h
    s += text(30, y + 70, title, 24, "#FFFFFF", 600)
    for i, c in enumerate(colors[:6]):
        s += f'<rect x="{30 + i * 22}" y="{y + 88}" width="18" height="18" rx="4" fill="{c}" stroke="#FFFFFF" stroke-opacity="0.25"/>'
    for c, name in enumerate(["split-icon", "split-duo-icon", "split-accent-icon", "split-small"]):
        s += nested(files[(scheme, name)], 190 + c * 165, y, 165, 165, f"n{n}_"); n += 1
    s += nested(files[(scheme, "split-lockup-light")], 870, y + 28, 330, 110, f"n{n}_"); n += 1
    s += nested(files[(scheme, "split-lockup-dark")], 1210, y + 28, 330, 110, f"n{n}_"); n += 1
open(os.path.join(HERE, "split-sheet.svg"), "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">\n{s}\n</svg>\n')
