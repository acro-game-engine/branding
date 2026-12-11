import math, os, re, sys
# Generates concepts 06-25 and overview.svg into the folder given (01-05 are hand-written SVGs).
# Usage: python3 generate.py .   then preview with: qlmanage -t -s 512 -o previews *.svg
out = sys.argv[1]
LIGHT, MID, DARK, INK, CREAM = "#FFC15E", "#F2803A", "#C9502E", "#1B2343", "#FFF4E0"

def tile(p, fill=None):
    if fill:
        return f'<rect x="50" y="50" width="412" height="412" rx="92" fill="{fill}"/>'
    return (f'<defs><linearGradient id="{p}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34457A"/><stop offset="1" stop-color="#161D38"/></linearGradient>'
            f'<radialGradient id="{p}gl" cx="0.5" cy="0.55" r="0.5"><stop offset="0" stop-color="#5A6FB8" stop-opacity="0.45"/><stop offset="1" stop-color="#5A6FB8" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="50" y="50" width="412" height="412" rx="92" fill="url(#{p}bg)"/><rect x="50" y="50" width="412" height="412" rx="92" fill="url(#{p}gl)"/>'
            f'<rect x="51" y="51" width="410" height="410" rx="91" fill="none" stroke="#6C7FC4" stroke-opacity="0.35" stroke-width="2"/>')

def pts(*ps): return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)

# The Apex A outline as polygons (outer triangle minus counter and opening), reused by several concepts.
def a_mask(p):
    return (f'<mask id="{p}a"><rect width="512" height="512" fill="white"/>'
            f'<polygon points="256,232 290,300 222,300" fill="black"/><polygon points="197,350 315,350 351,421 161,421" fill="black"/></mask>')

C = {}

def c06(p):  # Range: a big peak and a smaller one, split light/shadow, snow caps.
    s = tile(p)
    for (cx, top, base, half) in [(316, 176, 392, 104), (216, 124, 392, 128)]:
        s += f'<polygon points="{pts((cx,top),(cx-half,base),(cx,base))}" fill="{LIGHT}"/><polygon points="{pts((cx,top),(cx,base),(cx+half,base))}" fill="{DARK}"/>'
        k = 0.28; h = (base-top)*k; w = half*k
        s += f'<polygon points="{pts((cx,top),(cx-w,top+h),(cx-w/3,top+h-14),(cx,top+h+6),(cx+w/3,top+h-14),(cx+w,top+h))}" fill="{CREAM}"/>'
    s += f'<rect x="100" y="392" width="312" height="10" rx="5" fill="{MID}"/>'
    return s
C["06-range"] = (c06, "Range", "Two peaks, lit and shadowed, with snow caps: the summit meaning of *akros*.")

def c07(p):  # Acropolis: pediment + columns.
    s = tile(p)
    s += f'<polygon points="{pts((256,118),(110,214),(402,214))}" fill="{LIGHT}"/><polygon points="{pts((256,150),(170,200),(342,200))}" fill="#26305A"/>'
    s += f'<rect x="110" y="222" width="292" height="18" fill="{MID}"/>'
    for x in [132, 192, 252, 312, 372]:
        s += f'<rect x="{x-2}" y="248" width="12" height="118" fill="{DARK}"/><rect x="{x-14}" y="248" width="20" height="118" fill="{CREAM}"/>'
    s += f'<rect x="100" y="370" width="312" height="18" fill="{MID}"/><rect x="88" y="392" width="336" height="14" fill="{DARK}"/>'
    return s
C["07-acropolis"] = (c07, "Acropolis", "A temple front: a pediment over five columns. *Acro-* polis, the high city; reads as solid, classical, \"built to last\".")

def c08(p):  # Trapeze.
    s = tile(p)
    s += f'<rect x="96" y="104" width="320" height="14" rx="7" fill="{CREAM}" opacity="0.5"/>'
    s += f'<line x1="200" y1="112" x2="160" y2="330" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/><line x1="312" y1="112" x2="352" y2="330" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<rect x="138" y="322" width="236" height="26" rx="13" fill="{MID}"/>'
    s += f'<circle cx="256" cy="246" r="26" fill="{LIGHT}"/><path d="M 256 272 Q 256 310 222 330 M 256 272 Q 256 310 290 330" stroke="{LIGHT}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    return s
