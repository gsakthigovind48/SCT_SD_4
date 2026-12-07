
import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("article", class_="product_pod")

data = []

for product in products:
    name = product.h3.a["title"]
    price = product.find("p", class_="price_color").text
    rating = product.find("p", class_="star-rating")["class"][1]

    data.append([name, price, rating])

with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Product Name", "Price", "Rating"])
    writer.writerows(data)

print("Product information extracted successfully!")
print("Total products:", len(data))
print("Data saved in products.csv")
