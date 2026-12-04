import base64
import os
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

DASHBOARD_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = DASHBOARD_DIR.parent


def find_asset_path(filename: str) -> str | None:
    """Resolve an asset file path across common dashboard and root locations."""
    candidates = [
        DASHBOARD_DIR / filename,
        Path(filename),
        Path("Dashboard") / filename,
        Path("..") / "Dashboard" / filename,
    ]
    return next((str(p) for p in candidates if p.exists()), None)


def get_image_base64(path: str | None) -> str:
    """Load a local image file and return its Base64-encoded string."""
    if path and os.path.exists(path):
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    return ""


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load processed sentiment review dataset."""
    candidates = [
        PROJECT_ROOT / "data" / "processed" / "final_dashboard_data.csv",
        Path("..") / "data" / "processed" / "final_dashboard_data.csv",
        Path("data") / "processed" / "final_dashboard_data.csv",
        Path("final_dashboard_data.csv"),
    ]
    for path in candidates:
        if path.exists():
            df = pd.read_csv(path)
            df["review_date"] = pd.to_datetime(df["review_date"])
            return df
    raise FileNotFoundError("File 'final_dashboard_data.csv' tidak ditemukan.")


@st.cache_resource
def load_models():
    """Load trained TF-IDF vectorizer and sentiment classification model."""
    vec_candidates = [
        PROJECT_ROOT / "models" / "tfidf_vectorizer.pkl",
        Path("..") / "models" / "tfidf_vectorizer.pkl",
        Path("models") / "tfidf_vectorizer.pkl",
        Path("tfidf_vectorizer.pkl"),
    ]
    model_candidates = [
        PROJECT_ROOT / "models" / "best_sentiment_model.pkl",
        Path("..") / "models" / "best_sentiment_model.pkl",
        Path("models") / "best_sentiment_model.pkl",
        Path("best_sentiment_model.pkl"),
    ]

    vec_path = next((p for p in vec_candidates if p.exists()), None)
    model_path = next((p for p in model_candidates if p.exists()), None)

    if not vec_path or not model_path:
        raise FileNotFoundError(
            "Model atau Vectorizer .pkl tidak ditemukan di folder models/."
        )

    tfidf = joblib.load(vec_path)
    model = joblib.load(model_path)
    return tfidf, model
