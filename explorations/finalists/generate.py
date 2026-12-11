# Acro finalists: Apex (01), Mesh (11), Monoline (24). Writes every variant, sizes.svg and
# sheet.svg into this folder. Usage: python3 generate.py   (from this folder)
# Previews: qlmanage -t -s 512 -o previews *.svg   (sizes.svg at -s 640 renders it 1:1)
import math, os, re

# Palette (schemes/generate.py swaps these): faces light/mid/dark; INK = text on white; CREAM =
# the foreground on the tile; NAVY = tile bottom and dark backgrounds; TILE_TOP / GLOW / RIM = tile.
LIGHT, MID, DARK, INK, CREAM, NAVY = "#FFC15E", "#F2803A", "#C9502E", "#1B2343", "#FFF4E0", "#161D38"
TILE_TOP, GLOW, RIM = "#34457A", "#5A6FB8", "#6C7FC4"
OUT = os.path.dirname(os.path.abspath(__file__))

def pts(*ps): return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)

def svg(inner, w=512, h=512):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{inner}\n</svg>\n'

def tile(p):
    return (f'<defs><linearGradient id="{p}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TILE_TOP}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
            f'<radialGradient id="{p}gl" cx="0.5" cy="0.55" r="0.5"><stop offset="0" stop-color="{GLOW}" stop-opacity="0.45"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="50" y="50" width="412" height="412" rx="92" fill="url(#{p}bg)"/><rect x="50" y="50" width="412" height="412" rx="92" fill="url(#{p}gl)"/>'
            f'<rect x="51" y="51" width="410" height="410" rx="91" fill="none" stroke="{RIM}" stroke-opacity="0.35" stroke-width="2"/>')

# ---------- Apex ----------
def apex_geometry(top=86, base=420, half=166, leg=72, bar_top=302, bar=50):
    """Outer triangle and the two holes (counter, opening) of the A. `leg` is the horizontal leg width."""
    slope = half / (base - top)
    inner = top + leg / slope  # where the inner leg edges meet
    def h(y): return slope * (y - inner)
    outer = [(256, top), (256 - half, base), (256 + half, base)]
    counter = [(256, inner), (256 + h(bar_top), bar_top), (256 - h(bar_top), bar_top)]
    yb = bar_top + bar
    opening = [(256 - h(yb), yb), (256 + h(yb), yb), (256 + h(base + 1), base + 1), (256 - h(base + 1), base + 1)]
    return outer, counter, opening

def apex(p, left=LIGHT, right=DARK, split_gap=0, **geo):
    outer, counter, opening = apex_geometry(**geo)
    gap = f'<rect x="{256 - split_gap / 2}" y="0" width="{split_gap}" height="512" fill="black"/>' if split_gap else ""
    top, base = outer[0][1], outer[1][1]
    return (f'<mask id="{p}a"><rect width="512" height="512" fill="white"/><polygon points="{pts(*counter)}" fill="black"/>'
            f'<polygon points="{pts(*opening)}" fill="black"/>{gap}</mask>'
            f'<g mask="url(#{p}a)"><polygon points="{pts(outer[0], outer[1], (256, base))}" fill="{left}"/>'
            f'<polygon points="{pts(outer[0], (256, base), outer[2])}" fill="{right}"/></g>')

def split(p, color, accent=None, gap=16, **geo):
    """Apex Split: a one-color A split down the middle; the split and the counter read as an arrow
    launching upward. `accent` fills the counter (the arrowhead) with a second color."""
    s = apex(p, color, color, split_gap=gap, **geo)
    if accent:
        _, counter, _ = apex_geometry(**geo)
        s += f'<polygon points="{pts(*counter)}" fill="{accent}"/>'
    return s

def in_tile(content, scale=0.78, cy=266):
    return f'<g transform="translate(256 {cy}) scale({scale}) translate(-256 -253)">{content}</g>'

