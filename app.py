from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import joblib
import os

app = FastAPI(
    title="Spam Email Classifier API",
    description="Real-time Spam & Phishing Email Classification using TF-IDF and Logistic Regression",
    version="1.1.0"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

model = None
vectorizer = None

if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")


class EmailRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=20000, description="Email subject or body text")


@app.get("/")
def home():
    return FileResponse(os.path.join(BASE_DIR, "index.html"))


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "model_loaded": model is not None and vectorizer is not None
    }


@app.post("/check")
def check_email(email: EmailRequest):
    if model is None or vectorizer is None:
        raise HTTPException(
            status_code=503,
            detail="Model files not found. Run python train.py first."
        )

    cleaned_text = email.text.strip()
    if not cleaned_text:
        raise HTTPException(status_code=400, detail="Email text cannot be empty.")

    text_vec = vectorizer.transform([cleaned_text])
    prediction = int(model.predict(text_vec)[0])

    confidence = None
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(text_vec)[0]
        confidence = round(float(proba[prediction]) * 100, 2)

    return {
        "spam": bool(prediction == 1),
        "label": "Spam" if prediction == 1 else "Ham (Safe)",
        "confidence": confidence
    }
