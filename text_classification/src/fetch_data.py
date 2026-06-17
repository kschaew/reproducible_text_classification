import requests, time, os

# genres to fetch
genres = {
    "fantasy": "https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html",
    "romance": "https://books.toscrape.com/catalogue/category/books/romance_8/index.html",
    "horror": "https://books.toscrape.com/catalogue/category/books/horror_31/index.html"
}

# ensure folder exists
os.makedirs("data/raw", exist_ok=True)

# download & save each genre
for label, url in genres.items():
    filename = f"data/raw/{label}-{time.strftime('%Y%m%d-%H%M%S')}.html"
    resp = requests.get(url)
    with open(filename, "wb") as f:
        f.write(resp.content)
    print(f"Saved {label} HTML to {filename}")
