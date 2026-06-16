#!/usr/bin/env python3
"""
Offline tests for the portfolio demo parsers.

Demo scrapers hit live sandboxes when run, but their PARSING logic is pure and
testable against HTML fixtures — no network. Modules are loaded by path (each demo
file is named scraper.py) to avoid import-name clashes.

    python3 -m unittest discover -s tests -v
"""
import csv
import importlib.util
import os
import tempfile
import unittest

from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


d1 = load("demo1_ecommerce/scraper.py", "demo1_scraper")

PRODUCT_CARD = """
<article class="product_pod">
  <h3><a href="../../../the-test-book_42/index.html" title="The Test Book: A Story">The Test...</a></h3>
  <p class="star-rating Four"></p>
  <p class="price_color">£42.50</p>
  <p class="instock availability"> In stock </p>
</article>
"""
OUT_OF_STOCK = PRODUCT_CARD.replace("In stock", "Out of stock")


class TestDemo1ParseCard(unittest.TestCase):
    def card(self, html=PRODUCT_CARD):
        return BeautifulSoup(html, "html.parser").select_one("article.product_pod")

    def test_title_from_attribute(self):
        self.assertEqual(d1.parse_product_card(self.card())["title"], "The Test Book: A Story")

    def test_price_parsed_as_float(self):
        p = d1.parse_product_card(self.card())
        self.assertEqual(p["price_gbp"], 42.5)
        self.assertIsInstance(p["price_gbp"], float)

    def test_rating_word_to_int(self):
        self.assertEqual(d1.parse_product_card(self.card())["rating"], 4)

    def test_in_stock_true(self):
        self.assertTrue(d1.parse_product_card(self.card())["in_stock"])

    def test_out_of_stock_false(self):
        self.assertFalse(d1.parse_product_card(self.card(OUT_OF_STOCK))["in_stock"])

    def test_detail_url_built(self):
        url = d1.parse_product_card(self.card())["detail_url"]
        self.assertTrue(url.startswith(d1.CATALOGUE))
        self.assertIn("the-test-book_42", url)
        self.assertNotIn("../../../", url)


class TestDemo1Export(unittest.TestCase):
    def test_csv_json_roundtrip(self):
        tmp = tempfile.mkdtemp()
        rows = [{"title": "A", "category": "Fiction", "price_gbp": 9.99, "rating": 5,
                 "in_stock": True, "stock_count": 3, "upc": "x", "detail_url": "u"}]
        cwd = os.getcwd()
        try:
            os.chdir(tmp)
            d1.export(rows, "t")
            with open("t.csv", encoding="utf-8") as f:
                got = list(csv.DictReader(f))
            self.assertEqual(got[0]["title"], "A")
            self.assertEqual(got[0]["rating"], "5")
        finally:
            os.chdir(cwd)


if __name__ == "__main__":
    unittest.main(verbosity=2)
