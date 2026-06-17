import os, argparse
from datetime import datetime
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


def ensure_price_numeric(df: pd.DataFrame, price_col="price") -> pd.DataFrame:
    """Ensure df[price_col] is float. Handles '£12.34' style strings too."""
    if df[price_col].dtype == "object":
        df[price_col] = (
            df[price_col].astype(str)
            .str.replace(r"[^\d\.]", "", regex=True)
            .replace("", "0")
            .astype(float)
        )
    return df


def run_genre_with_price(df: pd.DataFrame) -> dict:
    """
    Genre classification + price
    title → TF-IDF, price → StandardScaler, model → LogisticRegression
    """
    df = ensure_price_numeric(df, "price")

    X = df[["title", "price"]]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pre = ColumnTransformer(
        transformers=[
            ("text", TfidfVectorizer(), "title"),
            ("num", StandardScaler(), ["price"]),
        ]
    )
    clf = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000))])

    # --- train ---
    clf.fit(X_train, y_train)

    # --- evaluate ---
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report_txt = classification_report(y_test, y_pred)

    print(f"[genre_with_price] Accuracy: {acc:.3f}\n")
    print("Classification Report:")
    print(report_txt)

    # --- save artifacts ---
    os.makedirs("logs", exist_ok=True)
    rep_path = "logs/classification_report_genre_with_price.txt"
    with open(rep_path, "w", encoding="utf-8") as f:
        f.write(report_txt)

    return {
        "task": "genre_with_price",
        "vec": "tfidf",
        "model": "logreg",
        "use_price": True,
        "threshold": "",
        "accuracy": acc,
        "n_train": len(X_train),
        "n_test": len(X_test),
        "report_file": rep_path,
    }


def run_price_bucket(df: pd.DataFrame, threshold: str | float = "median") -> dict:
    """
    new project: make 'cheap' vs 'expensive' labels and classify using texts.
    """
    df = ensure_price_numeric(df, "price")

    thr = float(df["price"].median()) if threshold == "median" else float(threshold)
    df["price_bucket"] = df["price"].apply(lambda p: "cheap" if p < thr else "expensive")

    X_train, X_test, y_train, y_test = train_test_split(
        df["title"], df["price_bucket"],
        test_size=0.2, random_state=42, stratify=df["price_bucket"]
    )

    vec = TfidfVectorizer()
    Xtr = vec.fit_transform(X_train)
    Xte = vec.transform(X_test)

    clf = LogisticRegression(max_iter=1000)
    clf.fit(Xtr, y_train)

    # --- evaluate ---
    y_pred = clf.predict(Xte)
    acc = accuracy_score(y_test, y_pred)
    report_txt = classification_report(y_test, y_pred)

    print(f"[price_bucket @ thr={thr:.2f}] Accuracy: {acc:.3f}\n")
    print("Classification Report:")
    print(report_txt)

    # --- save artifacts ---
    os.makedirs("logs", exist_ok=True)
    rep_path = "logs/classification_report_price_bucket.txt"
    with open(rep_path, "w", encoding="utf-8") as f:
        f.write(report_txt)

    return {
        "task": "price_bucket",
        "vec": "tfidf",
        "model": "logreg",
        "use_price": False, 
        "threshold": thr,
        "accuracy": acc,
        "n_train": len(X_train),
        "n_test": len(X_test),
        "report_file": rep_path,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/processed/books_clean.csv")
    ap.add_argument("--task", choices=["genre_with_price", "price_bucket"], required=True)
    ap.add_argument("--threshold", default="median", help='price_bucket 기준값 (숫자 또는 "median")')
    args = ap.parse_args()

    df = pd.read_csv(args.data)
    print(f"📥 Loaded {len(df)} rows from {args.data}")

    if args.task == "genre_with_price":
        res = run_genre_with_price(df)
    else:
        res = run_price_bucket(df, threshold=args.threshold)

    # --- save metrics: append to logs/metrics.csv ---
    os.makedirs("logs", exist_ok=True)
    res["ts"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    logf = "logs/metrics.csv"
    pd.DataFrame([res]).to_csv(
        logf, mode="a", index=False, header=not os.path.exists(logf)
    )
    print(f"📝 Metrics appended to {logf}")
    print(f"🧾 Classification report saved to {res['report_file']}")


if __name__ == "__main__":
    main()
