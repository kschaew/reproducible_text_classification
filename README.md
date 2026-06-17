# Reproducible Text Classification Pipeline

## Overview

This project is a reproducible machine learning pipeline for book genre classification.

It covers the main steps of a practical ML workflow: collecting book data, cleaning and preparing features, training a classification model, saving evaluation results, and serving the trained model through a FastAPI backend and a Streamlit interface.

The project was built to show how a text classification model can be organized as a maintainable and deployable workflow rather than as a one-off notebook experiment.

## Project Objective

The objective of this project is to predict book genres from available book information and make the prediction workflow reproducible from data processing to deployment.

The project focuses on three main goals:

- Build a structured text classification pipeline
- Automate key workflow steps using Makefile commands
- Serve the trained model through an API and a simple web application

## Use Case

Text classification is commonly used in digital platforms to categorize content, support search systems, improve recommendation workflows, and reduce manual labeling work.

In this project, book information is used as the input for genre prediction. The same workflow structure can also be adapted to larger text classification tasks such as product categorization, document classification, customer feedback tagging, or content recommendation.

## Key Features

- Web scraping pipeline for collecting book information
- Data cleaning and feature preparation scripts
- Text classification model for book genre prediction
- Saved evaluation results for reproducible model comparison
- Serialized trained model for deployment
- FastAPI backend for prediction serving
- Streamlit frontend for interactive prediction testing
- Docker support for consistent deployment
- Makefile commands for repeatable execution

## Project Workflow

```text
Book Data Collection
        ↓
Data Cleaning and Feature Engineering
        ↓
Model Training and Evaluation
        ↓
Metrics Logging
        ↓
Model Serialization
        ↓
FastAPI Model Serving
        ↓
Streamlit User Interface
        ↓
Docker-Based Deployment
```

## Repository Structure

```text
.
├── README.md
├── Makefile
├── requirements.txt
├── Dockerfile
├── LICENSE
├── .gitignore
│
├── text_classification/
│   ├── data/
│   ├── deployment/
│   ├── logs/
│   │   └── metrics.csv
│   ├── src/
│   │   ├── fetch_data.py
│   │   ├── scrape_books.py
│   │   ├── clean_books.py
│   │   └── classify.py
│   ├── Makefile
│   ├── README.md
│   └── requirements.txt
│
└── deployment/
    ├── data/
    ├── images/
    │   └── streamlit.png
    ├── logs/
    ├── models/
    │   └── model.pkl
    ├── src/
    │   ├── api.py
    │   └── app.py
    ├── Dockerfile
    ├── README.md
    └── requirements.txt
```

## Main Components

### 1. Text Classification Pipeline

The text classification module handles data collection, data cleaning, feature preparation, model training, and evaluation.

Relevant files:

- `text_classification/src/fetch_data.py`
- `text_classification/src/scrape_books.py`
- `text_classification/src/clean_books.py`
- `text_classification/src/classify.py`
- `text_classification/logs/metrics.csv`

### 2. Model Evaluation

Model performance results are saved in a metrics file so that outputs can be inspected after running the pipeline.

Main output:

- `text_classification/logs/metrics.csv`

This makes the pipeline easier to reproduce because the evaluation result is stored as a project artifact rather than only printed in the terminal.

### 3. Model Deployment

The trained model is saved as a serialized model file and served through a FastAPI backend.

Relevant files:

- `deployment/src/api.py`
- `deployment/models/model.pkl`
- `deployment/Dockerfile`

The API structure makes the model usable outside the training script and separates model serving from model development.

### 4. Streamlit Interface

The Streamlit app provides a simple browser-based interface for testing predictions.

Relevant files:

- `deployment/src/app.py`
- `deployment/images/streamlit.png`

Example interface:

![Streamlit App](deployment/images/streamlit.png)

## How to Run

### 1. Install Dependencies

Install the required packages from the project root:

```bash
pip install -r requirements.txt
```

Alternatively, install dependencies using the Makefile:

```bash
make install
```

### 2. Run the Text Classification Pipeline

Run the data processing and classification pipeline:

```bash
make all
```

Expected output:

```text
text_classification/logs/metrics.csv
```

### 3. Prepare the Model for Deployment

Prepare the trained model for serving:

```bash
make prep
```

Expected model file:

```text
deployment/models/model.pkl
```

### 4. Start the FastAPI Backend

Run the FastAPI model service:

```bash
make run
```

### 5. Start the Streamlit App

Open a new terminal and run:

```bash
make streamlit
```

The Streamlit app will open in the browser and allow users to test the book genre classifier.

## Outputs

| Output | Description |
|---|---|
| `text_classification/logs/metrics.csv` | Saved model evaluation results |
| `deployment/models/model.pkl` | Serialized trained classification model |
| FastAPI backend | API service for model prediction |
| Streamlit app | Interactive interface for prediction testing |
| Dockerfile | Container setup for reproducible deployment |

## Tools and Technologies

- Python
- pandas
- scikit-learn
- BeautifulSoup
- FastAPI
- Streamlit
- Docker
- Makefile
- Git / GitHub

## Technical Skills Demonstrated

This project demonstrates practical skills in:

- Building modular machine learning pipelines
- Automating data processing and model execution
- Scraping and cleaning text-based data
- Training and evaluating a text classification model
- Saving model artifacts for deployment
- Serving ML predictions through an API
- Creating a lightweight web interface for model interaction
- Structuring a project for reproducibility and maintainability
- Using Docker to reduce environment-related issues

## Reproducibility and Deployment Design

The project was structured with reproducibility and deployment in mind:

- Data processing, model training, and deployment logic are separated into different modules.
- Makefile commands reduce the number of manual steps needed to run the workflow.
- Model metrics are saved as output files.
- The trained model is serialized and reused by the deployment layer.
- FastAPI provides a backend prediction service.
- Streamlit provides a simple user-facing interface.
- Docker supports consistent execution across environments.

## Author

Chaewon Kim