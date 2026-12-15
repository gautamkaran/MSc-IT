import nltk
import re
from nltk.tokenize import wordpunct_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.sentiment import SentimentIntensityAnalyzer

# Download required data
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("vader_lexicon", quiet=True)

# Sample reviews
reviews = [
    "I love this product! It is amazing.",
    "This product is terrible and bad.",
    "The product is okay.",
    "Excellent quality and great service!",
    "I hate this product.",
]

# Initialize tools
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()
sia = SentimentIntensityAnalyzer()

# Sentiment Analysis
for review in reviews:
    clean = re.sub(r"[^a-zA-Z\s]", "", review.lower())
    tokens = wordpunct_tokenize(clean)

    words = [lemmatizer.lemmatize(word) for word in tokens if word not in stop_words]

    score = sia.polarity_scores(review)["compound"]

    if score >= 0.05:
        sentiment = "Positive"
    elif score <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    print("Review:", review)
    print("Cleaned Text:", " ".join(words))
    print("Sentiment:", sentiment)
    print("-------------------------------")
