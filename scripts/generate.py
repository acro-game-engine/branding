# SPDX-License-Identifier: MPL-2.0
# Copyright (c) 2026 The Acro Authors. The Acro marks drawn here are not covered: see TRADEMARKS.md.
# Writes the official Acro logo SVGs into logo/svg/. Usage: python3 scripts/generate.py
#
# The mark is the "Apex Split" A in the Arcade palette: a yellow lit half and a cyan shadow half,
# split down the middle, with a triangular counter and an open notch between the legs. It is drawn
# in a 512-unit space (the same geometry as the editor's EditorAppIcon.swift). The wordmark is the
# Monoline "acro": circles and straight strokes, so it needs no font.
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "logo", "svg")

YELLOW, CYAN, MAGENTA = "#FFE14D", "#22C7F0", "#FF3E8A"
INK, WHITE = "#111111", "#FFFFFF"
TILE_TOP, TILE_BOTTOM, GLOW, RIM = "#1E1E28", "#0A0A0F", "#3A3A55", "#4A4A66"


def a_mark(pid, left, right, split=True):
    """The A in its 512-unit design space. Left and right halves can differ in color."""
    gap = '<rect x="248.0" y="0" width="16" height="512" fill="black"/>' if split else ""
    return (f'<mask id="{pid}"><rect width="512" height="512" fill="white"/>'
            '<polygon points="256.0,230.9 291.4,302.0 220.6,302.0" fill="black"/>'
            '<polygon points="195.8,352.0 316.2,352.0 350.5,421.0 161.5,421.0" fill="black"/>'
            f'{gap}</mask><g mask="url(#{pid})">'
            f'<polygon points="256.0,86.0 90.0,420.0 256.0,420.0" fill="{left}"/>'
            f'<polygon points="256.0,86.0 256.0,420.0 422.0,420.0" fill="{right}"/></g>')


def wordmark(color, o=None):
    """Monoline "acro", centered on y=0, 553 units wide with its strokes. The final o takes the
    accent color `o` (cyan in the published lockup), or `color` when None."""
    return (f'<g fill="none" stroke="{color}" stroke-width="32" stroke-linecap="round">'
            '<circle cx="58.0" cy="0" r="58"/><line x1="116.0" y1="-58" x2="116.0" y2="58"/>'
            '<path d="M 259.0 -41.0 A 58 58 0 1 0 259.0 41.0"/>'
            '<line x1="303.0" y1="-58" x2="303.0" y2="58"/>'
            '<path d="M 303.0 -2.0 Q 307.0 -58.0 361.0 -58.0"/>'
            f'</g><circle cx="463.0" cy="0" r="58" fill="none" stroke="{o or color}" stroke-width="32"/>')


def svg(view, body, w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" width="{w}" height="{h}">\n'
            f'{body}\n</svg>\n')


def tile(pid):
    """The app-icon tile: macOS grid (412 of 512), near-black gradient, glow and a faint rim."""
    return (f'<defs><linearGradient id="{pid}_bg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{TILE_TOP}"/><stop offset="1" stop-color="{TILE_BOTTOM}"/></linearGradient>'
            f'<radialGradient id="{pid}_gl" cx="0.5" cy="0.55" r="0.5">'
            f'<stop offset="0" stop-color="{GLOW}" stop-opacity="0.45"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/>'
            '</radialGradient></defs>'
            f'<rect x="50" y="50" width="412" height="412" rx="92" fill="url(#{pid}_bg)"/>'
            f'<rect x="50" y="50" width="412" height="412" rx="92" fill="url(#{pid}_gl)"/>'
            f'<rect x="51" y="51" width="410" height="410" rx="91" fill="none" stroke="{RIM}" stroke-opacity="0.35" stroke-width="2"/>')


