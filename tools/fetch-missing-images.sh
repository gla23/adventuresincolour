#!/usr/bin/env bash
#
# Two images were only captured as blurred low-quality placeholders by the
# original site scrape. This pulls the full-resolution originals straight from
# the Wix CDN, which still serves them.
#
#   ./tools/fetch-missing-images.sh
#
# If the Wix CDN has since stopped serving them, swap in your own photos at
# assets/img/banner.jpg and assets/img/lipstick.jpg and update the references
# in assets/css/style.css (.banner) and index.html.

set -euo pipefail
cd "$(dirname "$0")/.."

fetch() {
  local url="$1" out="$2"
  echo "→ $out"
  if curl -fsSL --max-time 30 "$url" -o "$out"; then
    echo "  ok ($(du -h "$out" | cut -f1))"
  else
    echo "  FAILED — supply this image manually" >&2
  fi
}

# Banner strip background, behind "colourful things coming your way" (2480x2000)
fetch "https://static.wixstatic.com/media/1532cc_5eb0f1ecbda64d33a04aeb56b751d344~mv2.jpg" \
      "assets/img/banner.jpg"

# "Lipstick swatch test" photo used on the home page
fetch "https://static.wixstatic.com/media/1532cc_c0c987139f8f49f081da011c994d3c77~mv2.jpg" \
      "assets/img/lipstick.jpg"

cat <<'EOF'

Done.

The banner picks up assets/img/banner.jpg automatically — the stylesheet
already lists it above the low-res placeholder, so there is nothing to edit.
Hard-refresh to clear the cached background.

assets/img/lipstick.jpg is not placed on any page yet; the home page has a
natural slot for it beside the opening paragraphs if you want it back.

EOF
