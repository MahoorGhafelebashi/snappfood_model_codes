import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

BAN_WORDS = {
    "عالی", "خوب", "بد", "خیلی خوب", "خیلی بد", "خوشمزه"
}

PERSIAN_STOPWORDS = {
    "و","در","به","از","که","این","آن","را","برای","با","خیلی",
    "بود","شد","کرد","می","هم","اما","اگر","یا","روی","تا"
}


def normalize_text(text):
    text = str(text)
    text = text.replace("\u200c", " ")
    text = text.replace("ي", "ی").replace("ك", "ک")
    text = re.sub(r"[^\w\sآ-ی]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def is_valid_phrase(p):
    if len(p) < 4:
        return False
    if p in BAN_WORDS:
        return False
    if len(p.split()) < 2:
        return False
    return True


def get_top_phrases(texts, top_n=3):

    texts = [normalize_text(t) for t in texts if str(t).strip()]

    if not texts:
        return []

    vectorizer = TfidfVectorizer(
        stop_words=list(PERSIAN_STOPWORDS),
        ngram_range=(2, 3), 
        max_features=5000
    )

    X = vectorizer.fit_transform(texts)

    terms = np.array(vectorizer.get_feature_names_out())
    scores = np.asarray(X.mean(axis=0)).ravel()

    ranked = sorted(zip(terms, scores), key=lambda x: x[1], reverse=True)

    result = []
    for term, score in ranked:
        if len(result) >= top_n:
            break
        if score > 0 and is_valid_phrase(term):
            result.append(term)

    return result


def extract_top_phrases(sentiment_results, top_n=3):

    positive = [
        x["sentence"]
        for x in sentiment_results
        if x["sentiment"] == "مثبت"
    ]

    negative = [
        x["sentence"]
        for x in sentiment_results
        if x["sentiment"] == "منفی"
    ]

    return {
        "compliments": get_top_phrases(positive, top_n),
        "complaints": get_top_phrases(negative, top_n)
    }