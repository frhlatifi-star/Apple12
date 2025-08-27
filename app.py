import streamlit as st
from PIL import Image
import numpy as np
import cv2

st.set_page_config(page_title="یار باغبان 🌱", page_icon="🍏", layout="wide")

# ----------------- استایل سفارشی -----------------
st.markdown("""
    <style>
    body {
        background: linear-gradient(120deg, #fdfbfb 0%, #ebedee 100%);
        font-family: "Vazir", sans-serif;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        padding: 8px 16px;
        font-size: 16px;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .title {
        font-size: 26px;
        font-weight: bold;
        color: #2e7d32;
        text-align: right;
    }
    .subtitle {
        font-size: 18px;
        text-align: right;
        color: #444;
    }
    </style>
""", unsafe_allow_html=True)

# ----------------- هدر -----------------
st.markdown('<p class="title">🍏 یار باغبان - تحلیل نهال</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">تصویر نهال یا برگ را بارگذاری کنید تا وضعیت و توصیه‌ها نمایش داده شود.</p>', unsafe_allow_html=True)

# ----------------- توابع -----------------
def analyze_image(image: Image.Image):
    """Analyze a PIL image and return simple visual metrics and recommendations."""
    img_array = np.array(image.convert("RGB"))

    # تبدیل به خاکستری
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    mean_brightness = np.mean(gray)

    # تشخیص لبه‌ها (برای بررسی سلامت شاخه‌ها)
    edges = cv2.Canny(gray, 100, 200)
    edge_density = np.sum(edges) / edges.size

    # قوانین ساده‌ی توصیه
    recommendations = []
    if mean_brightness < 80:
        recommendations.append("✅ نور کافی دریافت نمی‌کند. بهتر است در محیط روشن‌تر قرار گیرد.")
    elif mean_brightness > 180:
        recommendations.append("☀️ نور زیاد است، مراقب سوختگی برگ‌ها باشید.")
    else:
        recommendations.append("🌱 شرایط نوری مناسب است.")

    if edge_density > 0.1:
        recommendations.append("✂️ تراکم شاخه زیاد است، هرس کردن توصیه می‌شود.")
    else:
        recommendations.append("👌 نیاز فوری به هرس وجود ندارد.")

    return mean_brightness, edge_density, recommendations

# ----------------- آپلود تصویر -----------------
uploaded_file = st.file_uploader("📷 تصویر نهال یا برگ را انتخاب کنید", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="تصویر بارگذاری‌شده", use_column_width=True)

    # تحلیل تصویر
    brightness, edges, recs = analyze_image(image)

    st.subheader("📊 نتایج تحلیل")
    st.write(f"🔆 میانگین روشنایی: {brightness:.2f}")
    st.write(f"🌿 تراکم لبه‌ها: {edges:.4f}")

    st.subheader("📌 توصیه‌ها")
    for rec in recs:
        st.success(rec)
