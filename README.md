# AAB digital card

Digital business card for Azizi Arshad, CEO & Managing Director, Azizi Arshad Builders.
Static page served by GitHub Pages. No backend, no cookies, no form.

## Publish any change (design or details)
Edit `tools/index.tpl.html` (never `index.html` directly), then run:
`tools/publish.sh "what changed"`
This renders `index.html`, stamps a new build id into the page, `version.json` and the asset URLs, commits and pushes.

### How old copies stay current
- The page checks `version.json` on every open, on return to a tab, and on back/forward. If a newer build exists it reloads itself once (`?v=<build>`), so phone caches and in-app browsers (WhatsApp, Instagram) cannot keep showing an old design.
- Photo, QR and vCard URLs carry `?v=<build>`, so changed images are fetched fresh.
- A contact already saved in someone's phone (`.vcf`) is a copy and cannot be changed remotely. It carries the card link (`URL` and `NOTE`), so tapping it always opens the latest card. If the phone number or email changes, ask key contacts to save the contact again.

## Update contact details
1. Edit the `CARD` object at the bottom of `index.html`, and the constants at the top of `tools/build_assets.py`.
2. Rebuild assets (needs `segno` and `pillow`, plus the private `src/` folder that is not in this repo):
   `python3 tools/build_assets.py https://<site-url>/`
3. Run `tools/publish.sh "Update contact details"`. Pages redeploys in about a minute.

## Change the site URL
The URL appears in `index.html` (canonical, og:url, og:image, `CARD.url`) and in `qr.svg` / the vCard.
Replace it in `index.html`, then rerun the build script with the new URL.
A new URL means printed QR codes must be reprinted.

## Rollback
Revert the last commit and push, or turn off Pages in the repo settings.
