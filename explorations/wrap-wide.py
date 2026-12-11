# Wraps a 1200x400 SVG in a square one: Quick Look mis-scales wide SVGs. Used by render-previews.sh.
import sys, re, os
src, dst = sys.argv[1], sys.argv[2]
body = open(src).read()
inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', body, flags=re.S)
open(dst, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><svg x="0" y="400" width="1200" height="400" viewBox="0 0 1200 400">{inner}</svg></svg>')
