# Spam Filter

Two spam classifiers using TF-IDF vectorization and LinearSVC.

## Project Structure

```
sms/            - SMS spam classifier (trained on UCI SMS Spam Collection)
email/          - Email spam classifier (trained on SpamAssassin public corpus)
```

Each folder contains:
- `data_downloader.py` - downloads and extracts the training dataset
- `spam_filter.py` - trains the model, evaluates it, and saves it to disk

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install scikit-learn pandas
```

## Usage

Download data and train (run from each subfolder or project root):

```bash
python3 sms/data_downloader.py
python3 sms/spam_filter.py

python3 email/data_downloader.py
python3 email/spam_filter.py
```

Trained models are saved to `<folder>/model/`.

## Results

| Model | Accuracy | Spam Precision | Spam Recall |
|-------|----------|---------------|-------------|
| SMS   | 99%      | 99%           | 95%         |
| Email | 98%      | 98%           | 88%         |

## Datasets

- SMS: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) (5,572 messages)
- Email: [SpamAssassin Public Corpus](https://spamassassin.apache.org/old/publiccorpus/) (3,223 emails)
