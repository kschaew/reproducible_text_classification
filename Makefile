# install required packages (python3)
install: 
	python3 -m pip install requests beautifulsoup4 pandas scikit-learn fastapi uvicorn streamlit pytest


# text classification
get-data:
	cd text_classification/src && python3 fetch_data.py

scrape:
	cd text_classification/src && python3 scrape_books.py

clean:
	cd text_classification/src && python3 clean_books.py   # optional cleaning step

train:
	cd text_classification/src && python3 classify.py --task genre_with_price

train-price:
	cd text_classification/src && python3 classify.py --task price_bucket --threshold median

all: get-data scrape clean train train-price


# deployment
prep:
	cd deployment && python3 src/fetch_data.py
	cd deployment && python3 src/scrape_books.py
	cd deployment && python3 src/clean_books.py
	cd deployment && python3 src/classify.py

run:
	cd deployment && python3 -m uvicorn src.api:app --reload --port 8000

streamlit:
	cd deployment && python3 -m streamlit run src/app.py


# run all at once
everything: get-data scrape clean train train-price prep run streamlit


