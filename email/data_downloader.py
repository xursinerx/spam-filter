import os
import urllib.request
import tarfile

script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, "data")
os.makedirs(data_dir, exist_ok=True)

def extract_data(link, name):
    url = link
    tar_path = os.path.join(data_dir, name)

    if not os.path.exists(tar_path):
        print("Downloading...")
        urllib.request.urlretrieve(url, tar_path)
        print("Done.")
        with tarfile.open(tar_path, "r:bz2") as tar:
            tar.extractall(data_dir)
        print("Extracted.")

extract_data("https://spamassassin.apache.org/old/publiccorpus/20030228_easy_ham.tar.bz2", "easy_ham.tar")
extract_data("https://spamassassin.apache.org/old/publiccorpus/20030228_hard_ham.tar.bz2", "hard_ham.tar")
extract_data("https://spamassassin.apache.org/old/publiccorpus/20030228_spam.tar.bz2", "spam.tar")