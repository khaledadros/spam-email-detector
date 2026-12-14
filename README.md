# Spam & Phishing Email Classifier (FastAPI + Machine Learning)

A real-time email classification web application and REST API built with **FastAPI** and **scikit-learn**. It uses TF-IDF vectorization (unigrams & bigrams) and Logistic Regression to classify emails into **Spam / Phishing** or **Legitimate (Ham)** with confidence probabilities.

## Features

- **Pre-trained Artifacts Included**: Ships with ready-to-use `model.pkl`, `vectorizer.pkl`, and `spam_dataset.csv` so the app works immediately out of the box.
- **FastAPI REST Backend**: Provides `/check` for predictions, `/health` for service monitoring, and interactive Swagger API docs at `/docs`.
- **Clean Dark-Mode UI**: Responsive frontend with one-click test presets (Phishing, Prize Scam, Safe Email) and confidence display.
- **Easy Retraining**: Run `python train.py` anytime to retrain on an expanded CSV dataset.

## Project Structure

```text
├── app.py               # FastAPI server & classification endpoint
├── train.py             # Training & evaluation script
├── spam_dataset.csv     # Labeled dataset (spam / ham)
├── model.pkl            # Pre-trained Logistic Regression classifier
├── vectorizer.pkl       # Pre-fitted TF-IDF vectorizer
├── index.html           # Web interface
├── static/
│   ├── style.css        # UI styling
│   └── app.js           # Frontend API logic
├── requirements.txt     # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # Project documentation
```

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd spam-email-detector
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   uvicorn app:app --reload
   ```

4. **Open in your browser**
   - Web Interface: `http://127.0.0.1:8000`
   - Swagger API Docs: `http://127.0.0.1:8000/docs`

## Retraining with a Custom Dataset

Replace or append rows in `spam_dataset.csv` using `label` (`spam` or `ham`) and `text` columns, then run:

```bash
python train.py
```
