# Web Scraping & Python Automation — Portfolio

Real, runnable examples of custom web scrapers I build for clients: clean data
extraction, pagination, link-following, and tidy CSV/JSON export.

👉 **Hire me on Fiverr:** [I will build a custom Python web scraper to extract data from any website](https://www.fiverr.com/anton_zieilish)

## What I do
- Extract products, prices, listings, contacts, reviews and tables from almost any site
- Handle pagination, multi-page crawls, and dynamic JavaScript pages
- Deliver clean output in **CSV, JSON, or Excel** — ready to use
- Well-structured, documented Python you can keep and re-run

## Tech
`Python` · `requests` · `BeautifulSoup` · `lxml` · `Scrapy` · `Selenium` · `Playwright` · `pandas`

## Demos
Each folder is a self-contained, working scraper with sample output you can inspect.

| Demo | What it shows | Output |
|------|---------------|--------|
| [`demo1_ecommerce`](demo1_ecommerce/) | Product catalog: title, price, rating, stock, category — with pagination + detail-page enrichment | [`books.csv`](demo1_ecommerce/books.csv) · [`books.json`](demo1_ecommerce/books.json) |
| [`demo2_quotes`](demo2_quotes/) | Full-site pagination + following links to author pages, joining data across pages | [`quotes.csv`](demo2_quotes/quotes.csv) · [`quotes.json`](demo2_quotes/quotes.json) |
| [`demo3_dynamic_js`](demo3_dynamic_js/) | **Dynamic JavaScript site** via Selenium + headless Chrome — scrapes content `requests` can't see | [`quotes_js.csv`](demo3_dynamic_js/quotes_js.csv) · [`quotes_js.json`](demo3_dynamic_js/quotes_js.json) |
| [`demo4_analysis`](demo4_analysis/) | **Data analysis** with pandas — turns scraped data into insight (category stats, inventory value) + chart | [`analysis.md`](demo4_analysis/analysis.md) |

> All demos run against **public sandboxes built for scraping practice**
> (`books.toscrape.com`, `quotes.toscrape.com`) — no terms-of-service or ethical
> concerns. The same patterns apply directly to real client projects. I only
> scrape publicly available data and respect each site's terms and robots rules.

## Run any demo
```bash
pip install requests beautifulsoup4 lxml
cd demo1_ecommerce && python3 scraper.py
```

---
*Custom scraping or automation need? Send me the site and the fields you want — I'll handle the rest.*
