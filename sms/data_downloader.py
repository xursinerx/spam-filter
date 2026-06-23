import os
import urllib.request
import zipfile

script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, "data")
os.makedirs(data_dir, exist_ok=True)

url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
zip_path = os.path.join(data_dir, "sms_spam_collection.zip")

if not os.path.exists(zip_path):
    print("Downloading...")
    urllib.request.urlretrieve(url, zip_path)
    print("Done.")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(data_dir)
    print("Extracted.")
