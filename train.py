"""
Train or retrain the Spam Email Classifier from spam_dataset.csv
and export model.pkl and vectorizer.pkl.
"""

import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "spam_dataset.csv")


def main():
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(f"Dataset not found at {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)
    if {"v1", "v2"}.issubset(df.columns):
        df = df[["v1", "v2"]].rename(columns={"v1": "label", "v2": "text"})
    elif {"label", "text"}.issubset(df.columns):
        df = df[["label", "text"]]
    else:
        raise ValueError("CSV must contain ('label', 'text') or ('v1', 'v2') columns.")

    df["target"] = df["label"].astype(str).str.lower().map({"spam": 1, "ham": 0, "1": 1, "0": 0})
    df = df.dropna(subset=["target", "text"])

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["target"], test_size=0.2, random_state=42, stratify=df["target"]
    )

    vectorizer = TfidfVectorizer(
        stop_words="english",
        lowercase=True,
        ngram_range=(1, 2),
        max_features=5000
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    model = LogisticRegression(max_iter=1000, C=2.0)
    model.fit(X_train_vec, y_train)

    preds = model.predict(X_test_vec)
    print(f"[+] Validation Accuracy: {accuracy_score(y_test, preds):.2%}")
    print(classification_report(y_test, preds, zero_division=0))

    # Fit on full dataset for final exported model
    X_full_vec = vectorizer.fit_transform(df["text"])
    model.fit(X_full_vec, df["target"])

    joblib.dump(model, os.path.join(BASE_DIR, "model.pkl"))
    joblib.dump(vectorizer, os.path.join(BASE_DIR, "vectorizer.pkl"))
    print("[+] Exported model.pkl and vectorizer.pkl successfully.")


if __name__ == "__main__":
    main()
