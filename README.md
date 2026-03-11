# Amazon iPhone Scraper

A Python project to scrape **Apple iPhone product data** from Amazon using **BeautifulSoup**.  
The scraper extracts the following data from Amazon search results for "iPhone":

- Product Name
- Price
- Rating

The scraped data is saved as a CSV file (`iphone_data.csv`).

---

## Features

- Scrapes only **Apple iPhone products** from Amazon search results.
- Extracts **clean price, rating, and product name**.
- Removes **duplicate products** automatically.
- Saves results to **CSV** for easy analysis.
- Works **without using any Amazon API** (pure HTML scraping).

---

## Requirements

- Python 3.x
- Libraries:
  - `requests`
  - `beautifulsoup4`
  - `pandas`

Install dependencies via **uv**:

```bash
uv add requests
uv add beautifulsoup4
uv add pandas