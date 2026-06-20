import math
from collections import defaultdict


def calculate_aspect_counts(results):

    stats = defaultdict(lambda: {
        "positive_count": 0,
        "neutral_count": 0,
        "negative_count": 0
    })

    for item in results:

        aspect = item["aspect"]
        sentiment = item["sentiment"]

        if sentiment == "مثبت":
            stats[aspect]["positive_count"] += 1

        elif sentiment == "خنثی":
            stats[aspect]["neutral_count"] += 1

        elif sentiment == "منفی":
            stats[aspect]["negative_count"] += 1

    return dict(stats)

def get_aspect_score(stats):

    pos = stats["positive_count"]
    neg = stats["negative_count"]
    neu = stats["neutral_count"]

    total = pos + neg + neu

    if total == 0:
        return 0

    sentiment_score = (pos - neg) / total
    volume_weight = math.log1p(total)

    return sentiment_score * volume_weight

def get_top_strengths(aspect_counts, top_n=3):

    ranked = sorted(
        aspect_counts.items(),
        key=lambda x: get_aspect_score(x[1]),
        reverse=True
    )

    return [a for a, _ in ranked[:top_n]]


def get_top_weaknesses(aspect_counts, top_n=3):

    ranked = sorted(
        aspect_counts.items(),
        key=lambda x: get_aspect_score(x[1]),
        reverse=False
    )

    return [a for a, _ in ranked[:top_n]]

def calculate_aspect_polarity(results):

    counts = calculate_aspect_counts(results)

    polarity = {}

    for aspect, stats in counts.items():

        pos = stats["positive_count"]
        neg = stats["negative_count"]
        total = pos + neg

        if total == 0:
            polarity[aspect] = "خنثی"
            continue

        score = (pos - neg) / total

        if score > 0.2:
            polarity[aspect] = "مثبت"

        elif score < -0.2:
            polarity[aspect] = "منفی"

        else:
            polarity[aspect] = "خنثی"

    return polarity


def calculate_aspect_percentages(aspect_counts):

    percentages = {}

    for aspect, counts in aspect_counts.items():

        total = (
            counts["positive_count"]
            + counts["neutral_count"]
            + counts["negative_count"]
        )

        if total == 0:
            continue

        percentages[aspect] = {
            "positive_percentage":
                round(counts["positive_count"] * 100 / total, 2),

            "neutral_percentage":
                round(counts["neutral_count"] * 100 / total, 2),

            "negative_percentage":
                round(counts["negative_count"] * 100 / total, 2)
        }

    return percentages