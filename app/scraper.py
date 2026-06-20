import requests
import pandas as pd
import time

BASE_URL = "https://snappfood.ir/mobile/v1/restaurant/vendor-comment"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Referer": "https://snappfood.ir/",
    "Accept": "application/json, text/plain, */*"
}


def get_restaurant_comments(vendor_code, max_pages=15, page_size=10, sleep_time=1):
    """
    Scrape SnappFood comments (max 60 pages ~ 600 comments)
    Returns: pandas DataFrame
    """

    params = {
        "lat": "35.774",
        "long": "51.418",
        "optionalClient": "PWA",
        "client": "PWA",
        "deviceType": "PWA",
        "appVersion": "6.0.0",
        "UDID": "bbad7ae1-5542-416b-8e99-38a1744066c1",
        "Bonyan": "true",
        "vendorCode": vendor_code,
        "sortType": "new",
        "page": 0,
        "page_size": page_size,
        "X_ABT": '{"backend_delivery_fee_feature":false,"backend_service_fee_feature":true}'
    }

    all_comments = []

    for page in range(max_pages):

        try:
            params["page"] = page

            response = requests.get(
                BASE_URL,
                params=params,
                headers=HEADERS,
                timeout=10
            )

            if response.status_code != 200:
                print(f"⚠️ Page {page} failed: {response.status_code}")
                break

            data = response.json()
            comments = data.get("data", {}).get("comments", [])

            if not comments:
                print("ℹ️ No more comments found.")
                break

            for c in comments:
                all_comments.append({
                    "comment_id": c.get("commentId"),
                    "text": c.get("commentText"),
                    "rating": c.get("rating"),
                    "date": c.get("createdDate")
                })

            print(f"✅ Page {page+1} scraped | total: {len(all_comments)}")

            time.sleep(sleep_time)

        except Exception as e:
            print(f"❌ Error on page {page}: {e}")
            break

    return pd.DataFrame(all_comments)