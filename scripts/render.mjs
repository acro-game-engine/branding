// SPDX-License-Identifier: MPL-2.0
// Copyright (c) 2026 The Acro Authors. The Acro marks drawn here are not covered: see TRADEMARKS.md.
// Renders logo/svg/*.svg to PNGs, and builds app-icon/acro.icns and app-icon/favicon.ico.
// Needs Playwright with Chromium. Either `npm i playwright` here, or point PLAYWRIGHT_DIR at a folder
// whose node_modules has it: PLAYWRIGHT_DIR=~/.acro-webtools node scripts/render.mjs
// The .icns step needs macOS (iconutil).
import { createRequire } from "node:module";
import { readFileSync, writeFileSync, mkdirSync, rmSync, existsSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const require = createRequire(process.env.PLAYWRIGHT_DIR ? join(process.env.PLAYWRIGHT_DIR, "x.js") : import.meta.url);
const { chromium } = require("playwright");

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const svgDir = join(root, "logo", "svg");
const pngDir = join(root, "logo", "png");
const iconDir = join(root, "app-icon");
mkdirSync(pngDir, { recursive: true });
mkdirSync(iconDir, { recursive: true });

const browser = await chromium.launch({ channel: process.env.PLAYWRIGHT_CHANNEL ?? "chrome" }); // installed Google Chrome by default
const page = await browser.newPage();

// Renders one SVG at width x height with a transparent background.
async function render(svgName, width, height) {
  const svg = readFileSync(join(svgDir, svgName), "utf8");
  const src = "data:image/svg+xml;base64," + Buffer.from(svg).toString("base64");
  // Draw onto a canvas of the exact size: no page layout, scrollbars or device scale involved.
  const dataURL = await page.evaluate(async ({ src, width, height }) => {
    const img = new Image();
    img.src = src;
    await img.decode();
    const canvas = document.createElement("canvas");
    canvas.width = width;
    canvas.height = height;
    canvas.getContext("2d").drawImage(img, 0, 0, width, height);
    return canvas.toDataURL("image/png");
  }, { src, width, height });
  return Buffer.from(dataURL.split(",")[1], "base64");
}

const jobs = [
  ...[16, 32, 64, 128, 256, 512, 1024].map((s) => ["acro-icon.svg", s, s, `acro-icon-${s}.png`]),
  ...[64, 256, 1024].flatMap((s) => [
    ["acro-mark.svg", s, s, `acro-mark-${s}.png`],
    ["acro-mark-on-light.svg", s, s, `acro-mark-on-light-${s}.png`],
    ["acro-mark-mono-black.svg", s, s, `acro-mark-mono-black-${s}.png`],
    ["acro-mark-mono-white.svg", s, s, `acro-mark-mono-white-${s}.png`],
  ]),
  ...["dark", "light", "mono-white", "mono-black"].map((v) => [`acro-wordmark-${v}.svg`, 1162, 360, `acro-wordmark-${v}.png`]),
  ...["dark", "light", "dark-bg", "light-bg", "mono-white", "mono-black"].map((v) => [`acro-lockup-${v}.svg`, 1846, 800, `acro-lockup-${v}.png`]),
];
for (const [svg, w, h, out] of jobs) writeFileSync(join(pngDir, out), await render(svg, w, h));

// macOS .icns from an iconset.
const iconset = join(iconDir, "acro.iconset");
rmSync(iconset, { recursive: true, force: true });
mkdirSync(iconset);
for (const s of [16, 32, 128, 256, 512]) {
  writeFileSync(join(iconset, `icon_${s}x${s}.png`), await render("acro-icon.svg", s, s));
  writeFileSync(join(iconset, `icon_${s}x${s}@2x.png`), await render("acro-icon.svg", s * 2, s * 2));
}
if (process.platform === "darwin") {
  execFileSync("iconutil", ["-c", "icns", iconset, "-o", join(iconDir, "acro.icns")]);
}
rmSync(iconset, { recursive: true, force: true });

// favicon.ico (16, 32, 48) with PNG-compressed entries, from the transparent mark: the tile's
// rounded corners and rim are lost at favicon sizes.
const icoSizes = [16, 32, 48];
const images = [];
for (const s of icoSizes) images.push(await render("acro-mark.svg", s, s));
const header = Buffer.alloc(6 + 16 * images.length);
header.writeUInt16LE(0, 0); header.writeUInt16LE(1, 2); header.writeUInt16LE(images.length, 4);
let offset = header.length;
images.forEach((img, i) => {
  const e = 6 + 16 * i, s = icoSizes[i];
  header.writeUInt8(s, e); header.writeUInt8(s, e + 1);
  header.writeUInt16LE(1, e + 4); header.writeUInt16LE(32, e + 6);
  header.writeUInt32LE(img.length, e + 8); header.writeUInt32LE(offset, e + 12);
  offset += img.length;
});
writeFileSync(join(iconDir, "favicon.ico"), Buffer.concat([header, ...images]));
writeFileSync(join(iconDir, "apple-touch-icon.png"), await render("acro-icon.svg", 180, 180));
writeFileSync(join(iconDir, "favicon.svg"), readFileSync(join(svgDir, "acro-mark.svg")));

await browser.close();
console.log(`rendered ${jobs.length} PNGs, acro.icns, favicon.ico, apple-touch-icon.png`);
