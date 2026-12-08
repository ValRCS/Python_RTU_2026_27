"""Viena ārēja mācību kataloga lapa; --offline lieto fiktīvu rezerves HTML."""
import argparse
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from math import isfinite

URL = "https://books.toscrape.com/"
FALLBACK_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Synthetic practice</title></head><body>
<article class="product_pod"><h3><a href="example-a.html" title="Mācību grāmata A">A</a></h3><p class="price_color">£12.50</p></article>
<article class="product_pod"><h3><a href="example-b.html" title="Mācību grāmata B">B</a></h3><p class="price_color">£25.00</p></article>
<article class="product_pod"><h3><a href="example-c.html" title="Mācību grāmata C">C</a></h3><p class="price_color">£37.50</p></article>
</body></html>"""

def extract_books(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for article in soup.select("article.product_pod"):
        link = article.select_one("h3 a[title][href]")
        price_tag = article.select_one(".price_color")
        if link is None or price_tag is None:
            continue
        title = link["title"].strip()
        raw_price = price_tag.get_text(strip=True)
        if not title or not raw_price.startswith("£"):
            continue
        try:
            price = float(raw_price.removeprefix("£"))
        except ValueError:
            continue
        if not isfinite(price) or price < 0:
            continue
        books.append({"title": title, "price_gbp": price,
                      "url": urljoin(base_url, link["href"])})
    return books


def get_books(use_network=True):
    if use_network:
        try:
            response = requests.get(URL, timeout=10)
            print("HTTP:", response.status_code)
            response.raise_for_status()
            books = extract_books(response.content, response.url)
            if books:
                return books, "tiešsaistes dati"
            print("Nav atbilstošu ierakstu; HTML struktūra var būt mainījusies.")
        except requests.RequestException as error:
            print("HTTP kļūda; pieprasījumu neatkārtojam:", error)
    return extract_books(FALLBACK_HTML, "https://example.invalid/"), "fiktīvi rezerves dati"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--offline", action="store_true", help="Izmanto fiktīvos datus")
    use_network = not cli.parse_args().offline
    books, source = get_books(use_network=use_network)
    print("Avots:", source)
    print("Grāmatas:", len(books))
    for book in books[:5]:
        print(book["title"], book["price_gbp"], book["url"])
    if books:
        prices = [book["price_gbp"] for book in books]
        print(f"Min: {min(prices):.2f}; max: {max(prices):.2f}; vidēji: {sum(prices)/len(prices):.2f} GBP")
