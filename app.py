
import streamlit as st
import pandas as pd
import joblib
import numpy as np

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# SAYFA AYARLARI
st.set_page_config(
    page_title="Airbnb Fiyat Tahmini",
    page_icon="🏠",
    layout="wide"
)

# VERİ SETİNİ OKU
@st.cache_data
def load_data():
    return pd.read_csv(BASE_DIR / "data" / "AB_NYC_2019.csv")

df = load_data()

# MAKİNE ÖĞRENMESİ MODELİNİ YÜKLE
@st.cache_resource
def load_model():
    return joblib.load(
        BASE_DIR / "machine_learning" / "airbnb_model.pkl"
    )

model_bundle = load_model()

model = model_bundle["model"]
preprocessor = model_bundle["preprocessor"]
location_model = model_bundle["location_model"]

# BAŞLIK
st.title("🏠 Airbnb Fiyat Tahmin Uygulaması")
st.write("New York Airbnb ilanları için makine öğrenmesi tabanlı fiyat tahmini.")

st.divider()

# GENEL VERİ SETİ BİLGİLERİ
st.subheader("📊 Veri Seti Hakkında")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Toplam İlan", f"{len(df):,}")
col2.metric(
    "Ortalama Fiyat",
    f"${df[df['price'] > 0]['price'].mean():.2f}"
)
col3.metric("Mahalle Sayısı", df["neighbourhood"].nunique())
col4.metric("Oda Türü", df["room_type"].nunique())

st.divider()

# FİYAT TAHMİN ALANI
st.subheader("🏡 Airbnb İlan Bilgilerini Giriniz")

col1, col2 = st.columns(2)

with col1:

    bolge = st.selectbox(
        "Bölge seçiniz",
        sorted(df["neighbourhood_group"].dropna().unique())
    )

    mahalleler = sorted(
        df[df["neighbourhood_group"] == bolge]["neighbourhood"]
        .dropna().unique()
    )

    mahalle = st.selectbox(
        "Mahalle seçiniz",
        mahalleler
    )

    oda_turu = st.selectbox(
        "Oda türü",
        sorted(df["room_type"].dropna().unique())
    )

    minimum_gece = st.number_input(
        "Minimum konaklama süresi (gece)",
        min_value=1,
        max_value=365,
        value=1
    )

with col2:

    yorum_sayisi = st.number_input(
        "Yorum sayısı",
        min_value=0,
        value=0
    )

    musaitlik = st.slider(
        "Yıllık müsaitlik (gün)",
        min_value=0,
        max_value=365,
        value=180
    )

    aylik_yorum = st.number_input(
        "Aylık ortalama yorum sayısı",
        min_value=0.0,
        max_value=100.0,
        value=1.0,
        step=1.0
    )

    ev_sahibi_ilan = st.number_input(
        "Ev sahibinin toplam ilan sayısı",
        min_value=1,
        value=1
    )

# FİYAT TAHMİNİ

if st.button("💰 Fiyat Tahmini Yap", use_container_width=True):

    konum = df[
        (df["neighbourhood_group"] == bolge) &
        (df["neighbourhood"] == mahalle)
    ]

    # Eksik koordinatları kontrol et
    koordinatlar = konum[["latitude", "longitude"]].dropna()

    if koordinatlar.empty:
        st.error("Seçilen mahalle için geçerli konum bilgisi bulunamadı.")
        st.stop()

    latitude = koordinatlar["latitude"].mean()
    longitude = koordinatlar["longitude"].mean()

    try:
        # K-Means konum tahmini
        konum_verisi = pd.DataFrame(
            [[latitude, longitude]],
            columns=["latitude", "longitude"]
        )

        location_cluster = str(
            location_model.predict(konum_verisi)[0]
        )

        neighbourhood_room_type = f"{mahalle}_{oda_turu}"

        input_data = pd.DataFrame([{
            "neighbourhood_group": bolge,
            "neighbourhood": mahalle,
            "latitude": latitude,
            "longitude": longitude,
            "room_type": oda_turu,
            "neighbourhood_room_type": neighbourhood_room_type,
            "minimum_nights": minimum_gece,
            "number_of_reviews": yorum_sayisi,
            "reviews_per_month": aylik_yorum,
            "calculated_host_listings_count": ev_sahibi_ilan,
            "availability_365": musaitlik,
            "location_cluster": location_cluster
        }])

        prepared_data = preprocessor.transform(input_data)

        tahmin = float(
            np.expm1(model.predict(prepared_data)[0])
        )

    except Exception as hata:
        st.error("Fiyat tahmini sırasında bir hata oluştu.")
        st.exception(hata)
        st.stop()

    # Tahmin sonucunu kontrol et
    if not np.isfinite(tahmin) or tahmin <= 0:
        st.error("Model geçerli bir fiyat tahmini üretemedi.")
        st.stop()


    # KOMPAKT TAHMİN KARTI
    st.divider()
    st.subheader("🏠 Fiyat Tahmin Sonucu")

    with st.container(border=True):

        fiyat_col, bilgi_col = st.columns([1, 2])

        with fiyat_col:
            st.caption("TAHMİNİ GECELİK FİYAT")

            st.markdown(
                f"<h2 style='color:#16A36A; margin:0;'>"
                f"${tahmin:,.2f}</h2>",
                unsafe_allow_html=True
            )

            st.caption("USD / Gece")

        with bilgi_col:
            st.caption("İLAN ÖZELLİKLERİ")
            st.write(f"📍 **Bölge:** {bolge}")
            st.write(f"🏘️ **Mahalle:** {mahalle}")
            st.write(f"🛏️ **Oda:** {oda_turu}")
            st.write(f"🌙 **Minimum gece:** {minimum_gece}")

        st.caption(
            "Bu değer makine öğrenmesi modelinin tahminidir; "
            "gerçek piyasa fiyatından farklı olabilir."
        )

# VERİ ANALİZLERİ - TAHMİN ALANININ ALTINDA
st.divider()
st.subheader("📈 Airbnb Veri Analizi")

col1, col2 = st.columns(2)

with col1:
    st.write("### Oda Türlerine Göre İlan Sayısı")
    oda_sayilari = df["room_type"].value_counts()
    st.bar_chart(oda_sayilari)

with col2:
    st.write("### Bölgelere Göre İlan Sayısı")
    bolge_sayilari = df["neighbourhood_group"].value_counts()
    st.bar_chart(bolge_sayilari)

# FİYAT DAĞILIMI
st.divider()
st.subheader("💰 Airbnb Fiyat Dağılımı")

fiyatlar = df[
    (df["price"] > 0) &
    (df["price"] <= 500)
]["price"]

fiyat_araliklari = pd.cut(fiyatlar, bins=20)

dagilim = fiyat_araliklari.value_counts().sort_index()

grafik_df = pd.DataFrame({
    "Fiyat Aralığı": dagilim.index.astype(str),
    "İlan Sayısı": dagilim.values
})

st.write("500 dolar ve altındaki ilanların fiyat dağılımı")

st.bar_chart(
    grafik_df,
    x="Fiyat Aralığı",
    y="İlan Sayısı",
    x_label="Fiyat Aralığı ($)",
    y_label="İlan Sayısı"
)

# VERİ SETİ TABLOSU - SAYFANIN EN ALTINDA
st.divider()
st.subheader("📋 Airbnb Veri Seti")

st.write("Kullanılan New York Airbnb veri setindeki ilan kayıtları.")

st.dataframe(
    df,
    width="stretch",
    height=400
)
