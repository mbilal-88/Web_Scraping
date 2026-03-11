import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.amazon.com/s?k=iphone"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

session = requests.Session()

response = session.get(url, headers=headers)

print("Status Code:", response.status_code)

if response.status_code != 200:
    print("Request Failed")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("div", {"data-component-type": "s-search-result"})

data = []

seen = set()

for item in products:

    title_tag = item.find("h2")
    title = title_tag.text.strip() if title_tag else "N/A"

    if "apple iphone" not in title.lower():
        continue

    if title in seen:
        continue
    seen.add(title)

    rating_tag = item.select_one("span.a-icon-alt")
    rating = rating_tag.text if rating_tag else "No Rating"

    price_tag = item.select_one("span.a-offscreen")
    price = price_tag.text if price_tag else "N/A"

    data.append({
        "Product Name": title,
        "Price": price,
        "Rating": rating
    })

df = pd.DataFrame(data)

df.to_csv("iphone_data.csv", index=False)

print("Scraping Complete")
print("Total Products:", len(data))