# ---------- Mesh ----------
def mesh_vertices():
    top, base, half = 96, 412, 144
    slope = half / (base - top)
    def outer(y): return 256 - slope * (y - top)
    ca, foot = 236, 196  # counter apex y; inner foot x (left)
    islope = (256 - foot) / (base - ca)
    def inner(y): return 256 - islope * (y - ca)
    y2, y3, y4 = 198, 300, 344
    L = {"T": (256, top), "O2": (outer(y2), y2), "O3": (outer(y3), y3), "O4": (outer(y4), y4), "F": (256 - half, base),
         "IF": (foot, base), "I4": (inner(y4), y4), "I3": (inner(y3), y3), "CA": (256, ca)}
    V = {}
    for k, (x, y) in L.items():
        V[k + "l"] = (x, y)
        V[k + "r"] = (512 - x, y)
    V["T"], V["CA"] = (256, top), (256, ca)
    return V

def shade(hex_color, amount):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    f = lambda c: max(0, min(255, round(c + (255 - c) * amount if amount > 0 else c * (1 + amount))))
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"

MESH_TRIS = [  # (vertices, base color, shade)
    (("T", "O2l", "CA"), LIGHT, 0.10), (("O2l", "I3l", "CA"), LIGHT, -0.04), (("O2l", "O3l", "I3l"), LIGHT, 0.02),
    (("O3l", "O4l", "I4l"), LIGHT, -0.08), (("O3l", "I4l", "I3l"), LIGHT, 0.04), (("O4l", "Fl", "IFl"), LIGHT, -0.02), (("O4l", "IFl", "I4l"), LIGHT, -0.12),
    (("T", "CA", "O2r"), DARK, 0.10), (("O2r", "CA", "I3r"), DARK, -0.06), (("O2r", "I3r", "O3r"), DARK, 0.02),
    (("O3r", "I4r", "O4r"), DARK, -0.10), (("O3r", "I3r", "I4r"), DARK, 0.06), (("O4r", "IFr", "Fr"), DARK, -0.04), (("O4r", "I4r", "IFr"), DARK, -0.14),
    (("I3l", "I3r", "I4l"), MID, 0.06), (("I3r", "I4r", "I4l"), MID, -0.06),
]

def mesh(stroke=CREAM, stroke_width=3, dots=True, fill=True, mono=None, dot_scale=2.4):
    """stroke=None: facets only, each triangle stroked in its own color to close the seams."""
    V = mesh_vertices(); s = ""
    for tri, color, amount in MESH_TRIS:
        f = shade(color, amount) if fill else "none"
        line = mono or stroke or f
        width = stroke_width if (mono or stroke) else 1.5
        s += f'<polygon points="{pts(*(V[v] for v in tri))}" fill="{f}" stroke="{line}" stroke-width="{width}" stroke-linejoin="round"/>'
    if dots:
        for v in sorted(set(sum((list(t[0]) for t in MESH_TRIS), []))):
            s += f'<circle cx="{V[v][0]:.1f}" cy="{V[v][1]:.1f}" r="{stroke_width * dot_scale:.1f}" fill="{mono or stroke}"/>'
    return s

# ---------- Monoline ----------
def word(color=CREAM, accent=MID, peak=LIGHT, x0=0.0, y=0.0, r=38.0, w=22.0, gap=30.0):
    """'acro' from circles and strokes; returns (svg, width). Pass peak=None to drop the peak over the o."""
    ax, sx = x0 + r, x0 + 2 * r
    cx = sx + gap + r
    k = math.cos(math.radians(45))
    rx = cx + k * r + gap
    ox = rx + r + gap + r
    s = f'<g fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round">'
    s += f'<circle cx="{ax:.1f}" cy="{y}" r="{r}"/><line x1="{sx:.1f}" y1="{y - r}" x2="{sx:.1f}" y2="{y + r}"/>'
    s += f'<path d="M {cx + k * r:.1f} {y - k * r:.1f} A {r} {r} 0 1 0 {cx + k * r:.1f} {y + k * r:.1f}"/>'
    s += f'<line x1="{rx:.1f}" y1="{y - r}" x2="{rx:.1f}" y2="{y + r}"/><path d="M {rx:.1f} {y - 2:.1f} Q {rx + 4:.1f} {y - r:.1f} {rx + r:.1f} {y - r:.1f}"/></g>'
    s += f'<circle cx="{ox:.1f}" cy="{y}" r="{r}" fill="none" stroke="{accent}" stroke-width="{w}"/>'
    if peak:
        ty = y - r - w / 2 - 16
        s += f'<polygon points="{pts((ox, ty - 34), (ox - 22, ty), (ox + 22, ty))}" fill="{peak}" stroke="{peak}" stroke-width="6" stroke-linejoin="round"/>'
    return s, ox + r - x0 + w

