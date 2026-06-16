# Demo 2 — Quotes & Authors (pagination + link-following)

Crawls **every page** of a site, then **follows each author's link** to a second
page to enrich the records — joining data across pages into one clean dataset.

![Sample of extracted quote data](preview.png)

### Fields extracted
`quote` · `author` · `tags` · `author_born` · `author_birthplace`

### How it works
1. Starts at page 1, follows the "Next →" link until the last page.
2. For each quote: extracts the text, author, and tags.
3. Follows the author's profile link to pull **birth date and birthplace**
   (cached, so each author page is fetched only once).
4. Exports to `quotes.csv` and `quotes.json`.

### Run it
```bash
pip install requests beautifulsoup4 lxml
python3 scraper.py
```

### Sample output (`quotes.csv`)
```
quote,author,tags,author_born,author_birthplace
"The world as we have created it is a process of our thinking...",Albert Einstein,"change, deep-thoughts, thinking, world","March 14, 1879","Ulm, Germany"
"It is our choices, Harry, that show what we truly are...",J.K. Rowling,"abilities, choices","July 31, 1965","Yate, ... England, The United Kingdom"
```

*Target: `quotes.toscrape.com` — a public scraping-practice sandbox. The same
pattern powers real directory crawls and listing + detail-page enrichment jobs.*
