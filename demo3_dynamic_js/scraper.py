#!/usr/bin/env python3
"""
Dynamic / JavaScript-rendered scraper — portfolio demo (Selenium + headless Chrome).

Some sites render their content with JavaScript: the raw HTML is nearly empty, so
plain requests + BeautifulSoup return nothing. This demo drives a real headless
Chrome browser, waits for the content to render, then extracts it — across pages.

Target: quotes.toscrape.com/js — a public sandbox whose quotes are injected by
JavaScript (verified: the raw HTML contains 0 quotes). The same approach handles
React/Vue/Angular sites, infinite scroll, lazy-loaded data, and login-gated flows.

Demonstrates: headless browser automation, explicit waits for dynamic content,
pagination by clicking through, and clean CSV/JSON export.

Author: Anton Zieilish (anton_zieilish on Fiverr) · custom scraping & automation.
"""
import csv
import json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

START = "https://quotes.toscrape.com/js/"


def make_driver():
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1280,1024")
    opts.add_argument("user-agent=Mozilla/5.0 (portfolio-demo; respectful)")
    return webdriver.Chrome(options=opts)  # Selenium Manager auto-resolves the driver


def scrape():
    driver = make_driver()
    wait = WebDriverWait(driver, 15)
    rows, page = [], 0
    try:
        driver.get(START)
        while True:
            page += 1
            # wait until JavaScript has injected the quote elements
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.quote")))
            for q in driver.find_elements(By.CSS_SELECTOR, "div.quote"):
                rows.append({
                    "quote": q.find_element(By.CSS_SELECTOR, ".text").text.strip("“”\""),
                    "author": q.find_element(By.CSS_SELECTOR, ".author").text,
                    "tags": ", ".join(t.text for t in
                                      q.find_elements(By.CSS_SELECTOR, "a.tag")),
                })
            print(f"  page {page}: {len(rows)} quotes (rendered by JS)")
            nxt = driver.find_elements(By.CSS_SELECTOR, "li.next a")
            if not nxt:
                break
            nxt[0].click()
    finally:
        driver.quit()
    return rows


def export(rows):
    with open("quotes_js.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["quote", "author", "tags"])
        w.writeheader()
        w.writerows(rows)
    with open("quotes_js.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    print(f"exported {len(rows)} JS-rendered quotes -> quotes_js.csv + quotes_js.json")


if __name__ == "__main__":
    print("Driving headless Chrome to scrape a JavaScript-rendered site...")
    export(scrape())
