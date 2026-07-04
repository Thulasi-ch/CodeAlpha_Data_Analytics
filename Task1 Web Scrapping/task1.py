import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

book_data = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.find("p")["class"][1]

    book_data.append({
        "Title": title,
        "Price": price,
        "Rating": rating
    })

df = pd.DataFrame(book_data)

print(df)

df.to_csv("books_dataset.csv", index=False)

print("\nDataset saved as books_dataset.csv")