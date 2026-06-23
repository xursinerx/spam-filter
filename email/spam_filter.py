import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import classification_report
import email
import os
import joblib

script_dir = os.path.dirname(os.path.abspath(__file__))

def get_email_body(filepath):
    with open(filepath, "r", errors="ignore") as f:
        msg = email.message_from_file(f)
    
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                return part.get_payload(decode=True).decode("utf-8", errors="ignore")
    else:
        return msg.get_payload(decode=True).decode("utf-8", errors="ignore")


def load_emails(folder, label):
    f = os.path.join(script_dir, "data", folder)
    emails = []
    for filename in os.listdir(f):
        filepath = os.path.join(f, filename)
        if os.path.isfile(filepath):
            body = get_email_body(filepath)
            if body:
                emails.append({"label": label, "message": body})
    return emails

all_emails = []
print("Loading data... (this might take a moment depending on the file sizes)")
all_emails += load_emails("easy_ham", "ham")
all_emails += load_emails("hard_ham", "ham")
all_emails += load_emails("spam", "spam")

df = pd.DataFrame(all_emails)

#print(df.head())
#print(df.shape)
#print(df["label"].value_counts())

x_train, x_test, y_train, y_test = train_test_split(
    df["message"], df["label"], test_size=0.2, random_state=42
)
vectorizer = TfidfVectorizer()
x_train_tfidf = vectorizer.fit_transform(x_train)
x_test_tfidf = vectorizer.transform(x_test)

model = LinearSVC()

model.fit(x_train_tfidf, y_train)

y_pred = model.predict(x_test_tfidf)
print(classification_report(y_test, y_pred))

model_dir = os.path.join(script_dir, "model")
os.makedirs(model_dir, exist_ok=True)

joblib.dump(vectorizer, os.path.join(model_dir, "vectorizer.joblib"))
joblib.dump(model, os.path.join(model_dir, "model.joblib"))
print("Model saved.")
