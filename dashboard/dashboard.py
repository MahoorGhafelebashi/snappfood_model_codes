import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# ==========================================
st.set_page_config(
    page_title="سامانه تحلیل نظرات رستوران",
    page_icon="🍽️",
    layout="wide"
)

# ==========================================
ASPECT_NAMES = {
    "طعم_غذا": "طعم غذا",
    "حجم_غذا": "حجم غذا",
    "کیفیت_مواد_اولیه": "کیفیت مواد اولیه",
    "دمای_غذا": "دمای غذا",
    "بسته_بندی": "بسته‌بندی",
    "دقت_سفارش": "دقت سفارش",
    "ارسال": "ارسال",
    "قیمت": "قیمت",
    "پرسنل_و_پشتیبانی": "پرسنل و پشتیبانی"
}

# ==========================================
if "data" not in st.session_state:
    st.session_state.data = None

# ==========================================
st.title("🍽️ داشبورد تحلیل هوشمند نظرات رستوران")
st.caption("تحلیل احساسات + تحلیل جنبه‌ها + استخراج نکات کلیدی")

restaurant_id = st.text_input("شناسه رستوران", placeholder="مثال: 0w68oz")

# ==========================================
if st.button("تحلیل رستوران"):

    if not restaurant_id.strip():
        st.warning("شناسه را وارد کنید")
        st.stop()

    url = f"http://127.0.0.1:8000/analyze/{restaurant_id}"

    with st.spinner("در حال تحلیل ..."):
        try:
            r = requests.get(url)
            st.session_state.data = r.json()
        except Exception as e:
            st.error(e)
            st.stop()

data = st.session_state.data

if data is None:
    st.info("یک رستوران را تحلیل کنید")
    st.stop()

overall = data["overall_sentiment"]

# ==========================================
# KPI CARDS (خیلی مهم برای زیبایی)
# ==========================================
st.markdown("## 📊 شاخص‌های کلیدی")

c1, c2, c3, c4 = st.columns(4)

c1.metric("کل نظرات", data["total_reviews"])
c2.metric("مثبت", f"{overall['positive_percentage']}%")
c3.metric("خنثی", f"{overall['neutral_percentage']}%")
c4.metric("منفی", f"{overall['negative_percentage']}%")

st.markdown("---")

# ==========================================
# PIE CHART
# ==========================================
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📊 توزیع احساسات")

    pie_df = pd.DataFrame({
        "احساس": ["مثبت", "خنثی", "منفی"],
        "تعداد": [
            overall["positive_count"],
            overall["neutral_count"],
            overall["negative_count"]
        ]
    })

    fig = px.pie(
        pie_df,
        values="تعداد",
        names="احساس",
        color_discrete_sequence=["green", "gray", "red"]
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# TOP STRENGTH / WEAKNESS
# ==========================================
with col2:
    st.subheader("⭐ نقاط کلیدی")

    st.markdown("### ✅ نقاط قوت")
    for item in data["top_strengths"]:
        st.success(f"✔ {ASPECT_NAMES.get(item, item)}")

    st.markdown("### ⚠️ نقاط ضعف")
    for item in data["top_weaknesses"]:
        st.error(f"✖ {ASPECT_NAMES.get(item, item)}")

st.markdown("---")

# ==========================================
# ASPECT TABLE (زیباتر شده)
# ==========================================
st.subheader("📈 تحلیل جنبه‌ها")

rows = []

for k, v in data["aspects"].items():
    rows.append({
        "جنبه": ASPECT_NAMES.get(k, k),
        "مثبت %": v["positive_percentage"],
        "خنثی %": v["neutral_percentage"],
        "منفی %": v["negative_percentage"],
        "وضعیت": data["aspect_polarity"].get(k, "-")
    })

df = pd.DataFrame(rows)

st.dataframe(df, use_container_width=True)

# ==========================================
# TOP PHRASES (✨ اضافه شد و خوشگل شد)
# ==========================================
st.markdown("---")
st.subheader("💬 نکات پرتکرار کاربران")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 💚 تعریف‌ها")
    for p in data["top_phrases"]["compliments"]:
        st.success(f"💡 {p}")

with col2:
    st.markdown("### 💔 شکایت‌ها")
    for p in data["top_phrases"]["complaints"]:
        st.error(f"⚠️ {p}")

# ==========================================
# SUMMARY CARD (بهتر شده)
# ==========================================
st.markdown("---")
st.subheader("🧠 جمع‌بندی هوشمند")

summary_text = f"""
این رستوران با {overall['positive_percentage']}٪ رضایت کلی عملکرد خوبی دارد.

🔹 نقاط قوت: {", ".join([ASPECT_NAMES.get(x,x) for x in data["top_strengths"]])}

🔸 نقاط قابل بهبود: {", ".join([ASPECT_NAMES.get(x,x) for x in data["top_weaknesses"]])}
"""

st.info(summary_text)