C["08-trapeze"] = (c08, "Trapeze", "A trapeze: the ropes form the legs of an A and the bar its crossbar, with an acrobat swinging.")

def c09(p):  # Balance: inverted triangle balanced on a wire.
    s = tile(p)
    s += f'<line x1="80" y1="330" x2="432" y2="330" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/>'
    s += f'<polygon points="{pts((256,326),(156,150),(256,150))}" fill="{LIGHT}"/><polygon points="{pts((256,326),(256,150),(356,150))}" fill="{DARK}"/>'
    s += f'<circle cx="256" cy="392" r="10" fill="{MID}" opacity="0.8"/><circle cx="222" cy="392" r="6" fill="{MID}" opacity="0.5"/><circle cx="290" cy="392" r="6" fill="{MID}" opacity="0.5"/>'
    return s
C["09-balance"] = (c09, "Balance", "An inverted Apex balanced on a tightrope: precision and poise. Upside down it is a V, so it pairs with the A as a play on stability.")

def c10(p):  # Pixel A.
    rows = ["...##...", "..####..", ".##..##.", ".##..##.", "##....##", "########", "##....##", "##....##"]
    s = tile(p); size = 36; ox = 256 - 4*size; oy = 112
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == "#":
                color = LIGHT if c < 4 else DARK
                if r == 5: color = MID
                s += f'<rect x="{ox+c*size+2}" y="{oy+r*size+2}" width="{size-4}" height="{size-4}" rx="4" fill="{color}"/>'
    return s
C["10-pixel"] = (c10, "Pixel", "An 8×8 pixel A in the brand colors. Retro, unmistakably \"games\", and pixel-perfect at 16 px.")

def c11(p):  # Low-poly wireframe A.
    V = {"t": (256, 104), "l": (120, 404), "r": (392, 404), "m": (256, 290), "lc": (182, 290), "rc": (330, 290), "il": (214, 404), "ir": (298, 404), "lt": (205, 200), "rt": (307, 200)}
    tris = [("t", "lt", "rt", LIGHT), ("lt", "lc", "m", LIGHT), ("lt", "m", "rt", MID), ("rt", "m", "rc", DARK), ("lc", "l", "il", LIGHT), ("rc", "ir", "r", DARK), ("lc", "il", "m", MID), ("m", "ir", "rc", DARK)]
    s = tile(p)
    for a, b, c, col in tris:
        s += f'<polygon points="{pts(V[a],V[b],V[c])}" fill="{col}" fill-opacity="0.85" stroke="{CREAM}" stroke-width="3" stroke-linejoin="round"/>'
    for v in V.values(): s += f'<circle cx="{v[0]}" cy="{v[1]}" r="7" fill="{CREAM}"/>'
    return s
C["11-mesh"] = (c11, "Mesh", "A low-poly A drawn as a triangle mesh with its vertices showing: what an engine actually renders.")

def arrow(x1, y1, x2, y2, col, w=14, head=30):
    ang = math.atan2(y2-y1, x2-x1); bx, by = x2 - head*math.cos(ang), y2 - head*math.sin(ang)
    nx, ny = -math.sin(ang)*head*0.6, math.cos(ang)*head*0.6
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{pts((x2,y2),(bx+nx,by+ny),(bx-nx,by-ny))}" fill="{col}"/>')

def c12(p):  # Gizmo.
    s = tile(p)
    s += f'<line x1="256" y1="140" x2="140" y2="400" stroke="{LIGHT}" stroke-width="26" stroke-linecap="round"/><line x1="256" y1="140" x2="372" y2="400" stroke="{DARK}" stroke-width="26" stroke-linecap="round"/>'
    s += arrow(256, 150, 256, 92, CREAM, 14, 34)
    s += arrow(256, 318, 150, 318, "#E5484D", 12, 28) + arrow(256, 318, 362, 318, "#3E9BFF", 12, 28)
    s += f'<rect x="242" y="304" width="28" height="28" rx="4" fill="#46C46B"/>'
    return s
