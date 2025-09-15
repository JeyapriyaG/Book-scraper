import requests
from bs4 import BeautifulSoup
import csv
import json

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
HEADERS = ["Title", "Price", "Availability", "Rating"]

def get_rating(star_class):
    ratings = {
        "One": "1",
        "Two": "2",
        "Three": "3",
        "Four": "4",
        "Five": "5"
    }
    for key in ratings:
        if key in star_class:
            return ratings[key]
    return "0"

def scrape_books(pages=3):
    all_books = []

    for page in range(1, pages + 1):
        url = BASE_URL.format(page)
        print(f"Scraping: {url}")
        response = requests.get(url)
        soup = BeautifulSoup(response.content, "html.parser")
        articles = soup.find_all("article", class_="product_pod")

        for article in articles:
            title = article.h3.a["title"]
            price = article.find("p", class_="price_color").text.strip()
            availability = article.find("p", class_="instock availability").text.strip()
            rating = get_rating(article.p["class"])

            all_books.append({
                "Title": title,
                "Price": price,
                "Availability": availability,
                "Rating": rating
            })

    return all_books

def save_to_csv(books, filename="books.csv"):
    with open(filename, mode="w", newline='', encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(books)

def save_to_json(books, filename="books.json"):
    with open(filename, mode="w", encoding="utf-8") as file:
        json.dump(books, file, indent=4)

if __name__ == "__main__":
    books_data = scrape_books(pages=3)  # You can increase the number of pages
    save_to_csv(books_data)
    save_to_json(books_data)
    print("Scraping completed. Data saved to books.csv and books.json.")
