"""Is this Telegram file a tax paper? Local OCR only; prints TAX_FORM or NOT_TAX, never the text.

Rule (Ralph 2026-12-10, tapped "Yes, save the rule"): tax papers never take the Telegram files route (Kie's public
file host + Drive "Telegram Assets"). Run this on every photo or document Ralph sends the bot BEFORE uploading it
anywhere; on TAX_FORM, follow CLAUDE.md "Tax papers on Telegram" (private tax folder, delete the Telegram message).

  python3 tools/telegram/tax_screen.py FILE      (image or PDF; video/audio print NOT_TAX)
Needs Tesseract: bash /home/user/tax-bot/tools/setup_ocr.sh (or apt-get install tesseract-ocr; pip install pytesseract).
Test: python3 tools/telegram/tax_screen.py --selftest  -> TAX_SCREEN_OK
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

IMG = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp", ".heic"}
# 9-digit IDs (SSN/ITIN/EIN shapes) or words that only tax papers carry
ID_RE = re.compile(r"\b\d{3}[-\s]\d{2}[-\s]\d{4}\b|\b\d{2}-\d{7}\b")
WORDS = re.compile(
    r"(social\s*security|\bssn\b|\btin\b|1099|\bw-?2\b|\b1040\b|\b1098\b|\bk-?1\b|internal\s*revenue|"
    r"taxpayer|withh?eld|wage\s*and\s*tax|benefit\s*statement|tax\s*return|irs\b|department\s+of\s+taxation)", re.I)


def ocr(path: Path) -> str:
    import pytesseract
    from PIL import Image, ImageOps
    imgs = []
    if path.suffix.lower() == ".pdf":
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["pdftoppm", "-r", "150", "-l", "3", "-png", str(path), f"{td}/p"], check=True)
            imgs = [Image.open(p).convert("L") for p in sorted(Path(td).glob("p*.png"))]
            return "\n".join(pytesseract.image_to_string(i) for i in imgs)
    im = ImageOps.exif_transpose(Image.open(path)).convert("L")
    if max(im.size) < 1600:
        k = 1600 / max(im.size)
        im = im.resize((round(im.width * k), round(im.height * k)))
    return pytesseract.image_to_string(im)


def is_tax(path: Path) -> bool:
    ext = path.suffix.lower()
    if ext not in IMG and ext != ".pdf":
        return False
    text = ocr(path)
    hits = len(set(m.group(0).lower() for m in WORDS.finditer(text)))
    return bool(ID_RE.search(text)) or hits >= 2


def selftest():
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
    with tempfile.TemporaryDirectory() as td:
        def page(name, lines):
            im = Image.new("RGB", (1700, 1100), "white")
            d = ImageDraw.Draw(im)
            for i, t in enumerate(lines):
                d.text((80, 80 + i * 90), t, font=f, fill="black")
            p = Path(td) / name
            im.save(p)
            return p
        d9 = "98" + "76" + "54" + "321"  # made-up
        tax = [page("a.png", ["FORM SSA-1099 SOCIAL SECURITY BENEFIT STATEMENT", "Box 3 Benefits paid $24,000.00"]),
               page("b.png", ["Form 1099-R Distributions", f"RECIPIENT'S TIN {d9[:3]}-{d9[3:5]}-{d9[5:]}"]),
               page("c.png", ["Form W-2 Wage and Tax Statement", "Federal income tax withheld 3,100.00"])]
        pdf = Path(td) / "d.pdf"
        Image.open(tax[0]).convert("RGB").save(pdf)
        tax.append(pdf)
        plain = [page("e.png", ["Kids Kitchen Set", "Grace wants this in the bright kitchen", "Order 2 colors"]),
                 page("f.png", ["Grocery list", "milk eggs bread", "call Jean at 3"])]
        bad = [p.name for p in tax if not is_tax(p)] + [p.name for p in plain if is_tax(p)]
        print("wrong:", bad) if bad else print("TAX_SCREEN_OK")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    if sys.argv[1] == "--selftest":
        selftest()
    else:
        print("TAX_FORM" if is_tax(Path(sys.argv[1])) else "NOT_TAX")