C["12-gizmo"] = (c12, "Gizmo", "An A whose crossbar is a transform gizmo (red/blue axis arrows, green center) and whose peak is the up-arrow: the editor's move tool as a letter.")

def c13(p):  # Origami fold.
    s = tile(p)
    s += f'<polygon points="{pts((256,96),(112,412),(256,330))}" fill="{LIGHT}"/>'
    s += f'<polygon points="{pts((256,96),(256,330),(400,412))}" fill="{MID}"/>'
    s += f'<polygon points="{pts((256,330),(190,372),(322,372))}" fill="{DARK}"/>'
    return s
C["13-fold"] = (c13, "Fold", "A paper-folded A: two panels hinged at a crease, with a shadowed fold for the crossbar. Light and crafted.")

def c14(p):  # Ziggurat with doorway.
    s = tile(p)
    for i, w in enumerate([300, 236, 172, 108, 44]):
        y = 372 - i*58
        s += f'<rect x="{256-w/2}" y="{y}" width="{w/2}" height="48" fill="{LIGHT}"/><rect x="256" y="{y}" width="{w/2}" height="48" fill="{DARK}"/>'
    s += f'<path d="M 230 420 L 230 340 A 26 26 0 0 1 282 340 L 282 420 Z" fill="#1E2747"/>'
    return s
C["14-steps"] = (c14, "Steps", "A stepped pyramid with a doorway, split lit/shadow. Climbing to the top, level by level: a good fit for games.")

def c15(p):  # Loop ribbon.
    s = tile(p)
    s += f'<path d="M 132 400 L 256 112 L 352 336 C 372 384 300 400 256 352 C 222 314 300 290 380 310 L 400 316" fill="none" stroke="{MID}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="M 132 400 L 256 112" fill="none" stroke="{LIGHT}" stroke-width="34" stroke-linecap="round"/>'
    return s
C["15-loop"] = (c15, "Loop", "One continuous stroke that rises to the peak and then loops back to make the crossbar: an acrobatic loop-the-loop.")

def c16(p):  # Spotlight.
    s = f'<defs><linearGradient id="{p}cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{LIGHT}" stop-opacity="0.95"/><stop offset="1" stop-color="{LIGHT}" stop-opacity="0.15"/></linearGradient></defs>'
    s = tile(p) + s
    s += f'<polygon points="{pts((236,110),(276,110),(380,372),(132,372))}" fill="url(#{p}cone)"/>'
    s += f'<rect x="222" y="92" width="68" height="30" rx="8" fill="{CREAM}"/>'
    s += f'<ellipse cx="256" cy="372" rx="124" ry="26" fill="{MID}"/>'
    s += f'<circle cx="256" cy="330" r="22" fill="#1E2747"/>'
    return s
C["16-spotlight"] = (c16, "Spotlight", "A stage light whose beam forms the A, with a performer in the pool of light. Showtime: the moment a game runs.")

def c17(p):  # Lowercase a in circle.
    s = tile(p)
    s += f'<circle cx="256" cy="256" r="150" fill="{MID}"/>'
    s += f'<circle cx="240" cy="270" r="62" fill="none" stroke="{CREAM}" stroke-width="34"/><rect x="302" y="176" width="34" height="172" rx="17" fill="{CREAM}"/>'
    return s
C["17-roundel"] = (c17, "Roundel", "A geometric lowercase *a* in an orange disc. Friendly and simple; it matches the wordmark's lowercase.")

def c18(p):  # Gamepad face buttons.
    s = tile(p)
    for (cx, cy, col, lab) in [(256, 150, "#3E9BFF", ""), (160, 256, "#46C46B", ""), (352, 256, "#E5484D", ""), (256, 362, MID, "A")]:
        big = lab == "A"
        s += f'<circle cx="{cx}" cy="{cy}" r="{60 if big else 44}" fill="{col if big else col}" fill-opacity="{1 if big else 0.55}"/>'
    s += f'<g transform="translate(256 362) scale(0.26) translate(-256 -270)"><polygon points="256,92 92,420 420,420" fill="{CREAM}" mask="url(#{p}a)"/></g><defs>{a_mask(p)}</defs>'
    return s
