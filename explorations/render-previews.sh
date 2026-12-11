#!/bin/sh
# Regenerates every logo SVG and its PNG preview (macOS: Quick Look renders, sips crops).
# Usage: sh render-previews.sh   (from logos/)
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
square() { qlmanage -t -s "$2" -o "$TMP" "$1" >/dev/null 2>&1; mv -f "$TMP/$(basename "$1").png" "$3"; }
wide() { python3 -I wrap-wide.py "$1" "$TMP/w.svg"; square "$TMP/w.svg" 1200 "$TMP/w.png"; sips -c 400 1200 "$TMP/w.png" --out "$2" >/dev/null; }
render_dir() { # svg folder, preview folder
  mkdir -p "$2"
  for f in "$1"/*.svg; do
    b=$(basename "$f" .svg)
    case $b in *lockup*|*wordmark*) wide "$f" "$2/$b.png" ;; overview) square "$f" 1370 "$2/$b.png" ;;
      *sheet) square "$f" "$(sed -n 's/.*viewBox="0 0 \([0-9]*\) .*/\1/p' "$f" | head -1)" "$2/$b.png" ;;
      sizes) square "$f" 710 "$2/$b.png" ;; *) square "$f" 512 "$2/$b.png" ;; esac
  done
}
python3 -I generate.py . >/dev/null
(cd finalists && python3 -I generate.py)
(cd schemes && python3 -I generate.py >/dev/null)
render_dir . previews
render_dir finalists finalists/previews
render_dir schemes schemes/previews
for d in schemes/*/; do n=$(basename "$d"); [ "$n" = previews ] || render_dir "schemes/$n" "schemes/previews/$n"; done
rm -rf "$TMP"
