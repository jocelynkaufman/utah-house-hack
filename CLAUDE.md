# Utah House Hack Website

This repo IS the deployed static site (same pattern as [stoddgroup](https://github.com/jocelynkaufman/stoddgroup) and [utah-investor-hub](https://github.com/jocelynkaufman/utah-investor-hub)). Edits are made directly to the deployed HTML.

Utah House Hack is a content/education site about house hacking in Utah — a top-of-funnel lead-generation channel for Stodd Group real estate.

## Current state

**Pre-launch.** Only a "Coming Soon" landing page is live at the root. The sister-site patterns (Astro + Tailwind v4 compiled bundle at `_astro/_slug_.*.css`, per-route directories with `index.html`, inline `.prose` blocks in blog posts) will be adopted as real content is added.

## Site structure (as it grows)

- Each route will be a directory with `index.html` (e.g., `contact-us/`, blog slugs at the repo root).
- Shared chrome (header + footer) will be duplicated on every page. Bulk edits use:
  ```bash
  grep -rl "Utah House Hack Logo" . --include="*.html" > /tmp/files.txt
  while IFS= read -r f; do perl -i -pe 's|OLD|NEW|g' "$f"; done < /tmp/files.txt
  ```
- Fonts (`dmsans-latin.woff2`, `inter-latin.woff2`) carried over from the sister sites.
- Brand colors match the sister sites: `--brand-dark-green: #395659`, `--brand-green: #99bfbf`, `--brand-light-green: #bad9d9`, `--brand-orange: #E8A87C`, `--brand-dark-orange: #D4896A`.

## Funnel

The site funnels into Stodd Group. Primary CTAs point to `stoddgroup.com` and the Stodd Group booking widget at `go.stoddgroup.com`. Lead-capture forms will use the same HighLevel setup as Utah Investor Hub when real content ships — form IDs to be assigned per campaign.

## Deploy workflow

Iterate locally → push to `staging` → review Vercel preview → merge `staging` to `main` → live at utahhousehack.com.

- Repo: `github.com/jocelynkaufman/utah-house-hack`.
- **Approval gates:** nothing pushed without an explicit OK. Pushing to `staging` needs one approval; merging `staging` into `main` (production) needs a separate approval after the preview is reviewed.
- Same Vercel account that hosts stoddgroup.com and utahinvestorhub.com.
- DNS registrar is Hover; the user handles DNS cutover themselves when the site is ready.
