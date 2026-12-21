# Bayesian - Email System of Classification (B-ESC)

A small Python project that sorts emails into **spam** and **ham** (not spam) using a Naive Bayes model. It trains on a CSV file of emails and can then classify either plain text or a real `.eml` file from the command line.

## How It Works

1. **Loading the data** – `src/data_loader.py` reads `data/emails.csv`, which has three columns: `subject`, `body` and `label`. The subject and body are joined together into one text string.
2. **Cleaning the text** – `src/preprocess.py` prepares each email before training. It removes HTML tags, replaces URLs, email addresses, currency symbols and numbers with special tokens such as `urltoken` and `moneytoken`, and removes punctuation.
3. **Training** – `src/model.py` builds a pipeline with two steps: a TF-IDF vectoriser (which turns text into numbers, using single words and pairs of words) and a Multinomial Naive Bayes classifier. `src/train.py` splits the data, trains the model, prints the accuracy and other scores, then saves the finished model to `models/naive_bayes.joblib`.
4. **Predicting** – `src/predict.py` loads the saved model and labels new emails, showing the result and how confident the model is.

## Project Structure

```
├── data/emails.csv          # Training data
├── samples/                 # Example .eml files (spam and ham)
├── src/
│   ├── config.py            # Paths and settings in one place
│   ├── data_loader.py       # Reads the CSV file
│   ├── preprocess.py        # Text cleaning
│   ├── model.py             # Builds the pipeline
│   ├── train.py             # Trains and saves the model
│   └── predict.py           # Classifies new emails
├── tests/classify.py        # Tests (pytest)
└── requirements.txt
```

## Getting Started

You will need Python 3.10 or newer.

1. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

2. Train the model:

   ```bash
   python -m src.train
   ```

   This prints the accuracy, a classification report and a confusion matrix, and saves the model.

3. Classify an email:

   ```bash
   # From plain text
   python -m src.predict --text "You have won a free prize, click here!"

   # From an .eml file
   python -m src.predict --file samples/spam.eml

   # Or with no arguments, to type emails one by one
   python -m src.predict
   ```

   The output shows the label and the confidence, for example: `SPAM (98.50%)`.

## Tests

Run the tests with:

```bash
pytest
```

The tests check that the text cleaning works correctly and that both example `.eml` files are classified correctly.

## Settings

All the main settings live in `src/config.py`: where the data and model are stored, the size of the test split, the random seed and the smoothing value (`ALPHA`) for the classifier.
