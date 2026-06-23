import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
#from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
#from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import joblib
import os

# Replace with the actual name of your complete scraped file
script_dir = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(script_dir, "data", "SMSSpamCollection")

print("Loading CSV... (this might take a moment depending on the file size)")
df = pd.read_csv(filename, sep="\t", header=None, names=["label", "message"])

#print(df.head())
#print(df.shape)
#print(df["label"].value_counts())

x_train, x_test, y_train, y_test = train_test_split(
    df["message"], df["label"], test_size=0.2, random_state=42
)
vectorizer = TfidfVectorizer()
x_train_tfidf = vectorizer.fit_transform(x_train)
x_test_tfidf = vectorizer.transform(x_test)

#model = MultinomialNB()
#model = LogisticRegression()
model = LinearSVC()

model.fit(x_train_tfidf, y_train)

y_pred = model.predict(x_test_tfidf)
print(classification_report(y_test, y_pred))

model_dir = os.path.join(script_dir, "model")
os.makedirs(model_dir, exist_ok=True)

joblib.dump(vectorizer, os.path.join(model_dir, "vectorizer.joblib"))
joblib.dump(model, os.path.join(model_dir, "model.joblib"))
print("Model saved.")
