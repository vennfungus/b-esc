# src.config

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "emails.csv"
MODEL_PATH = BASE_DIR / "models" / "naive_bayes.joblib"
TEST_SIZE = 0.25
RANDOM_STATE = 42
ALPHA = 0.5