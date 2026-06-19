import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

BASE_URL = "https://quotes.toscrape.com/page/{}/"

def scrape():
    all_data = []
    seen = set()

    page = 1

    while True:
        url = BASE_URL.format(page)
        print(f"Scraping page {page}...")

        res = requests.get(url)
        if res.status_code != 200:
            break

        soup = BeautifulSoup(res.text, "html.parser")
        quotes = soup.find_all("div", class_="quote")

        if not quotes:
            break

        for q in quotes:
            text = q.find("span", class_="text").get_text(strip=True)

            # remove duplicates
            if text in seen:
                continue
            seen.add(text)

            all_data.append({
                "Text": text,
                "Page": page
            })

        page += 1

    # create data folder if not exists
    os.makedirs("data", exist_ok=True)

    df = pd.DataFrame(all_data)
    df.to_csv("data/posts.csv", index=False)

    print("Scraping completed. Data saved to data/posts.csv")


if __name__ == "__main__":
    scrape()