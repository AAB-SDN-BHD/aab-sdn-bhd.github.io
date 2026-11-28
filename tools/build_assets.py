"""Build the static assets for the AAB digital card.

Run:  python3 tools/build_assets.py https://<final-url>/
Needs: segno, pillow. Reads src/ (not published), writes the site root.
"""
import base64, io, os, sys
import segno
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
URL = sys.argv[1] if len(sys.argv) > 1 else "https://aab-sdn-bhd.github.io/"

PAPER, INK, SAGE_D, STONE, BRASS = "#F4F2EE", "#1B2A38", "#4E6A5E", "#E9E4DC", "#B08D57"

# Public contact data. Area only for the address (spec 2).
NAME, FIRST, LAST = "Azizi Arshad", "Azizi", "Arshad"
TITLE = "CEO & Managing Director"
ORG = "Azizi Arshad Builders Sdn. Bhd."
TEL = "+60177371849"
EMAIL = "aziziarshadbuilder@gmail.com"
IG = "https://instagram.com/aziziarshadbuilders"


def stone_portrait(width, crop=True):
    """Crop to head-and-shoulders and tint the white backdrop to Stone (multiply)."""
    im = Image.open(os.path.join(SRC, "portrait-original.jpg")).convert("RGB")
    if crop:
        im = im.crop((0, 40, 960, 1100))
    im = ImageChops.multiply(im, Image.new("RGB", im.size, STONE))
    h = round(im.height * width / im.width)
    return im.resize((width, h), Image.LANCZOS)


def save_jpeg(im, path, max_kb):
    for q in range(84, 40, -4):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= max_kb * 1024:
            break
    open(path, "wb").write(buf.getvalue())
    return buf.tell() // 1024, q


def font(name, size, wght):
    f = ImageFont.truetype(os.path.join(SRC, name), size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def spaced(d, x, y, text, f, fill, track, anchor="l"):
    widths = [d.textlength(c, font=f) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    if anchor == "c":
        x -= total / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + track


def mark(d, x, y, w, peak, gap):
    k = w / 206.97
    P = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    back = [(88.5, 0), (177.01, 160.59), (147.01, 160.59), (88.5, 54.44), (30, 160.59), (0, 160.59)]
    front = [(a + 29.96, b) for a, b in back]
    d.polygon(P(back), fill=peak)
    fp = P(front)
    d.line(fp + [fp[0]], fill=gap, width=max(3, int(8 * k)), joint="curve")
    d.polygon(fp, fill=peak)
    d.rectangle([x, y + 171.52 * k, x + 206.97 * k, y + 179.92 * k], fill=BRASS)


# 1) Page photo: full uncropped portrait (2x for a ~340px slot)
kb, q = save_jpeg(stone_portrait(720, crop=False), os.path.join(ROOT, "photo.jpg"), 80)
print(f"photo.jpg {kb} KB q{q}")

# 2) Public vCard (area-only address, small photo)
small = io.BytesIO()
stone_portrait(300).crop((0, 0, 300, 300)).save(small, "JPEG", quality=70)
ph = "PHOTO;ENCODING=b;TYPE=JPEG:" + base64.b64encode(small.getvalue()).decode()
ph = ph[:75] + "".join("\r\n " + ph[i:i + 74] for i in range(75, len(ph), 74))
vcf = "\r\n".join([
    "BEGIN:VCARD", "VERSION:3.0",
    f"N:{LAST};{FIRST};;;", f"FN:{NAME}", f"ORG:{ORG}", f"TITLE:{TITLE}",
    f"TEL;TYPE=CELL:{TEL}", f"EMAIL;TYPE=INTERNET,WORK:{EMAIL}",
    "ADR;TYPE=WORK:;;;Ulu Tiram;Johor;;Malaysia",
    f"URL:{URL}", f"X-SOCIALPROFILE;TYPE=instagram:{IG}",
    f"NOTE:Design & Build for commercial spaces. Latest details, always up to date: {URL}",
    ph, "END:VCARD", ""])
open(os.path.join(ROOT, "azizi-arshad-aab.vcf"), "w", newline="").write(vcf)
print("azizi-arshad-aab.vcf", len(vcf) // 1024, "KB")

# 3) QR to the page URL (back of card + print)
qr = segno.make(URL, error="q")
qr.save(os.path.join(ROOT, "qr.svg"), dark=INK, light=None, border=0, scale=10, xmldecl=False, svgns=True)
svg_path = os.path.join(ROOT, "qr.svg")
s = open(svg_path).read()
w = s.split('width="', 1)[1].split('"', 1)[0]
open(svg_path, "w").write(s.replace(f'width="{w}" height="{w}"', f'viewBox="0 0 {w} {w}"', 1))
qr.save(os.path.join(SRC, "qr-print.png"), dark=INK, light=PAPER, border=4, scale=40)
print("qr.svg ->", URL, "version", qr.version)

# 4) Link preview image 1200x630
og = Image.new("RGB", (1200, 630), INK)
d = ImageDraw.Draw(og)
p = stone_portrait(571)
p = p.crop((50, 0, 520, 630))
og.paste(p, (730, 0))
d.rectangle([724, 0, 729, 630], fill=BRASS)
mark(d, 80, 90, 92, PAPER, INK)
spaced(d, 80, 210, "AZIZI ARSHAD BUILDERS", font("Jost.ttf", 22, 500), PAPER, 7)
d.text((76, 290), NAME, font=font("Cormorant.ttf", 92, 500), fill=PAPER)
spaced(d, 80, 410, "CEO & MANAGING DIRECTOR", font("Jost.ttf", 22, 500), BRASS, 5)
d.text((80, 470), "Design & Build for commercial spaces.", font=font("Jost.ttf", 28, 400), fill=STONE)
spaced(d, 80, 545, "DESIGNED TO PASS. BUILT TO OPEN.", font("Jost.ttf", 18, 500), "#9fb3aa", 5)
kb, q = save_jpeg(og, os.path.join(ROOT, "og.jpg"), 120)
print(f"og.jpg {kb} KB q{q}")

# 5) Favicon (logo R3 on Ink)
fav = Image.new("RGB", (180, 180), INK)
mark(ImageDraw.Draw(fav), 34, 44, 112, PAPER, INK)
fav.save(os.path.join(ROOT, "apple-touch-icon.png"))
fav.resize((32, 32), Image.LANCZOS).save(os.path.join(ROOT, "favicon.png"))
print("favicon ok")
