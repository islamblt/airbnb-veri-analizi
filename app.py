import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Sayfa ayarları
st.set_page_config(
    page_title="Airbnb Fiyat Tahmini",
    page_icon="🏠",
    layout="wide"
)

# Veri setini oku
df = pd.read_csv("data/AB_NYC_2019.csv")

# Makine öğrenmesi modelini yükle
model_bundle = joblib.load("machine_learning/airbnb_model.pkl")

model = model_bundle["model"]
preprocessor = model_bundle["preprocessor"]
location_model = model_bundle["location_model"]

# Başlık
st.title("🏠 Airbnb Fiyat Tahmin Uygulaması")
st.write("New York Airbnb ilanları için fiyat tahmini uygulaması.")

st.divider()

# Genel bilgiler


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

# Veri setini göster
st.dataframe(df, width="stretch")

# Oda türlerini göster
st.subheader("🏠 Oda Türleri")
st.bar_chart(df["room_type"].value_counts())

st.divider()

st.subheader("🏠 Airbnb İlan Bilgilerini Giriniz")

# Bölge seçimi
bolge = st.selectbox(
    "Bölge seçiniz",
    sorted(df["neighbourhood_group"].dropna().unique())
)

# Mahalle seçimi
mahalleler = sorted(
    df[df["neighbourhood_group"] == bolge]["neighbourhood"].dropna().unique()
)

mahalle = st.selectbox(
    "Mahalle seçiniz",
    mahalleler
)

# Seçilen mahallenin koordinatlarını bul
konum = df[
    (df["neighbourhood_group"] == bolge) &
    (df["neighbourhood"] == mahalle)
]

latitude = konum["latitude"].mean()
longitude = konum["longitude"].mean()

# Oda türü
oda_turu = st.selectbox(
    "Oda türü",
    sorted(df["room_type"].dropna().unique())
)

# Minimum konaklama
minimum_gece = st.number_input(
    "Minimum konaklama süresi (gece)",
    min_value=1,
    max_value=365,
    value=1
)

# Yorum sayısı
yorum_sayisi = st.number_input(
    "Yorum sayısı",
    min_value=0,
    value=0
)

# Müsaitlik
musaitlik = st.slider(
    "Yıllık müsaitlik (gün)",
    min_value=0,
    max_value=365,
    value=180
)

# Aylık ortalama yorum sayısı
aylik_yorum = st.number_input(
    "Aylık ortalama yorum sayısı",
    min_value=0.0,
    max_value=100.0,
    value=1.0
)

# Ev sahibinin toplam ilan sayısı
ev_sahibi_ilan = st.number_input(
    "Ev sahibinin toplam ilan sayısı",
    min_value=1,
    value=1
)

if st.button("Fiyat Tahmini Yap"):

    # Konum kümesini hesapla
    location_cluster = str(
        location_model.predict([[latitude, longitude]])[0]
    )

    # Mahalle ve oda türünü birleştir
    neighbourhood_room_type = f"{mahalle}_{oda_turu}"

    # Modelin beklediği verileri hazırla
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

    # Veriyi model için hazırla
    prepared_data = preprocessor.transform(input_data)

    # Fiyat tahmini yap
    tahmin = np.expm1(model.predict(prepared_data)[0])

    # Sonucu göster
    st.success(f"Tahmini gecelik fiyat: ${tahmin:.2f}")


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

st.divider()

st.subheader("💰 Airbnb Fiyat Dağılımı")

# Sıfır fiyatlı ilanları çıkar
fiyatlar = df[df["price"] > 0]["price"]

# Fiyatı 500 doların altında olan ilanları göster
fiyatlar = fiyatlar[fiyatlar <= 500]

st.write("500 dolar ve altındaki ilanların fiyat dağılımı")


st.divider()

st.subheader("💰 Airbnb Fiyat Dağılımı")

# Sıfır fiyatlı ilanları çıkar
fiyatlar = df[df["price"] > 0]["price"]

# 500 dolar ve altındaki ilanları al
fiyatlar = fiyatlar[fiyatlar <= 500]

# Fiyatları 20 aralığa ayır
fiyat_araliklari = pd.cut(fiyatlar, bins=20)

# Aralıkları metne dönüştür
dagilim = fiyat_araliklari.value_counts().sort_index()

# Grafik için DataFrame oluştur
grafik_df = pd.DataFrame({
    "Fiyat Aralığı": dagilim.index.astype(str),
    "İlan Sayısı": dagilim.values
})

st.bar_chart(
    grafik_df,
    x="Fiyat Aralığı",
    y="İlan Sayısı",
    x_label="Fiyat Aralığı ($)",
    y_label="İlan Sayısı"
)

