#!/usr/bin/env python3
"""
E-commerce product scraper — portfolio demo.

Extracts the full product catalog (title, price, rating, availability, category)
from a paginated online store and exports clean CSV + JSON, ready for analysis.

Target: books.toscrape.com — a public sandbox built specifically for web-scraping
practice (no terms-of-service or ethical concerns). The same code pattern applies
to real product catalogs: e-commerce sites, marketplaces, price-comparison feeds.

Demonstrates: pagination handling, structured field extraction, rating parsing,
price/stock normalization, polite rate-limiting, and clean multi-format export.

Author: Anton Zieilish (anton_zieilish on Fiverr) · custom scraping & automation.
"""
import csv
import json
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/"
CATALOGUE = BASE + "catalogue/"
HEADERS = {"User-Agent": "Mozilla/5.0 (portfolio-demo scraper; respectful)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    r.encoding = "utf-8"
    return BeautifulSoup(r.text, "lxml")


def parse_product_card(card):
    """Extract one product's fields from a catalogue listing card."""
    title = card.h3.a["title"].strip()
    price = card.select_one(".price_color").get_text(strip=True).lstrip("£")
    in_stock = "In stock" in card.select_one(".availability").get_text()
    rating_word = card.select_one(".star-rating")["class"][1]
    detail_href = card.h3.a["href"].replace("../../../", "")
    return {
        "title": title,
        "price_gbp": float(price),
        "rating": RATING_MAP.get(rating_word, 0),
        "in_stock": in_stock,
        "detail_url": CATALOGUE + detail_href,
    }


def enrich_from_detail(product):
    """Open the product page to pull category + UPC + stock count (deeper fields)."""
    soup = get_soup(product["detail_url"])
    crumbs = soup.select("ul.breadcrumb li a")
    product["category"] = crumbs[-1].get_text(strip=True) if len(crumbs) >= 3 else ""
    table = {row.th.get_text(strip=True): row.td.get_text(strip=True)
             for row in soup.select("table.table-striped tr")}
    product["upc"] = table.get("UPC", "")
    avail = table.get("Availability", "")
    digits = "".join(c for c in avail if c.isdigit())
    product["stock_count"] = int(digits) if digits else 0
    return product


def scrape(max_pages=None, enrich=True):
    products, page = [], 1
    while True:
        url = CATALOGUE + f"page-{page}.html"
        try:
            soup = get_soup(url)
        except requests.HTTPError:
            break  # past the last page
        cards = soup.select("article.product_pod")
        if not cards:
            break
        for card in cards:
            p = parse_product_card(card)
            if enrich:
                enrich_from_detail(p)
                time.sleep(0.05)  # polite pacing
            products.append(p)
        print(f"  page {page}: +{len(cards)} products (total {len(products)})")
        page += 1
        if max_pages and page > max_pages:
            break
        time.sleep(0.1)
    return products


def export(products, stem="books"):
    fields = ["title", "category", "price_gbp", "rating", "in_stock",
              "stock_count", "upc", "detail_url"]
    with open(f"{stem}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(products)
    with open(f"{stem}.json", "w", encoding="utf-8") as f:
        json.dump(products, f, ensure_ascii=False, indent=2)
    print(f"exported {len(products)} rows -> {stem}.csv + {stem}.json")


if __name__ == "__main__":
    import sys
    pages = int(sys.argv[1]) if len(sys.argv) > 1 else None
    print(f"Scraping catalogue ({'all pages' if not pages else f'{pages} pages'})...")
    data = scrape(max_pages=pages)
    export(data)
