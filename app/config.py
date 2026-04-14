from pathlib import Path


class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent
    MODEL_DIR = BASE_DIR / "models"
    MODEL_PATH = MODEL_DIR / "ridge.pkl"
    SCALER_PATH = MODEL_DIR / "scaler.pkl"
