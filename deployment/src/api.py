from fastapi import FastAPI
import joblib

app = FastAPI()

# Load model + vectorizer
model = joblib.load("models/model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

@app.post("/predict")
def predict(data: dict):
    text = data["text"]
    X = vectorizer.transform([text])
    pred = model.predict(X)[0]
    return {"prediction": str(pred)}

@app.get("/health")
def health():
    return {"status": "RMD-OK"}

@app.get("/metrics")
def metrics():
    """Return model evaluation metrics from logs/metrics.csv"""
    try:
        df = pd.read_csv("logs/metrics.csv")
        return df.to_dict(orient="records")
    except FileNotFoundError:
        return {"error": "metrics.csv not found"}
    except Exception as e:
        return {"error": str(e)}

