from src.config import BASE_DIR, DATA_PATH
from src.data_loader import load_data
from src.model import build_pipeline
from src.predict import classify, read_eml
from src.preprocess import clean_text


def trained_model():
    return build_pipeline().fit(*load_data(DATA_PATH))


def test_clean_text():
    assert clean_text("<b>Win $5</b> http://x.com") == "win moneytoken numtoken urltoken"


def test_samples():
    model = trained_model()
    for label in ("spam", "ham"):
        assert classify(model, read_eml(BASE_DIR / "samples" / f"{label}.eml"))[0] == label