# AAB digital card

Digital business card for Azizi Arshad, CEO & Managing Director, Azizi Arshad Builders.
Static page served by GitHub Pages. No backend, no cookies, no form.

## Update contact details
1. Edit the `CARD` object at the bottom of `index.html`, and the constants at the top of `tools/build_assets.py`.
2. Rebuild assets (needs `segno` and `pillow`, plus the private `src/` folder that is not in this repo):
   `python3 tools/build_assets.py https://<site-url>/`
3. Commit and push. Pages redeploys in about a minute.

## Change the site URL
The URL appears in `index.html` (canonical, og:url, og:image, `CARD.url`) and in `qr.svg` / the vCard.
Replace it in `index.html`, then rerun the build script with the new URL.
A new URL means printed QR codes must be reprinted.

## Rollback
Revert the last commit and push, or turn off Pages in the repo settings.
