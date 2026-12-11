# Acro marketing and naming guidelines

How to name, describe, credit and cite Acro and its parts. This guide is for the project's own
website, docs, READMEs, release notes and posts, and for anyone writing about Acro. The logo rules
are in [README.md](README.md#using-the-mark). What others may do with the name and logo is in
[TRADEMARKS.md](TRADEMARKS.md).

## The name

- **Acro.** Capital A, the rest lowercase, in every kind of text: headings, sentences, slides.
- Not "ACRO", "acro", "AcRo" or "Acro™" in running text. Lowercase `acro` belongs to the logo and to
  code identifiers (`acro-game-engine`, `acro_module_v1`).
- Acro is the name of the whole project: the engine, the editor and the tools around them. On its
  own, "Acro" means the engine and editor together.
- Don't make it plural or a verb ("Acros", "acro-ing"). The possessive is fine: "Acro's renderer".
- It's not an abbreviation. Don't expand it, and don't write "A.C.R.O.".
- The first time Acro comes up in a piece, follow it with what it is:
  "Acro, a 2D and 3D game engine and editor written in Swift". After that, "Acro" is enough.

## Describing Acro

Use these as written, or shorten them. Don't add claims they don't make.

**Tagline** (9 words):
> 2D and 3D game engine and editor, written in Swift

**One sentence** (about 25 words):
> Acro is an open-source 2D and 3D game engine and editor written in Swift: you write your game in
> plain Swift, build worlds in the editor and reload code while it runs.

**Short** (about 50 words):
> Acro is an open-source, cross-platform 2D and 3D game engine and editor written in Swift. Games are
> plain Swift packages that render with Metal on macOS and Vulkan on Linux and Windows. The editor
> builds scenes, models, sprites, tilemaps, terrain, effects, sound and music, and reloads game code
> in about a second without stopping play.

**Long** (about 110 words, for press kits, store pages and "about" boxes):
> Acro is an open-source 2D and 3D game engine and editor written in Swift. You write your game as an
> ordinary Swift package: a script is a struct with an `update`, with no bindings or registration.
> Save a file and the editor swaps in the new code in about a second while the game keeps running.
>
> The editor has a scene view, inspector and asset browser. Its builder tools let you make models,
> pixel sprites, tilemaps, terrain, skies, weather, effects, sounds, music and game data without
> leaving it. Acro renders with Metal and Vulkan, with physically based materials, shadows, HDR
> post-processing and GPU culling for big worlds, and has 2D and 3D physics. Every editor command is also an MCP tool, so an AI agent can work in the
> editor too. Acro is licensed under the MPL 2.0.

**Keywords** for listings and search: game engine, game editor, Swift, 2D, 3D, pixel art, tilemaps, open source, Metal,
Vulkan, macOS, Linux, Windows, hot reload, ECS, MCP.

## Names of the parts

In prose, product parts are capitalized like names. Concepts are ordinary lowercase nouns. Code
names keep their exact spelling and go in `code` font.

### Products and repositories

| Say | Not | What it is |
| --- | --- | --- |
| **Acro** | the Acro engine project, AcroEngine | The project; the engine and editor together. |
| **the Acro engine**, **the engine** | Acro Engine (as a product name), the Acro runtime | The Swift package games depend on. In code: the `Engine` library, package `engine`. |
| **the Acro editor**, **the editor** | the Acro IDE, Acro Studio | The desktop app. In titles and buttons: **Acro Editor** ("Download Acro Editor"). In code and on the command line: `Editor`. |
| **builders**, **the builder tools** | plugins, modules, add-ons | The content tools inside the editor. |
| **the samples** | the examples repo | The Demo, SampleGame and Orbfall. |
| **acro-game-engine** | Acro Game Engine (as a company or team name) | The GitHub organization. Written in lowercase with hyphens, like a URL. |
| **the Acro Team** | Acro Inc., the Acro Authors, the Acro devs | The people who make Acro, and the copyright and trademark holder. In legal text and credits: "The Acro Team". |

### Builders

A builder's name is its subject followed by "Builder", both capitalized: **the Mesh Builder**, **the
Music Builder**. Use "the" in sentences ("open the Terrain Builder"). The current builders:

Mesh, VFX, Post-FX, Sky, Weather, Terrain, Character, Sound, Music, Data Table, Pixel Sprite,
Tilemap, GridMap, Path, Behavior Tree, UI / HUD, Dialogue, Timeline, Animation Graph, Material,
Visual Script and Ability.

Write "the Mesh Builder", not "MeshBuilder", "mesh builder" or "the mesh tool". Features that
aren't builders stay lowercase: quests, loot tables, streamed worlds, zone maps.

### Tools, programs and samples

These are the names of programs and targets. Write them exactly, in `code` font when you mean the
program itself:

| Name | What it is |
| --- | --- |
| `GameRunner` | Runs a game outside the editor. In prose: "the game runner" or "`GameRunner`". |
| `EngineMCP`, the MCP server | The engine's MCP server, which lets AI agents control a game or the editor. |
| `NetZone`, `AcroAuth`, `AcroLoginServer`, `EngineDB`, `AcroBots` | The server tools for multiplayer games. |
| **Demo** | The engine's feature and rendering scenes. |
| **SampleGame** | A small example game and its editor project. One word, capital S and G. |
| **Orbfall** | An arcade sample game. One word, capital O. |

### Concepts

These are ordinary nouns, so write them in lowercase: game module, project, scene, prefab, variant,
script, component, system, entity, builder, asset, asset pack, playtest, hot reload, dedicated
server, zone server.

Capitalize one only when you mean the type in code, and then put it in code font: `Script`,
`World`, `Engine`, `EngineConfig`.

## Facts and claims

Say only what's true of the current release, and say it plainly.

| Topic | Say | Don't say |
| --- | --- | --- |
| License | "open source under the Mozilla Public License 2.0 (MPL 2.0)"; "free to use in commercial and closed-source games" | "MIT", "public domain", "free forever", "no strings attached" |
| 2D and 3D | "2D and 3D games": sprites, pixel art, tilemaps, 2D physics and 2D cameras, alongside full 3D | "3D-only", or 2D as an afterthought ("also does 2D") |
| Language | "written in Swift"; "games are written in Swift" | "Swift-based scripting language", "uses Swift scripting". The game code *is* Swift. |
| Graphics | "Metal on macOS, Vulkan on Linux and Windows" | "DirectX", "OpenGL", "console support" |
| Platforms | "macOS and Linux". Add Windows as "Windows (configured, not yet tested)" until it has been tested. | "runs everywhere", "every platform" |
| Web | "export to the browser (WebGPU, with a WebGL 2 fallback), in preview" | "full web support" |
| Hot reload | "reloads game code in about a second, while the game keeps running" | "instant", "zero-downtime" |
| AI | "every editor command is an MCP tool an AI agent can call" | "AI-powered", "AI makes your game", "built with AI" |
| Versions | "Acro 1.0" (or the exact version, "Acro 1.0.0") | "Acro v1", "Acro 2026" |

Other rules:

- **Numbers need a source.** Give a figure (reload time, frame time, build time) only if a test or a
  measurement in the docs or changelog backs it, and say what it was measured on. When in doubt,
  leave the number out.
- **No superlatives you can't prove**: "fastest", "best", "most powerful", "industry-leading",
  "AAA". Describe what Acro does instead.
- **Comparisons with other engines** must be factual, current and specific ("written in Swift,
  where most engines use C++ or C#"). Don't run them down, and don't use their logos.
- **Unreleased work** is "planned" or "in progress", never described as available.

## Voice

Acro's copy is plain, specific and confident without hype. The README and acrogame.dev set the tone.

- Write short, concrete sentences. Show what the user does or gets: "Save the file and the editor
  swaps it in" is better than "seamless iteration".
- Name the actual feature instead of a buzzword: "GPU culling and impostors for big worlds", not
  "next-gen rendering".
- Use "you" for the reader and "Acro" or "the editor" as the subject. "We" is fine in posts and
  release notes.
- Use sentence case for headings and buttons: "Get started", "View on GitHub".
- Avoid: revolutionary, seamless, cutting-edge, next-gen, blazing fast, game-changer, unleash,
  supercharge, magic.

## Referring to Acro

### Links

Link to these canonical addresses:

| What | Link |
| --- | --- |
| Website | https://acrogame.dev |
| Source (engine) | https://github.com/acro-game-engine/engine |
| Editor downloads | https://github.com/acro-game-engine/editor/releases |
| Documentation | https://acro-game-engine.github.io/engine/documentation/engine/ |
| Logos and brand files | https://github.com/acro-game-engine/branding |

When you link Acro's name, link it to the website. In developer-facing text, link it to the
engine repository instead.

### "Made with Acro"

Games and tools built with Acro are welcome to say so. This is never required.

- **Credit text**: "Made with Acro" or "Built with Acro". In full credits:
  "Made with Acro (acrogame.dev), © The Acro Team, MPL 2.0".
- **Logo**: use `logo/svg/acro-lockup-dark.svg` or `acro-lockup-light.svg`, or the mark alone, at
  the sizes and with the clear space in [README.md](README.md#using-the-mark). Don't put it in
  your game's own logo.
- **Splash screens** may show the Acro lockup for up to 2 seconds, after your own logo.
- **README badge**:

  ```markdown
  [![Made with Acro](https://img.shields.io/badge/made%20with-Acro-22C7F0)](https://acrogame.dev)
  ```

  [![Made with Acro](https://img.shields.io/badge/made%20with-Acro-22C7F0)](https://acrogame.dev)

### Citing Acro

In papers, talks and reports, cite the release you used:

> The Acro Team. *Acro: 2D and 3D game engine and editor, written in Swift*. Version 1.0.0, 2026.
> https://github.com/acro-game-engine/engine

```bibtex
@software{acro,
  author  = {{The Acro Team}},
  title   = {Acro: 2D and 3D game engine and editor, written in Swift},
  version = {1.0.0},
  year    = {2026},
  url     = {https://github.com/acro-game-engine/engine},
  license = {MPL-2.0}
}
```

## Images and video

- Use real, unretouched output from Acro: renders, editor screenshots and screen recordings. Say what
  a picture shows ("the Sky Builder's sunset preset"). Concept art and mock-ups must be labeled as such.
- Take editor screenshots sharp, at the window's full resolution (the editor's
  `view.screenshot {source: "window"}` at 3200×1800). Don't take them scaled down or stretched.
- Show the engine, worlds and tools, not character close-ups. acrogame.dev deliberately has no
  character renders.
- Third-party models or art in a shot must be licensed for it, and credited when their license asks.
  List them in [NOTICE.md](NOTICE.md) when they're added to `marketing/`.
- Use `social/github-social-preview.png` (1280×640) and `social/og-image.jpg` (1200×600) for link
  previews. Don't make new ones with other layouts.

## Checklist

Before publishing anything about Acro:

- [ ] "Acro" is spelled with a capital A and the rest lowercase, and the first mention says what it is.
- [ ] Part names follow the tables above: the editor, the Mesh Builder, `GameRunner`, SampleGame.
- [ ] Every claim is true of the current release. Windows and web are qualified. Every number has
      a source.
- [ ] There are no hype words or unprovable superlatives.
- [ ] The links point to the canonical addresses.
- [ ] The logos are the unmodified files from this repository.
- [ ] The images are real Acro output, and third-party content in them is licensed and credited.
