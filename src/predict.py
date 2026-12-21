# src.predict

import argparse
from email import policy
from email.parser import BytesParser
from pathlib import Path

import joblib

from src.config import MODEL_PATH

def load_model():
    if not MODEL_PATH.exists():
        raise SystemExit("Model not found. Run: python -m src.train")
    return joblib.load(MODEL_PATH)


def read_eml(path: Path) -> str:
    with open(path, "rb") as f:
        message = BytesParser(policy=policy.default).parse(f)
    part = message.get_body(preferencelist=("plain", "html"))
    body = part.get_content() if part else ""
    return f"{message.get('subject', '')} {body}"


def classify(model, text: str) -> tuple[str, float]:
    probabilities = model.predict_proba([text])[0]
    best = probabilities.argmax()
    return str(model.classes_[best]), float(probabilities[best])


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify an email")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--text", help="Email text")
    group.add_argument("--file", type=Path, help="Path to an .eml file")
    args = parser.parse_args()
    model = load_model()

    if args.text or args.file:
        text = args.text or read_eml(args.file)
        label, confidence = classify(model, text)
        print(f"{label.upper()} ({confidence:.2%})")
        return

    print("Type an email (empty line to quit)")
    while text := input("> ").strip():
        label, confidence = classify(model, text)
        print(f"{label.upper()} ({confidence:.2%})")


if __name__ == "__main__":
    main()
