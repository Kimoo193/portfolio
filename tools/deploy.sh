#!/usr/bin/env bash
# Deploy the site to Cloudflare Pages (project: kareem-mohamed -> https://kareem-mohamed.pages.dev).
# Usage: tools/deploy.sh   (needs `npx wrangler login` once)
set -euo pipefail
cd "$(dirname "$0")/.."

python3 tools/build_cases.py

out="$(mktemp -d)"
cp -r index.html masna3.html subcover.html clinicqueue.html style.css script.js sitemap.xml robots.txt _headers assets "$out"/

# Run from the output folder so wrangler never picks up another config.
(cd "$out" && npx -y wrangler@latest pages deploy . --project-name kareem-mohamed --branch main --commit-dirty=true)
echo "Deployed from $out"