def monoline_icon(p):
    _, width = word()
    s, _ = word(x0=256 - width / 2 + 11, y=286)
    return tile(p) + s

def monogram(color=CREAM, accent=MID, peak=LIGHT, cx=240, cy=306, r=74, w=46):
    """The small-size mark: a monoline 'a' with the peak over it."""
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    s += f'<line x1="{cx + r}" y1="{cy - r}" x2="{cx + r}" y2="{cy + r}" stroke="{accent}" stroke-width="{w}" stroke-linecap="round"/>'
    ty = cy - r - w / 2 - 26
    s += f'<polygon points="{pts((cx + r, ty - 62), (cx + r - 40, ty), (cx + r + 40, ty))}" fill="{peak}" stroke="{peak}" stroke-width="10" stroke-linejoin="round"/>'
    return s

# ---------- Lockups ----------
def luminance(hex_color):
    def channel(c):
        c = int(hex_color[c:c + 2], 16) / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * channel(1) + 0.7152 * channel(3) + 0.0722 * channel(5)

def faces_on_white():
    """Apex's two faces for a white background: a pale light face would vanish, so use dark + ink."""
    return (DARK, INK) if luminance(LIGHT) > 0.65 else (LIGHT, DARK)

def lockup(mark, dark):
    bg, fg = (NAVY, CREAM) if dark else ("#FFFFFF", INK)
    s = f'<rect width="1200" height="400" fill="{bg}"/>'
    s += f'<g transform="translate(70 70) scale(0.52)">{mark}</g>'
    w, _ = word(color=fg, peak=None, x0=0, y=0, r=58, w=32, gap=44)
    s += f'<g transform="translate(400 222)">{w}</g>'
    return svg(s, 1200, 400)

def wordmark(dark):
    bg, fg = (NAVY, CREAM) if dark else ("#FFFFFF", INK)
    s = f'<rect width="1200" height="400" fill="{bg}"/>'
    w, width = word(color=fg, x0=0, y=0, r=70, w=38, gap=54)
    s += f'<g transform="translate({600 - width / 2 + 19:.1f} 232)">{w}</g>'
    return svg(s, 1200, 400)

FILES = {
    # Apex: overshoot on the peak, a slightly heavier leg; the small cut has thicker legs and a
    # bigger counter; the one-color cut keeps the 3D read with a split down the middle.
    "apex-icon": svg(tile("i_") + in_tile(apex("i_"))),
    "apex-small": svg(tile("s_") + in_tile(apex("s_", leg=90, bar_top=318, bar=44), 0.84)),
    "apex-mono": svg(apex("m_", INK, INK, split_gap=16)),
    # Apex Split: the one-color Apex as its own mark, on the tile, two-tone, with an accent arrowhead.
    "split-icon": svg(tile("si_") + in_tile(split("si_", CREAM))),
    "split-duo-icon": svg(tile("sd_") + in_tile(apex("sd_", LIGHT, DARK, split_gap=16))),
    "split-accent-icon": svg(tile("sa_") + in_tile(split("sa_", CREAM, accent=MID))),
    "split-small": svg(tile("ss_") + in_tile(split("ss_", CREAM, accent=MID, gap=26, leg=90, bar_top=318, bar=44), 0.84)),
    "split-lockup-light": lockup(split("sl_", INK, accent=MID), False),
    "split-lockup-dark": lockup(split("sk_", CREAM, accent=MID), True),
    "apex-mono-white": svg(f'<rect width="512" height="512" fill="{NAVY}"/>' + apex("w_", CREAM, CREAM, split_gap=16)),
    "apex-lockup-light": lockup(apex("l_", *faces_on_white()), False),
    "apex-lockup-dark": lockup(apex("d_"), True),
    # Mesh: a real A with a counter (the first draft had none), faceted shading per triangle;
    # the small cut drops the vertex dots and uses tile-colored seams instead of cream lines.
    "mesh-icon": svg(tile("i_") + in_tile(mesh(), 0.8)),
    "mesh-small": svg(tile("s_") + in_tile(mesh(stroke=None, dots=False), 0.86)),
    "mesh-mono": svg(mesh(fill=False, mono=INK, stroke_width=10, dot_scale=1.5)),
    "mesh-mono-white": svg(f'<rect width="512" height="512" fill="{NAVY}"/>' + mesh(fill=False, mono=CREAM, stroke_width=10, dot_scale=1.5)),
    "mesh-lockup-light": lockup(mesh(stroke="#FFFFFF", stroke_width=4, dots=False), False),
    "mesh-lockup-dark": lockup(mesh(stroke=NAVY, stroke_width=4, dots=False), True),
    # Monoline: even letter spacing from one rule (same gap between every letter), a rounded
    # peak; small sizes use the 'a' monogram, since a four-letter word can't survive 16 px.
    "monoline-icon": svg(monoline_icon("i_")),
    "monoline-small": svg(tile("s_") + monogram()),
    "monoline-mono": svg(word(color=INK, accent=INK, peak=INK, x0=256 - word()[1] / 2 + 11, y=286)[0]),
    "monoline-mono-white": svg(f'<rect width="512" height="512" fill="{NAVY}"/>' + word(color=CREAM, accent=CREAM, peak=CREAM, x0=256 - word()[1] / 2 + 11, y=286)[0]),
    "monoline-wordmark-light": wordmark(False),
    "monoline-wordmark-dark": wordmark(True),
}
for name, body in FILES.items():
    open(os.path.join(OUT, name + ".svg"), "w").write(body)