C["18-buttons"] = (c18, "Buttons", "A gamepad's four face buttons, with the bottom one, the \"A\" button, lit up in the brand orange. Press A to start.")

def c19(p):  # Hex badge.
    s = tile(p)
    hexp = [(256 + 168*math.cos(math.radians(a)), 262 + 168*math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    s += f'<defs>{a_mask(p)}</defs><polygon points="{pts(*hexp)}" fill="{MID}"/>'
    s += f'<g transform="translate(256 270) scale(0.62) translate(-256 -270)"><polygon points="256,92 92,420 420,420" fill="#1E2747" mask="url(#{p}a)"/></g>'
    return s
C["19-hex"] = (c19, "Hex", "The A punched out of a hexagon badge. Hexagons are the tabletop and strategy-game tile; the badge doubles as a sticker.")

def c20(p):  # Extruded isometric A.
    s = tile(p) + f'<defs>{a_mask(p)}</defs><g transform="translate(244 262) scale(0.74) translate(-256 -256)">'
    for i in range(28, 0, -2):
        s += f'<polygon points="256,92 92,420 420,420" fill="{DARK}" mask="url(#{p}a)" transform="translate({i} {i*0.6})"/>'
    s += f'<polygon points="256,92 92,420 420,420" fill="{LIGHT}" mask="url(#{p}a)"/></g>'
    return s
C["20-extrude"] = (c20, "Extrude", "The Apex A extruded into a solid block letter: a flat shape becoming 3D, which is what an engine does.")

def c21(p):  # Shield crest.
    s = tile(p)
    s += f'<path d="M 256 96 L 392 140 L 392 260 C 392 340 330 392 256 420 C 182 392 120 340 120 260 L 120 140 Z" fill="{CREAM}"/>'
    s += f'<path d="M 256 112 L 376 152 L 376 260 C 376 330 322 378 256 402 Z" fill="{DARK}"/><path d="M 256 112 L 136 152 L 136 260 C 136 330 190 378 256 402 Z" fill="{LIGHT}"/>'
    s += f'<polyline points="{pts((168,330),(256,180),(344,330))}" fill="none" stroke="{CREAM}" stroke-width="32" stroke-linejoin="miter"/><line x1="208" y1="290" x2="304" y2="290" stroke="{CREAM}" stroke-width="22"/>'
    return s
C["21-crest"] = (c21, "Crest", "A heraldic shield with a chevron A. Reads as \"guild\" or \"studio\", a good fit for a team or game-jam badge.")

def star(cx, cy, r, col):
    pp = []
    for i in range(8):
        a = math.radians(-90 + i*45); rr = r if i % 2 == 0 else r*0.28
        pp.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
    return f'<polygon points="{pts(*pp)}" fill="{col}"/>'

def c22(p):  # Spark.
    s = tile(p)
    s += f'<polyline points="{pts((140,404),(256,170),(372,404))}" fill="none" stroke="{CREAM}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<line x1="196" y1="320" x2="316" y2="320" stroke="{MID}" stroke-width="18" stroke-linecap="round"/>'
    s += star(256, 136, 64, LIGHT) + star(352, 168, 20, MID) + star(170, 196, 14, MID)
    return s
C["22-spark"] = (c22, "Spark", "A thin monoline A topped by a four-point spark. Light and magical; it suits \"make something\" messaging.")

def c23(p):  # Ascend chevrons.
    s = tile(p)
    for i, col in enumerate([DARK, MID, LIGHT]):
        y = 360 - i*84
        s += f'<polyline points="{pts((146,y+60),(256,y-40),(366,y+60))}" fill="none" stroke="{col}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/>'
    return s
C["23-ascend"] = (c23, "Ascend", "Three stacked chevrons rising from shadow to light, like a level-up or rank insignia. Strong motion, and works in one color.")

def c24(p):  # Monoline wordmark "acro" in a tile, drawn with strokes (no font).
    s = tile(p)
    w = 22; y = 290; r = 38
    s += f'<g transform="translate(256 262) scale(0.8) translate(-251 -262)"><g fill="none" stroke="{CREAM}" stroke-width="{w}" stroke-linecap="round">'
    s += f'<circle cx="118" cy="{y}" r="{r}"/><line x1="{118+r}" y1="{y-r}" x2="{118+r}" y2="{y+r}"/>'
    s += f'<path d="M {222+r*math.cos(math.radians(-45)):.1f} {y+r*math.sin(math.radians(-45)):.1f} A {r} {r} 0 1 0 {222+r*math.cos(math.radians(45)):.1f} {y+r*math.sin(math.radians(45)):.1f}"/>'
    s += f'<line x1="284" y1="{y-r}" x2="284" y2="{y+r}"/><path d="M 284 {y-6} Q 290 {y-r} 324 {y-r}"/>'
    s += f'</g><circle cx="384" cy="{y}" r="{r}" fill="none" stroke="{MID}" stroke-width="{w}"/>'
    s += f'<polygon points="{pts((384,184),(366,214),(402,214))}" fill="{LIGHT}"/></g>'
    return s
C["24-monoline"] = (c24, "Monoline", "\"acro\" drawn from circles and straight strokes, so it needs no font, with a small peak over the final o. A wordmark that fits in an app icon.")

def c25(p):  # Keyframes timeline.
    s = tile(p)
    s += f'<line x1="96" y1="384" x2="416" y2="384" stroke="{CREAM}" stroke-opacity="0.4" stroke-width="6" stroke-linecap="round"/>'
    ys = [360, 280, 200, 140, 200, 280, 360]
    xs = [116 + i*46.7 for i in range(7)]
    s += f'<polyline points="{pts(*zip(xs, ys))}" fill="none" stroke="{MID}" stroke-width="8" stroke-dasharray="2 14" stroke-linecap="round"/>'
    for i, (x, y) in enumerate(zip(xs, ys)):
        col = LIGHT if i < 3 else (CREAM if i == 3 else DARK)
        r = 24 if i == 3 else 17
        s += f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" transform="rotate(45 {x:.1f} {y})" fill="{col}"/>'
        s += f'<line x1="{x:.1f}" y1="378" x2="{x:.1f}" y2="390" stroke="{CREAM}" stroke-opacity="0.6" stroke-width="4"/>'
    return s
C["25-keyframes"] = (c25, "Keyframes", "Keyframe diamonds on a timeline, tracing a peak, like an animation curve. Speaks to the editor's animation side.")

def svg(inner, w=512, h=512):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{inner}\n</svg>\n'

for name, (fn, title, desc) in C.items():
    open(os.path.join(out, name + ".svg"), "w").write(svg(fn(name.split("-")[0] + "_")))

# Overview sheet: all 25 (the five hand-written ones are nested by reference to their content).
files = sorted(f for f in os.listdir(out) if re.match(r"\d\d-.*\.svg$", f) and "wordmark-dark" not in f)
cell = 240; cols = 5; label = 34; cellw = cell + label
sheet = f'<rect width="{cols*cellw}" height="{5*(cell+label)}" fill="#0E1326"/>'
for i, f in enumerate(files[:25]):
    body = open(os.path.join(out, f)).read()
    m = re.search(r'viewBox="([^"]+)"', body); vb = m.group(1)
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', body, flags=re.S)
    pref = f"s{i}_"
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{pref}{m.group(1)}"', inner)
    inner = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pref}{m.group(1)})', inner)
    x, y = (i % cols)*cellw + label/2, (i // cols)*(cell+label)
    sheet += f'<svg x="{x+10}" y="{y+10}" width="{cell-20}" height="{cell-20}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}</svg>'
    sheet += f'<text x="{x+cell/2}" y="{y+cell+14}" text-anchor="middle" font-family="Avenir Next, Helvetica Neue, Arial" font-size="18" fill="#C9D2F0">{f[:-4]}</text>'
open(os.path.join(out, "overview.svg"), "w").write(svg(sheet, cols*cellw, 5*(cell+label)))
print("\n".join(f"{n}|{t}|{d}" for n, (fn, t, d) in C.items()))
