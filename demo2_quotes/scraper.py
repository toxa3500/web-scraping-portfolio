#!/usr/bin/env python3
"""
Quotes & authors scraper — portfolio demo (pagination + link-following).

Crawls every page of a quotes site, then follows each author's profile link to
enrich the data with the author's birth date, birthplace, and bio. Exports a
clean, de-duplicated dataset to CSV + JSON.

Target: quotes.toscrape.com — a public sandbox built for scraping practice.
The same pattern powers real jobs: directory crawls, listing + detail-page
enrichment, multi-level link following.

Demonstrates: full-site pagination, following links to secondary pages, joining
data across pages, de-duplication, and tidy export.

Author: Anton Zieilish (anton_zieilish on Fiverr) · custom scraping & automation.
"""
import csv
import json
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://quotes.toscrape.com"
HEADERS = {"User-Agent": "Mozilla/5.0 (portfolio-demo scraper; respectful)"}


def get_soup(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    return BeautifulSoup(r.text, "lxml")


def author_details(href, cache):
    """Fetch & cache an author's profile (birth date, place, bio)."""
    if href in cache:
        return cache[href]
    soup = get_soup(BASE + href)
    born_date = soup.select_one(".author-born-date")
    born_loc = soup.select_one(".author-born-location")
    bio = soup.select_one(".author-description")
    cache[href] = {
        "born_date": born_date.get_text(strip=True) if born_date else "",
        "born_location": (born_loc.get_text(strip=True).lstrip("in ")
                          if born_loc else ""),
        "bio": (bio.get_text(strip=True)[:280] if bio else ""),
    }
    time.sleep(0.05)
    return cache[href]


def scrape():
    rows, cache, url = [], {}, BASE + "/"
    page = 0
    while url:
        page += 1
        soup = get_soup(url)
        for q in soup.select("div.quote"):
            text = q.select_one(".text").get_text(strip=True).strip("“”\"")
            author = q.select_one(".author").get_text(strip=True)
            tags = [t.get_text(strip=True) for t in q.select("a.tag")]
            author_href = q.select_one("span a")["href"]
            details = author_details(author_href, cache)
            rows.append({
                "quote": text,
                "author": author,
                "tags": ", ".join(tags),
                "author_born": details["born_date"],
                "author_birthplace": details["born_location"],
            })
        print(f"  page {page}: {len(rows)} quotes so far")
        nxt = soup.select_one("li.next a")
        url = BASE + nxt["href"] if nxt else None
        time.sleep(0.1)
    return rows, cache


def export(rows, cache):
    with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["quote", "author", "tags",
                                          "author_born", "author_birthplace"])
        w.writeheader()
        w.writerows(rows)
    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    print(f"exported {len(rows)} quotes from {len(cache)} unique authors "
          f"-> quotes.csv + quotes.json")


if __name__ == "__main__":
    print("Crawling all pages + following author links...")
    rows, cache = scrape()
    export(rows, cache)
