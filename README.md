# Acro branding

The official Acro logo, app icon, colors and social images, with the scripts that make them.

**Writing about Acro?** [GUIDELINES.md](GUIDELINES.md) covers how to name, describe, credit and cite
Acro and its parts. [TRADEMARKS.md](TRADEMARKS.md) says how the name and logo may be used.

<p>
  <img src="logo/png/acro-lockup-dark-bg.png" width="420" alt="Acro lockup on dark">
  <img src="logo/png/acro-lockup-light-bg.png" width="420" alt="Acro lockup on light">
</p>

## The mark

The mark is the **Apex Split A**. It is an A cut down the middle, with a yellow lit half and a cyan
shadow half. It has a triangular counter that reads as an arrowhead pointing up, and an open notch
between the legs. The same art is the editor's Dock icon (`EditorAppIcon.swift` in the editor repo)
and appears on acrogame.dev, the GitHub social preview and the og image.

The wordmark is the **Monoline "acro"**. It is drawn from circles and straight strokes, so it needs
no font. In the full-color lockup the final **o** is cyan.

| File | Use |
| --- | --- |
| `logo/svg/acro-icon.svg` | App icon: the A on the rounded dark tile (macOS icon grid). |
| `logo/svg/acro-mark.svg` | The A alone, transparent. For dark backgrounds. **The default mark.** |
| `logo/svg/acro-mark-on-light.svg` | The A for light backgrounds: cyan lit half, ink shadow half. Yellow fades on white. |
| `logo/svg/acro-mark-mono-{black,white}.svg` | One color, for single-ink print, watermarks and embossing. |
| `logo/svg/acro-wordmark-{dark,light}.svg` | "acro" with the cyan o, for dark or light backgrounds. |
| `logo/svg/acro-wordmark-mono-{white,black}.svg` | "acro" in one color. |
| `logo/svg/acro-lockup-{dark,light}.svg` | Mark and wordmark side by side, transparent. |
| `logo/svg/acro-lockup-{dark,light}-bg.svg` | The same lockups on their background. |
| `logo/svg/acro-lockup-mono-{white,black}.svg` | One-color lockups. |
| `logo/svg/acro-mark-website.svg` | The website's inline copy of the mark (two paths, slightly different colors). For the record only. |
| `logo/png/` | Every SVG above rendered to PNG: icons at 16–1024 px, marks at 64/256/1024 px, wordmarks and lockups at 2x. |
| `app-icon/acro.icns` | macOS app icon (16–1024 px). |
| `app-icon/favicon.ico`, `favicon.svg`, `apple-touch-icon.png` | Website icons. The favicons use the bare mark: the tile is lost at 16 px. |
| `social/github-social-preview.png` | 1280×640 GitHub repository social preview (from the engine repo's `docs/images/`). |
| `social/og-image.jpg` | 1200×600 Open Graph image for acrogame.dev. |
| `marketing/` | Website imagery: the editor screenshot (3200×1800), the weather and time-of-day shots and the world map. |
| `fonts/inter/` | Inter, the brand typeface: variable, static and web versions, with its OFL license. |
| `GUIDELINES.md` | Naming, descriptions, claims, voice, credits and citation. |
| `explorations/` | The logo concepts and color schemes that led to the mark. Not for use. |

### Using the mark

- Use the files as they are. Don't redraw, stretch, rotate, recolor or outline them, or add effects.
  The exception is a drop shadow or glow behind the mark on busy backgrounds.
- Keep the split, the counter and the notch: they are what make the A.
- On light backgrounds use the `on-light` and `light` versions. On photos and busy backgrounds put the
  mark on a dark tile (`acro-icon.svg`) or use a mono version.
- Clear space: keep at least half the mark's height empty around it.
- Minimum size: 16 px for the mark and icon, 24 px tall for the lockup.
- Write the name **Acro** in text: capital A, the rest lowercase. Don't write "ACRO" or "AcRo". The
  lowercase "acro" belongs to the logo only.

## Colors

| Swatch | Name | Hex | Use |
| --- | --- | --- | --- |
| ![](https://placehold.co/24x24/FFE14D/FFE14D.png) | Yellow | `#FFE14D` | Lit half of the A |
| ![](https://placehold.co/24x24/22C7F0/22C7F0.png) | Cyan | `#22C7F0` | Shadow half of the A, the wordmark's o, links and highlights |
| ![](https://placehold.co/24x24/FF3E8A/FF3E8A.png) | Magenta | `#FF3E8A` | Accent, sparingly |
| ![](https://placehold.co/24x24/111111/111111.png) | Ink | `#111111` | Mark and text on light backgrounds |
| ![](https://placehold.co/24x24/0A0A0F/0A0A0F.png) | Tile bottom | `#0A0A0F` | Dark backgrounds; icon tile gradient (from `#1E1E28`) |
| ![](https://placehold.co/24x24/3A3A55/3A3A55.png) | Glow | `#3A3A55` | Glow behind the A on the tile |

`colors/palette.json` and `colors/palette.css` have the full set, including the acrogame.dev UI
colors.

The website's inline mark and CSS use a slightly softer yellow and cyan (`#FCD94A`, `#24C6EE`). The
values above are the canonical ones, used by the editor icon and these files.

## Type

The brand typeface is **[Inter](https://rsms.me/inter/)** 4.1 by Rasmus Andersson. It is also the
engine's UI font (`EngineCore/Fonts/Inter-Regular.ttf`, byte-identical to the copy here). Inter is
under the SIL Open Font License 1.1 (`fonts/inter/LICENSE.txt`), so it can be shipped and embedded
freely. Keep the license file with it.

| Folder | Use |
| --- | --- |
| `fonts/inter/InterVariable.ttf`, `InterVariable-Italic.ttf` | Install these on a desktop: every weight from 100 to 900 in two files. |
| `fonts/inter/static/` | Static TTFs, one per weight, for apps that don't support variable fonts. `InterDisplay-*` is the tighter cut for big headlines. |
| `fonts/inter/web/` | WOFF2 files and `inter.css` with the `@font-face` rules. |

- Headings use Inter SemiBold or Bold. Large titles use Inter Display. Body text uses Inter Regular.
- For code and labels, use the system monospace: `ui-monospace, "SF Mono", Menlo, Consolas, monospace`.
- The logo uses no font. Its wordmark is drawn, so never retype "acro" in Inter in its place.

acrogame.dev lists Inter in its font stack but does not load it yet, so on a Mac it shows San
Francisco. To make the site match, serve `fonts/inter/web/` and put `InterVariable` first in the
stack.

## Rebuilding

```sh
python3 scripts/generate.py      # logo/svg/*.svg from the geometry and palette in the script
PLAYWRIGHT_DIR=~/.acro-webtools node scripts/render.mjs   # logo/png/, app-icon/ (needs Chrome; .icns needs macOS)
```

To change a color or a proportion, edit `scripts/generate.py` and rebuild both. If the mark itself
changes, update `EditorAppIcon.swift` in the editor too: it draws the icon in code.

## License

Different parts have different terms. [LICENSE](LICENSE) has the details:

| Folder | Terms |
| --- | --- |
| `logo/`, `app-icon/`, `social/`, `marketing/`, `explorations/` | © 2026 The Acro Authors, all rights reserved. Use is allowed by the [trademark policy](TRADEMARKS.md). |
| `fonts/inter/` | Inter, [SIL Open Font License 1.1](fonts/inter/LICENSE.txt). |
| `scripts/`, `colors/` | [Mozilla Public License 2.0](LICENSES/MPL-2.0.txt), like the engine. |

The engine's MPL license does not cover the Acro name, logo or icon. [TRADEMARKS.md](TRADEMARKS.md)
says how others may use them. For example, "made with Acro" credits and articles about Acro need no
permission, but product names and merchandise do. Third-party material is listed in
[NOTICE.md](NOTICE.md).
