import re
import torch
import pandas as pd
from app.aspects import ASPECT_KEYWORDS
from transformers import AutoTokenizer, AutoModelForSequenceClassification


MODEL_PATH = "./my_parsbert_model"

device = torch.device("cpu")

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH).to(device)
model.eval()

label_map = {
    0: "منفی",
    1: "خنثی",
    2: "مثبت"
}


def split_comment(comment: str):
    if pd.isna(comment):
        return []

    comment = str(comment)

    separators = (
        r'[.!؟\n]|'
        r' ولی | اما | با این حال | همچنین | از طرفی | ضمن اینکه '
    )

    parts = re.split(separators, comment)

    return [p.strip() for p in parts if p.strip()]


def detect_aspects(sentence: str):
    found = []

    for aspect, keywords in ASPECT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in sentence:
                found.append(aspect)
                break

    return found


def predict_sentiment(text: str):
    inputs = tokenizer(
        str(text),
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=64
    )

    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)
        pred = torch.argmax(outputs.logits, dim=1).item()

    return label_map[pred]


def analyze_comment(comment: str):

    sentences = split_comment(comment)

    results = []

    for sentence in sentences:

        aspects = detect_aspects(sentence)

        if not aspects:
            continue

        sentiment = predict_sentiment(sentence)

        for aspect in aspects:
            results.append({
                "aspect": aspect,
                "sentence": sentence,
                "sentiment": sentiment
            })

    return results


def analyze_dataframe(df: pd.DataFrame, text_column="متن کامنت"):
    all_results = []

    for _, row in df.iterrows():
        comment = row.get(text_column, "")

        parsed = analyze_comment(comment)

        all_results.append({
            "comment": comment,
            "results": parsed
        })

    return all_results