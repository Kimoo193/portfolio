#!/usr/bin/env bash
# Deploy the site to Cloudflare Pages (project: kareem-mohamed -> https://kareem-mohamed.pages.dev).
# Usage: tools/deploy.sh   (needs `npx wrangler login` once)
set -euo pipefail
cd "$(dirname "$0")/.."

python3 tools/build_cases.py

out="$(mktemp -d)"
cp -r index.html masna3.html subcover.html clinicqueue.html style.css script.js sitemap.xml robots.txt _headers assets "$out"/

# Cache-bust: point every page at style.css?v=<hash> / script.js?v=<hash>, so a browser
# can never pair new HTML with an old cached stylesheet or script.
css_v=$(sha256sum style.css | cut -c1-10); js_v=$(sha256sum script.js | cut -c1-10)
sed -i "s|href=\"style.css\"|href=\"style.css?v=$css_v\"|; s|src=\"script.js\"|src=\"script.js?v=$js_v\"|" "$out"/*.html

# Run from the output folder so wrangler never picks up another config.
(cd "$out" && npx -y wrangler@latest pages deploy . --project-name kareem-mohamed --branch main --commit-dirty=true)
echo "Deployed from $out"
