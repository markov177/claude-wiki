#!/usr/bin/env bash
# Build the wiki as a static site in site/public, with a pinned Quartz.
# Cloudflare runs this too (see wrangler.jsonc). Only wiki/ is published, and wiki/ itself is never changed.
#   site/build.sh           build
#   site/build.sh --serve   build, then preview on http://localhost:8080
set -euo pipefail

QUARTZ_COMMIT=c133b7950103698a4fdeb8262f14642c1523d9da   # v5.6.0
QUARTZ_REPO=https://github.com/jackyzha0/quartz.git

site=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
quartz=$site/.quartz

if [ "$(git -C "$quartz" rev-parse HEAD 2>/dev/null || true)" != "$QUARTZ_COMMIT" ] ||
   [ ! -e "$quartz/.installed" ]; then
    rm -rf "$quartz"
    git init -q "$quartz"
    git -C "$quartz" fetch -q --depth 1 "$QUARTZ_REPO" "$QUARTZ_COMMIT"
    git -C "$quartz" checkout -q FETCH_HEAD
    (cd "$quartz" && npm ci --no-audit --no-fund)
    touch "$quartz/.installed"
fi

# wiki/ becomes the root of the site, so wiki/index.md is the home page. Links and
# Bases filters that start at the vault root lose their "wiki/". file:// links
# only work on this PC, so they become plain text. The ledgers aren't pages.
# The copy is outside the repo because Quartz skips whatever .gitignore lists.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
content=$tmp/content
cp -r "$site/../wiki" "$content"
rm -rf "$content/meta"
find "$content" -name '*.md' -exec sed -i -E \
    -e 's/\[\[wiki\//[[/g' \
    -e 's/\[([^]]*)\]\(<?file:\/\/[^)]*\)/\1/g' {} +
find "$content" -name '*.base' -exec sed -i 's/inFolder("wiki\//inFolder("/g' {} +
# Quartz shows the title itself, so drop a first heading that repeats it.
find "$content" -name '*.md' -print0 | while IFS= read -r -d '' f; do
    awk '/^title: / && !t { t = substr($0, 8); gsub(/^"|"$/, "", t) }
         !done && /^# /   { done = 1; if (substr($0, 3) == t) next }
         { print }' "$f" > "$tmp/page" && cat "$tmp/page" > "$f"
done

cd "$quartz"
npx quartz build -C "$site/quartz.config.yaml" -d "$content" -o "$site/public" "$@"

# Quartz also succeeds when it finds no pages. Don't let an empty site go online.
[ -s "$site/public/index.html" ] || { echo "build.sh: no home page was built" >&2; exit 1; }