def lockup(pid, left, right, text, background=None, o=CYAN):
    """Mark + wordmark, as on the GitHub social preview and og image: the A about as tall as the
    wordmark, both centered on one line, the final o in cyan."""
    bg = f'<rect width="{LOCKUP_W}" height="400" fill="{background}"/>' if background else ""
    body = (bg + '<g transform="translate(18 81) scale(0.47)">' + a_mark(pid, left, right) + "</g>"
            '<g transform="translate(326 200)">' + wordmark(text, o) + "</g>")
    return svg(f"0 0 {LOCKUP_W} 400", body, LOCKUP_W, 400)


LOCKUP_W = 923

# The A's bounds are x 90..422, y 86..420; this square crop centers it with a little air.
MARK_VIEW = "75 69 362 362"

FILES = {
    # App icon: the A on the dark tile. Same art as the editor's Dock icon.
    "acro-icon.svg": svg("0 0 512 512", tile("ic") +
        '<g transform="translate(256 266) scale(0.78) translate(-256 -253)">' + a_mark("ic_a", YELLOW, CYAN) + "</g>", 512, 512),
    # The mark alone, transparent. For dark backgrounds (the primary use).
    "acro-mark.svg": svg(MARK_VIEW, a_mark("m_a", YELLOW, CYAN), 362, 362),
    # For light backgrounds: yellow loses contrast on white, so the lit half becomes cyan and the
    # shadow half ink.
    "acro-mark-on-light.svg": svg(MARK_VIEW, a_mark("ml_a", CYAN, INK), 362, 362),
    # One color, for single-ink printing, embossing, watermarks.
    "acro-mark-mono-black.svg": svg(MARK_VIEW, a_mark("mb_a", INK, INK), 362, 362),
    "acro-mark-mono-white.svg": svg(MARK_VIEW, a_mark("mw_a", WHITE, WHITE), 362, 362),
    # Wordmark alone, transparent.
    "acro-wordmark-dark.svg": svg("-30 -90 581 180", wordmark(WHITE, CYAN), 581, 180),
    "acro-wordmark-light.svg": svg("-30 -90 581 180", wordmark(INK, CYAN), 581, 180),
    "acro-wordmark-mono-white.svg": svg("-30 -90 581 180", wordmark(WHITE), 581, 180),
    "acro-wordmark-mono-black.svg": svg("-30 -90 581 180", wordmark(INK), 581, 180),
    # Lockups: mark + wordmark. Transparent versions, and versions on their background.
    "acro-lockup-dark.svg": lockup("ld_a", YELLOW, CYAN, WHITE),
    "acro-lockup-light.svg": lockup("ll_a", CYAN, INK, INK),
    "acro-lockup-dark-bg.svg": lockup("lbd_a", YELLOW, CYAN, WHITE, TILE_BOTTOM),
    "acro-lockup-light-bg.svg": lockup("lbl_a", CYAN, INK, INK, WHITE),
    # One color: mono mark + mono wordmark.
    "acro-lockup-mono-white.svg": lockup("lmw_a", WHITE, WHITE, WHITE, o=WHITE),
    "acro-lockup-mono-black.svg": lockup("lmb_a", INK, INK, INK, o=INK),
}

# The website's inline mark (acrogame.dev nav, hero and favicon): the same A redrawn as two paths in
# a 260x252 box, with its own slightly different yellow and cyan. Kept verbatim so the site's art
# is on file; prefer acro-mark.svg for new work.
WEB_MARK = svg("0 0 260 252",
    '<path fill="#fcd94a" d="M123 2v116l-19 37h19v41H80l-22 54H0z"/>'
    '<path fill="#24c6ee" d="M135 2l123 248h-57l-22-54h-44v-41h20l-20-37z"/>', 260, 252)

os.makedirs(OUT, exist_ok=True)
for name, body in FILES.items():
    open(os.path.join(OUT, name), "w").write(body)
open(os.path.join(OUT, "acro-mark-website.svg"), "w").write(WEB_MARK)
print(f"wrote {len(FILES) + 1} files to logo/svg/")
