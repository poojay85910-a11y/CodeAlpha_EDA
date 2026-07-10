import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

BASE_URL = "https://books.toscrape.com/"

data = []

headers = {
    "User-Agent": "Mozilla/5.0"
}

for page in range(1, 51):

    if page == 1:
        url = BASE_URL
    else:
        url = f"{BASE_URL}catalogue/page-{page}.html"

    print(f"Scraping Page {page}...")

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Could not open page", page)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        try:

            title = book.h3.a["title"]

            price = book.find("p", class_="price_color").text.strip()

            rating = book.find("p", class_="star-rating")["class"][1]

            availability = book.find(
                "p",
                class_="instock availability"
            ).text.strip()

            relative_url = book.h3.a["href"]

            product_url = urljoin(url, relative_url)

            product_response = requests.get(
                product_url,
                headers=headers
            )

            if product_response.status_code != 200:
                print("Skipping:", title)
                continue

            product_soup = BeautifulSoup(
                product_response.text,
                "html.parser"
            )

            # ------------------------
            # Category
            # ------------------------

            category = "Unknown"

            breadcrumb = product_soup.find(
                "ul",
                class_="breadcrumb"
            )

            if breadcrumb:

                items = breadcrumb.find_all("li")

                if len(items) >= 3:
                    category = items[2].text.strip()

            # ------------------------
            # UPC
            # ------------------------

            upc = "N/A"

            table = product_soup.find("table")

            if table:

                rows = table.find_all("tr")

                for row in rows:

                    heading = row.find("th").text.strip()

                    value = row.find("td").text.strip()

                    if heading == "UPC":
                        upc = value

            # ------------------------
            # Description
            # ------------------------

            description = "No description"

            desc = product_soup.find(
                "div",
                id="product_description"
            )

            if desc:

                p = desc.find_next("p")

                if p:
                    description = p.text.strip()

            data.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
                "Category": category,
                "UPC": upc,
                "Description": description,
                "Product URL": product_url
            })

            print("Saved:", title)

            time.sleep(0.2)

        except Exception as e:

            print("Error:", e)

            continue

df = pd.DataFrame(data)

df.to_csv(
    "books.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n====================================")
print("Scraping Completed Successfully!")
print("Total Books:", len(df))
print("CSV File Saved: books.csv")
print("====================================")