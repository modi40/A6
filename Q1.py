import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download("punkt")
nltk.download("stopwords")

with open("input.txt", "r") as file:
    text = file.read()

words = word_tokenize(text)
stop_words = set(stopwords.words("english"))
result = [word for word in words if word.lower() not in stop_words]
print("Text after removing stop words:")
print(" ".join(result))
