#!/usr/bin/env bash
# Copies template code from $1 into this store. Never touches products, pages, pictures or existing settings.
set -euo pipefail
new="$1"; test -f "$new/package.json"; test -d "$new/src/components"
for p in src/components src/layouts src/lib src/pages src/themes src/styles.css src/content.config.ts scripts package.json package-lock.json astro.config.mjs tsconfig.json .node-version .pages.yml public/_headers STUDENT-SETUP.md README.md; do
  [ -e "$new/$p" ] || continue; rm -rf "$p"; mkdir -p "$(dirname "$p")"; cp -R "$new/$p" "$p"
done
for f in "$new"/src/content/*.json; do [ -e "src/content/${f##*/}" ] || cp "$f" src/content/; done
