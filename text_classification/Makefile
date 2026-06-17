get-data:
	python3 src/fetch_data.py

scrape:
	python3 src/scrape_books.py

clean:
	python3 src/clean_books.py   # optional cleaning step

train:
	python3 src/classify.py --task genre_with_price

# cheap vs expensive
train-price:
	python3 src/classify.py --task price_bucket --threshold median

all: get-data scrape clean train train-price
