# src.data_loader

import csv
from pathlib import Path

def load_data(path: Path) -> tuple[list[str], list[str]]:
    texts, labels = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            texts.append(f"{row['subject']} {row['body']}")
            labels.append(row["label"].strip().lower())
    return texts, labels