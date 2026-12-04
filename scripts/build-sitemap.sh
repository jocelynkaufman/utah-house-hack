#!/bin/bash
# Regenerates sitemap.xml from every index.html in the repo. Runs at Vercel
# build time so adding a new /some-slug/index.html picks it up automatically.
# Excludes pages marked <meta name="robots" content="...noindex..."> so
# unlisted pages (e.g. /thank-you/) stay out.

set -euo pipefail

cd "$(dirname "$0")/.."

BASE_URL="https://utahhousehack.com"
TODAY=$(date -u +%Y-%m-%d)

priority_for() {
  case "$1" in
    "")                                 echo "1.0" ;;
    "what-is-house-hacking-utah")       echo "0.9" ;;
    "afford-your-first-utah-home")      echo "0.9" ;;
    "starter-home-to-dream-home-utah")  echo "0.9" ;;
    "live-in-flip-utah")                echo "0.9" ;;
    "utah-house-hack-calculator")       echo "0.8" ;;
    "utah-house-hacking-realtor-jocelyn-stoddard") echo "0.8" ;;
    "contact")                          echo "0.5" ;;
    privacy-policy|terms-and-conditions) echo "0.2" ;;
    *)                                  echo "0.5" ;;
  esac
}

{
  echo '<?xml version="1.0" encoding="UTF-8"?>'
  echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'

  find . -name 'index.html' \
    -not -path './node_modules/*' \
    -not -path './.vercel/*' \
    -not -path './.git/*' \
    -not -path './scripts/*' \
    | sort | while IFS= read -r file; do

    if grep -qE 'name="robots"[^>]*content="[^"]*noindex' "$file"; then
      continue
    fi

    rel="${file#./}"
    dir="${rel%/index.html}"
    if [ "$dir" = "index.html" ]; then
      path="/"
      prio_key=""
    else
      path="/${dir}/"
      prio_key="$dir"
    fi

    # Prefer git's last-commit date for the file; fall back to today for
    # files not yet tracked.
    lastmod=$(git log -1 --format=%cs -- "$file" 2>/dev/null || true)
    if [ -z "${lastmod:-}" ]; then
      lastmod="$TODAY"
    fi

    priority=$(priority_for "$prio_key")

    echo "  <url><loc>${BASE_URL}${path}</loc><lastmod>${lastmod}</lastmod><priority>${priority}</priority></url>"
  done

  echo '</urlset>'
} > sitemap.xml

echo "sitemap.xml regenerated at $(date -u +%FT%TZ)"
