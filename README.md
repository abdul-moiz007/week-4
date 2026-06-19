# Machine-learning-basics

## **Project Overview**
- **Purpose:**: A small end-to-end demo that scrapes short textual posts (quotes), performs minimal cleaning, and trains a simple text classification model. This repository is educational — it demonstrates scraping, preprocessing, feature extraction, a baseline model, and saving predictions.
- **Scope:**: Not a production-ready sentiment classifier. `model.py` uses synthetic labels for demonstration; replace with real labels for practical tasks.

## **Repository Structure**
- **Files:**
  - [clean.py](clean.py): Cleans raw scraped text and writes `data/clean_posts.csv`.
  - [model.py](model.py): Vectorizes text, trains a `MultinomialNB` classifier, evaluates, and saves `data/predictions.csv`.
  - [scraper.py](scraper.py): Scrapes quotes from https://quotes.toscrape.com and writes `data/posts.csv`.
  - [utils.py](utils.py): Small text-processing helper functions (link/html/emoji removal, normalization, short-text filtering).
- **Data folder:** `data/`
  - [data/posts.csv](data/posts.csv): Raw scraped posts (columns: `Text`, `Page`).
  - [data/clean_posts.csv](data/clean_posts.csv): Cleaned text produced by `clean.py` (columns: `Text`, `Page`).
  - [data/predictions.csv](data/predictions.csv): Output of `model.py` (columns: `post`, `sentiment`, `confidence`).

## **How It Works (High-level flow)**
1. Scrape pages with `scraper.py` → produces `data/posts.csv`.
2. Clean the scraped text with `clean.py` (uses helpers in `utils.py`) → produces `data/clean_posts.csv`.
3. Train & evaluate model with `model.py` → produces `data/predictions.csv` and prints accuracy.

## **Details: Scripts & Key Behavior**
- **scraper.py**: 
  - **Behavior:**: Iterates paginated site `https://quotes.toscrape.com/page/{n}/`, extracts the quote text and page number, deduplicates by text, and saves to `data/posts.csv`.
  - **Notes:**: If requests return non-200 or no quotes, scraping stops. Creates `data/` if missing.
- **clean.py**:
  - **Behavior:**: Loads `data/posts.csv`, applies `remove_emojis` from `utils.py` to the `Text` column, and writes `data/clean_posts.csv`.
  - **Notes:**: Current cleaning is minimal (only `remove_emojis`); expand with `remove_links`, `remove_html`, `normalize_text`, and `remove_short` as needed.
- **utils.py**:
  - **Functions:**
    - **remove_links:**: Removes `http`/`www` links using regex.
    - **remove_html:**: Strips HTML tags.
    - **remove_emojis:**: Attempts to strip non-word characters (`[^
\w\s]`) — note this also removes punctuation.
    - **normalize_text:**: Lowercases text.
    - **remove_short:**: Drops texts with <=3 words (returns None).
  - **Caveat:**: `remove_emojis` uses a simple regex that may be aggressive; consider using the `emoji` package for robust emoji removal.
- **model.py**:
  - **Pipeline:**
    - Loads `data/clean_posts.csv` into a DataFrame.
    - Creates synthetic labels: alternates `positive`/`negative` by index (for demonstration).
    - Splits data with `train_test_split(test_size=0.2)`.
    - Vectorizes text with `CountVectorizer()`.
    - Trains `MultinomialNB()` on the vectorized training set.
    - Predicts on test set and computes accuracy via `accuracy_score`.
    - Saves predictions and per-sample `confidence` (max `predict_proba`) to `data/predictions.csv`.
  - **Key limitations:**
    - Labels are synthetic (not true sentiment labels).
    - No persistence of the trained vectorizer/model (no `pickle`/`joblib`).
    - No cross-validation or hyperparameter tuning.

## **Usage (run order & commands)**
- Create a Python virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # PowerShell
```

- Install minimal dependencies:

```powershell
pip install pandas scikit-learn requests beautifulsoup4
```

- Run the pipeline step-by-step:
  - **Scrape:**

```powershell
python scraper.py
```

  - **Clean scraped data:**

```powershell
python clean.py
```

  - **Train & predict:**

```powershell
python model.py
```

- After `model.py` finishes, predictions are saved to `data/predictions.csv`.

## **Data: format & meaning**
- **data/posts.csv**: Columns:
  - **Text:**: The original scraped quote text (may contain punctuation, quotes, non-ASCII chars).
  - **Page:**: Integer page number where the quote was found.
- **data/clean_posts.csv**: Same columns, but `Text` has been processed by `clean.py` (currently stripped of punctuation by `remove_emojis`).
- **data/predictions.csv**: Columns:
  - **post:**: The original test post text.
  - **sentiment:**: Predicted label from the demo model (in this repo, synthetic `positive`/`negative`).
  - **confidence:**: The classifier's maximum predicted probability for the chosen label.

## **Expected Output & Example**
- Running `python model.py` prints a line like `Model Accuracy: 0.5` (value varies because labels are synthetic and train/test split is random).
- `data/predictions.csv` will be created/overwritten with prediction rows.

## **Recommendations & Next Steps (to make this useful)**
- Replace synthetic labels with a labeled dataset for real classification.
- Improve preprocessing pipeline in `clean.py` (use `remove_links`, `remove_html`, `normalize_text`, remove stopwords, stemming/lemmatization).
- Use `TfidfVectorizer` or word embeddings (Word2Vec, FastText) for stronger features.
- Persist trained artifacts with `joblib` or `pickle` so you can load models without retraining.
- Add proper evaluation (precision/recall/F1, cross-validation) and hyperparameter search.
- Add command-line arguments to scripts (e.g., `--output`, `--pages`, `--model-out`).

## **Troubleshooting**
- **Requests/Network errors when scraping:**: Ensure internet access and that `https://quotes.toscrape.com` is reachable.
- **File not found / permission errors:**: Ensure you run commands from the repository root and have write permissions for the `data/` folder.
- **Encoding issues when loading CSVs:**: Open files with `encoding='utf-8'` if necessary.
- **Model accuracy is low:**: This is expected: labels are synthetic. Provide labeled data and improve preprocessing/features.

## **Minimal requirements**
- **Python:**: 3.8+
- **Python packages:**: `pandas`, `scikit-learn`, `requests`, `beautifulsoup4`

## **Contributing**
- **How to help:**: Open issues for feature requests or bugs. Create PRs for improved preprocessing, real labeling, model persistence, and tests.

## **License**
- This demo has no license file by default. Add a license (e.g., MIT) if you intend to reuse or publish.

---

If you want, I can also:
- Create a `requirements.txt` with the exact dependencies.
- Add model persistence (`joblib`) to `model.py`.
- Replace synthetic labeling with a small labeling helper script.

