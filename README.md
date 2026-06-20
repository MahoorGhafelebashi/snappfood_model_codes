# Snappfood Review Intelligence (MaaS) 🍔🚀

An NLP system for analyzing **Snappfood restaurant reviews** and extracting actionable insights using **ParsBERT**.  
The project follows a **Model‑as‑a‑Service (MaaS)** architecture where the trained NLP model is exposed through an API and consumed by a visualization dashboard.

The system automatically processes user reviews, detects sentiment, identifies service aspects (food quality, delivery speed, packaging, etc.), extracts common complaints and compliments.

---

# Features

- **Sentiment Analysis** using a fine‑tuned **ParsBERT** model
- **Aspect Extraction** (food taste, delivery, packaging, price, courier behavior, etc.)
- **Top Complaints & Compliments Detection**
- **TF‑IDF phrase extraction** for key insights
- **Review scraper** for collecting Snappfood comments
- **FastAPI service** exposing the NLP pipeline
- **Interactive dashboard** for visual analytics

---

# Architecture

The system follows a **Model‑as‑a‑Service (MaaS)** design.

Review Scraper  
↓  
Text Preprocessing  
↓  
NLP Pipeline  
  ├─ Sentiment Analysis (ParsBERT)  
  ├─ Aspect Detection  
  ├─ Phrase Extraction (TF‑IDF)  
  └─ Insight Generation  
↓  
FastAPI API  
↓  
Streamlit Dashboard

---

# Project Structure

```
.
├── app/                    # Core NLP modules
│   ├── scraper.py
│   ├── preprocessing.py
│   ├── sentiment.py
│   ├── top_phrases.py
│   └── pipeline.py
│
├── api/                    # API service
│   └── api.py
│
├── dashboard/              # Visualization dashboard
│   └── dashboard.py
│
├── my_parsbert_model/      # Fine‑tuned ParsBERT weights (not included)
│
└── README.md
```

---

# Installation

Create a virtual environment and install dependencies:

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\\Scripts\\activate

pip install -r requirements.txt
```

---

# Model Setup (Important)

Due to GitHub file size limitations, the trained model weights are **not included in this repository**.

Download the model file from Google Drive:

Model download link:

https://drive.google.com/file/d/12q0t4pJO-gVsoUaLmRP-R1rWWPxOQXs5/view?usp=sharing

After downloading, place the file inside:

```
my_parsbert_model/
```

---

# Running the API

Run the main processing pipeline through FastAPI:

```bash
uvicorn api.api:app --reload
```

API documentation will be available at:

```
http://127.0.0.1:8000/docs
```

---

# Running the Dashboard

Launch the interactive dashboard:

```bash
streamlit run dashboard/dashboard.py
```

The dashboard visualizes:

- sentiment distribution
- detected aspects
- top customer complaints
- top compliments

---

# NLP Components

## Sentiment Analysis

The system uses **ParsBERT**, a transformer‑based language model for Persian NLP.

The model is fine‑tuned for **3‑class sentiment classification**:

- Positive
- Neutral
- Negative

Training is implemented using the **HuggingFace Transformers Trainer API**.

---

## Aspect Detection

Reviews are analyzed to determine which service aspect they refer to, such as:

- Food taste
- Food quantity
- Ingredient quality
- Food temperature
- Packaging
- Order accuracy
- Delivery speed
- Price
- Courier behavior

---

## Phrase Extraction

To identify frequent complaints and compliments, the system uses:

- **TF‑IDF vectorization**
- **n‑gram extraction (2–3 grams)**
- stopword filtering
- sentiment-word filtering

Example phrases extracted from reviews:

Compliments:

```
غذای خوشمزه
ارسال سریع
بسته بندی عالی
```

Complaints:

```
ارسال دیر
غذای سرد
کیفیت پایین
```

---

# Example API Output

```json
 "restaurant_id": "0w68oz",
    "scraping_info": {
        "scraped_comments": 150,
        "analyzed_comments": 150
    },
    "total_reviews": 150,
    "overall_sentiment": {
        "positive_count": 106,
        "neutral_count": 29,
        "negative_count": 15,
        "positive_percentage": 70.67,
        "neutral_percentage": 19.33,
        "negative_percentage": 10.0
    },
    "top_strengths": [
        "ارسال",
        "طعم_غذا",
        "کیفیت_مواد_اولیه"
    ],
    "top_weaknesses": [
        "دقت_سفارش",
        "پرسنل_و_پشتیبانی",
        "قیمت"
    ],
    "aspects": {
        "طعم_غذا": {
            "positive_percentage": 68.75,
            "neutral_percentage": 11.46,
            "negative_percentage": 19.79
        },
        "کیفیت_مواد_اولیه": {
            "positive_percentage": 73.68,
            "neutral_percentage": 2.63,
            "negative_percentage": 23.68
        },
        "دمای_غذا": {
            "positive_percentage": 50.0,
            "neutral_percentage": 40.0,
            "negative_percentage": 10.0
        },
        "ارسال": {
            "positive_percentage": 78.26,
            "neutral_percentage": 17.39,
            "negative_percentage": 4.35
        },
        "قیمت": {
            "positive_percentage": 55.56,
            "neutral_percentage": 22.22,
            "negative_percentage": 22.22
        },
        "بسته_بندی": {
            "positive_percentage": 57.14,
            "neutral_percentage": 23.81,
            "negative_percentage": 19.05
        },
        "دقت_سفارش": {
            "positive_percentage": 28.57,
            "neutral_percentage": 28.57,
            "negative_percentage": 42.86
        },
        "حجم_غذا": {
            "positive_percentage": 53.85,
            "neutral_percentage": 30.77,
            "negative_percentage": 15.38
        },
        "پرسنل_و_پشتیبانی": {
            "positive_percentage": 100.0,
            "neutral_percentage": 0.0,
            "negative_percentage": 0.0
        }
    },
    "aspect_polarity": {
        "طعم_غذا": "مثبت",
        "کیفیت_مواد_اولیه": "مثبت",
        "دمای_غذا": "مثبت",
        "ارسال": "مثبت",
        "قیمت": "مثبت",
        "بسته_بندی": "مثبت",
        "دقت_سفارش": "خنثی",
        "حجم_غذا": "مثبت",
        "پرسنل_و_پشتیبانی": "مثبت"
    },
    "top_phrases": {
        "compliments": [
            "مثل همیشه",
            "عالی تازه",
            "تازه خوشمزه"
        ],
        "complaints": [
            "گوشت برگر",
            "سوخته خشک",
            "مرغ کاملا سوخته"
        ]
    }
}
```

---

# Future Improvements

Possible extensions:

- Transformer‑based **aspect extraction**
- Topic modeling for deeper insights
- Automatic **review summarization**
- Real‑time monitoring dashboard
- Multi‑restaurant comparison

---

# Contributing

Suggestions and improvements are welcome. Feel free to open an issue or submit a pull request.

---

# License

This project is developed for **research and educational purposes**.
