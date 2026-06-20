import re


def normalize_fa(text):
    if not isinstance(text, str):
        return ""

    text = text.strip()

    text = text.replace("ي", "ی").replace("ك", "ک")

    text = re.sub(r"http\S+|www\S+", "", text)

    text = re.sub(r"[^\w\s\u0600-\u06FF]", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text


def remove_elongation(text):
    return re.sub(r"(.)\1{2,}", r"\1", text)


def preprocess_text(text):
    text = normalize_fa(text)
    text = remove_elongation(text)
    return text