def nested(name, x, y, w, h, pref):
    body = FILES[name]
    vb = re.search(r'viewBox="([^"]+)"', body).group(1)
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', body, flags=re.S)
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{pref}{m.group(1)}"', inner)
    inner = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pref}{m.group(1)})', inner)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}</svg>'

def label(x, y, text, size=16, color="#C9D2F0", anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Avenir Next, Helvetica Neue, Arial" font-size="{size}" fill="{color}">{text}</text>'

# Size test: the small cuts at real pixel sizes (render at 640 px wide for 1:1).
sizes = [16, 24, 32, 48, 64, 128]
s = '<rect width="710" height="710" fill="#0E1326"/>'; n = 0
for row, base in enumerate(["apex", "mesh", "monoline", "split"]):
    y = 20 + row * 172
    s += label(16, y + 70, base.capitalize(), 18, "#FFFFFF")
    x = 120
    for size in sizes:
        s += nested(f"{base}-small", x, y + 128 - size, size, size, f"z{n}_"); n += 1
        s += label(x + size / 2, y + 150, f"{size}", 12, anchor="middle")
        x += size + 26
open(os.path.join(OUT, "sizes.svg"), "w").write(svg(s, 710, 710))

# Sheet (square, so Quick Look renders all of it): per finalist, icon / small / one-color (light, dark) / lockup light / lockup dark.
cols = ["icon", "small", "mono", "mono-white"]
s = '<rect width="1270" height="1270" fill="#0E1326"/>'; n = 0
s += label(30, 80, "Acro finalists", 40, "#FFFFFF") + label(30, 112, "icon · small-size cut · one color (light, dark) · lockups", 18)
lock = {"apex": "apex-lockup", "mesh": "mesh-lockup", "monoline": "monoline-wordmark"}
for row, base in enumerate(["apex", "mesh", "monoline"]):
    y = 150 + row * 330
    for c, v in enumerate(cols):
        x = 30 + c * 220
        if v == "mono":
            s += f'<rect x="{x + 12}" y="{y + 12}" width="196" height="196" rx="16" fill="#FFFFFF"/>'
        s += nested(f"{base}-{v}", x + 10, y + 10, 200, 200, f"q{n}_"); n += 1
        s += label(x + 110, y + 240, f"{base}-{v}", 15, anchor="middle")
    s += nested(f"{lock[base]}-light", 920, y + 10, 330, 110, f"q{n}_"); n += 1
    s += nested(f"{lock[base]}-dark", 920, y + 130, 330, 110, f"q{n}_"); n += 1
    s += label(1085, y + 270, f"{lock[base]}-light / -dark", 15, anchor="middle")
open(os.path.join(OUT, "sheet.svg"), "w").write(svg(s, 1270, 1270))
