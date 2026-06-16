# Demo 4 — Data Analysis of Scraped Data (pandas)

Scraping gets you raw data — but clients usually want **insight**. This demo takes
the catalog scraped in [demo 1](../demo1_ecommerce/) and turns it into a summary
with **pandas**: category breakdown, average price & rating per category, inventory
value, rating distribution — plus a clean bar chart.

![Average price by category](preview.png)

### What it computes
- Overview: product count, categories, price range, average rating, total inventory value
- Per-category table: products, average price, average rating
- Rating distribution
- A bar chart (drawn with PIL — no matplotlib dependency)

### Run it
```bash
pip install pandas
python3 analyze.py        # writes analysis.md + preview.png
```

The full generated report lives in [`analysis.md`](analysis.md).

### Note on data honesty
`books.toscrape.com` is a practice sandbox with a few **quirky real category names**
(e.g. *"Add a comment"*, *"Default"*). They appear verbatim because the scraper
reports the data **accurately** — I don't silently rewrite source data. Cleaning or
relabeling is a separate, explicit step I do when a client wants it.

*Pairs with demo 1 — collect, then understand.*
