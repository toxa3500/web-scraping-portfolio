# Demo 3 — Dynamic / JavaScript-rendered Scraper (Selenium)

Many modern sites (React/Vue/Angular, infinite scroll, lazy-loaded data) render
their content with **JavaScript** — so the raw HTML is empty and plain
`requests` + `BeautifulSoup` return **nothing**. This demo drives a real
**headless Chrome** browser, waits for the content to render, and extracts it.

![Sample of data scraped from a JS-rendered page](preview.png)

### The point, in one line
```
Raw HTML seen by requests : 0 quotes   ← JavaScript hasn't run
Rendered & scraped by Selenium : 100 quotes ✅
```

### How it works
1. Launches headless Chrome (Selenium Manager auto-resolves the driver).
2. Loads the page and **waits** until JavaScript injects the content (`WebDriverWait`).
3. Extracts each record, then **clicks through pagination** until the last page.
4. Exports to `quotes_js.csv` and `quotes_js.json`.

### Run it
```bash
pip install selenium          # Chrome required; driver auto-resolved
python3 scraper.py
```

### Fields extracted
`quote` · `author` · `tags`

*Target: `quotes.toscrape.com/js` — a public sandbox whose quotes are injected by
JavaScript. The same approach handles dynamic SPAs, infinite scroll, lazy-loaded
data, and content behind interactions.*
