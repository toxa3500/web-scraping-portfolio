# Demo 1 — E-commerce Product Scraper

Extracts a full product catalog with **pagination** and **detail-page enrichment**,
then exports clean CSV + JSON.

![Sample of extracted product data](preview.png)

### Fields extracted
`title` · `category` · `price` · `rating` (1–5) · `in_stock` · `stock_count` · `upc` · `detail_url`

### How it works
1. Walks the catalogue page by page until there are no more pages.
2. For each product, parses the listing card (title, price, rating, availability).
3. Opens each product's detail page to enrich with **category, UPC, and exact stock count**.
4. Exports to `books.csv` and `books.json`.

### Run it
```bash
pip install requests beautifulsoup4 lxml
python3 scraper.py        # whole catalog
python3 scraper.py 5      # first 5 pages
```

### Sample output (`books.csv`)
```
title,category,price_gbp,rating,in_stock,stock_count,upc,detail_url
A Light in the Attic,Poetry,51.77,3,True,22,a897fe39b1053632,...
Tipping the Velvet,Historical Fiction,53.74,1,True,20,90fa61229261140a,...
```

*Target: `books.toscrape.com` — a public scraping-practice sandbox. The same
pattern applies to real e-commerce sites, marketplaces, and price feeds.*
