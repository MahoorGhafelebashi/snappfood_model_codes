import pandas as pd

from app.scraper import get_restaurant_comments
from app.preprocessing import preprocess_text
from app.sentiment import predict_sentiment
from app.aspect_sentiment import analyze_comment
from app.aspect_summary import (
    calculate_aspect_counts,
    calculate_aspect_percentages,
    get_top_strengths,
    get_top_weaknesses,
    calculate_aspect_polarity
)
from app.top_phrases import extract_top_phrases


def run_pipeline(vendor_code: str):

    df = get_restaurant_comments(vendor_code)

    scraped_count = len(df)

    if df.empty:
        return {
            "restaurant_id": vendor_code,
            "scraping_info": {
                "scraped_comments": 0,
                "analyzed_comments": 0
            },
            "total_reviews": 0,
            "overall_sentiment": {},
            "aspects": {},
            "top_strengths": [],
            "top_weaknesses": [],
            "top_phrases": {}
        }


    df["clean_text"] = df["text"].apply(preprocess_text)


    sentiments = []
    for text in df["clean_text"]:
        if not text.strip():
            continue

        res = predict_sentiment(text)
        sentiments.append(res["label"])

    total = len(sentiments)

    pos = sentiments.count("مثبت")
    neu = sentiments.count("خنثی")
    neg = sentiments.count("منفی")

    aspect_results = []

    for text in df["clean_text"]:
        aspect_results.extend(analyze_comment(text))

    aspect_counts = calculate_aspect_counts(aspect_results)
    aspect_percentages = calculate_aspect_percentages(aspect_counts)
    aspect_polarity = calculate_aspect_polarity(aspect_results)


    top_strengths = get_top_strengths(aspect_counts, top_n=3)
    top_weaknesses = get_top_weaknesses(aspect_counts, top_n=3)

    top_strengths = list(dict.fromkeys(top_strengths))
    top_weaknesses = list(dict.fromkeys(top_weaknesses))


    phrases = extract_top_phrases(aspect_results)


    return {
        "restaurant_id": vendor_code,

        "scraping_info": {
            "scraped_comments": scraped_count,
            "analyzed_comments": total
        },

        "total_reviews": scraped_count,

        "overall_sentiment": {
            "positive_count": pos,
            "neutral_count": neu,
            "negative_count": neg,

            "positive_percentage": round(pos * 100 / total, 2) if total else 0,
            "neutral_percentage": round(neu * 100 / total, 2) if total else 0,
            "negative_percentage": round(neg * 100 / total, 2) if total else 0
        },

        "top_strengths": top_strengths,
        "top_weaknesses": top_weaknesses,

        "aspects": aspect_percentages,
        "aspect_polarity": aspect_polarity,

        "top_phrases": phrases
    }