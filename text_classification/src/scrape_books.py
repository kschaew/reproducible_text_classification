from bs4 import BeautifulSoup
import pandas as pd, os, glob

all_books = []

# go through all downloaded HTML files
for filepath in glob.glob("data/raw/*.html"):
    label = os.path.basename(filepath).split("-")[0]  # we know that filenames start with genre
    
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()
    
    soup = BeautifulSoup(html, "html.parser")
    
    pods = soup.find_all("article", class_="product_pod")
    print(os.path.basename(filepath), "cards:", len(pods))  # 디버그: 보통 20 나와야 정상

    for pod in pods:
        title_el = pod.select_one("h3 a[title]") or pod.select_one("h3 a")
        price_el = (pod.select_one("p.price_color")
                or pod.select_one("div.product_price .price_color")
                or pod.select_one(".price_color"))
        if not title_el or not price_el:
            continue
        title = (title_el.get("title") or title_el.get_text(strip=True)).strip()
        price_text = price_el.get_text(strip=True)
        all_books.append({"title": title, "label": label, "price": price_text})


# save processed dataset
os.makedirs("data/processed", exist_ok=True)
df = pd.DataFrame(all_books)
df.to_csv("data/processed/books.csv", index=False)

print(f"Saved {len(df)} books into data/processed/books.csv")

