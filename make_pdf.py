#!/usr/bin/env python3
"""Build a one-file PDF portfolio sample (cover + the 3 demo previews) for the
Fiverr gig gallery's PDF slot. Pure PIL — no external PDF deps."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIAL_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
ARIAL_BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
BG = (13, 20, 38)
ACCENT = (29, 233, 182)
WHITE = (236, 242, 248)
MUTED = (150, 170, 190)


def font(p, s):
    return ImageFont.truetype(p, s)


def cover():
    W, H = 1280, 905
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.text((70, 90), "WEB SCRAPING", font=font(ARIAL_BLACK, 78), fill=WHITE)
    d.text((70, 178), "& PYTHON AUTOMATION", font=font(ARIAL_BLACK, 64), fill=ACCENT)
    d.text((72, 270), "Portfolio sample — real, runnable scrapers", font=font(ARIAL, 30), fill=MUTED)

    bullets = [
        "Extract products, prices, listings, contacts, reviews & tables",
        "Pagination, multi-page crawls & link-following",
        "Dynamic JavaScript sites (Selenium / headless Chrome)",
        "Clean output: CSV, JSON or Excel — ready to use",
        "Well-structured Python you can keep and re-run",
    ]
    y = 380
    for b in bullets:
        d.ellipse([74, y + 9, 90, y + 25], fill=ACCENT)
        d.text((110, y), b, font=font(ARIAL, 30), fill=WHITE)
        y += 62

    d.text((70, 760), "Live code & demos:", font=font(ARIAL_BOLD, 26), fill=MUTED)
    d.text((70, 798), "github.com/toxa3500/web-scraping-portfolio", font=font(ARIAL_BOLD, 30), fill=ACCENT)
    d.text((70, 845), "Hire me on Fiverr:  anton_zieilish", font=font(ARIAL_BOLD, 28), fill=WHITE)
    return im


def load(p):
    return Image.open(p).convert("RGB")


def main():
    pages = [
        cover(),
        load(os.path.join(HERE, "demo1_ecommerce", "preview.png")),
        load(os.path.join(HERE, "demo2_quotes", "preview.png")),
        load(os.path.join(HERE, "demo3_dynamic_js", "preview.png")),
    ]
    out = os.path.join(HERE, "portfolio_sample.pdf")
    pages[0].save(out, save_all=True, append_images=pages[1:], resolution=150)
    print("wrote", out, f"({len(pages)} pages)")


if __name__ == "__main__":
    main()
