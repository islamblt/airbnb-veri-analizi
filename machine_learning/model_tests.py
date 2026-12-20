from sklearn.base import clone
import pandas as pd
import numpy as np
from pathlib import Path
import duckdb

import joblib

from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==================================================
# 1. VERİ SETİNİ YÜKLEME VE TEMİZLEME
# ==================================================

# dbt tarafından oluşturulan DuckDB tablosundan verileri al
DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "dev.duckdb"
)

connection = duckdb.connect(str(DB_PATH), read_only=True)

df = connection.execute("""
    SELECT *
    FROM main.mart_dashboard_listings
""").df()

connection.close()

print("\nVERİ SETİ BAŞARIYLA YÜKLENDİ")
print("-" * 50)
print("Veri boyutu:", df.shape)

# Sıfır fiyatlı ilanları çıkar
df = df[df["price"] > 0].copy()

# Makine öğrenmesinde kullandığımız sütunlar
df = df[
    [
        "neighbourhood_group",
        "neighbourhood",
        "latitude",
        "longitude",
        "room_type",
        "minimum_nights",
        "number_of_reviews",
        "reviews_per_month",
        "calculated_host_listings_count",
        "availability_365",
        "price"
    ]
].copy()

# Eksik değerleri düzenle
df["reviews_per_month"] = df["reviews_per_month"].fillna(0)

print("Temizlenmiş veri boyutu:", df.shape)

# ==================================================
# 2. FİYAT DAĞILIMI ANALİZİ
# ==================================================

print("\nFİYAT DAĞILIMI ANALİZİ")
print("-" * 50)

print(df["price"].describe())

print("\nFiyat dilimleri:")
print(df["price"].quantile(
    [0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
))

# ==================================================
# 3. ODA TİPİNE GÖRE FİYAT ANALİZİ
# ==================================================

print("\nODA TİPİNE GÖRE FİYAT ANALİZİ")
print("-" * 50)

room_analysis = df.groupby("room_type")["price"].agg(
    ["count", "mean", "median"]
)

print(room_analysis.sort_values("mean", ascending=False))

# ==================================================
# 4. BÖLGEYE GÖRE FİYAT ANALİZİ
# ==================================================

print("\nBÖLGEYE GÖRE FİYAT ANALİZİ")
print("-" * 50)

region_analysis = df.groupby("neighbourhood_group")["price"].agg(
    ["count", "mean", "median"]
)

print(region_analysis.sort_values("mean", ascending=False))

# ==================================================
# 5. EN PAHALI 10 MAHALLE
# ==================================================

print("\nEN PAHALI 10 MAHALLE")
print("-" * 50)

neighbourhood_prices = df.groupby("neighbourhood")["price"].agg(
    ["count", "mean", "median"]
)

neighbourhood_prices = neighbourhood_prices[
    neighbourhood_prices["count"] >= 30
]

print(
    neighbourhood_prices
    .sort_values("mean", ascending=False)
    .head(10)
)

# ==================================================
# 6. MAHALLE VE ODA TİPİNE GÖRE FİYAT ANALİZİ
# ==================================================

print("\nMAHALLE VE ODA TİPİNE GÖRE FİYAT ANALİZİ")
print("-" * 50)

room_neighbourhood_analysis = df.groupby(
    ["neighbourhood", "room_type"]
)["price"].agg(["count", "mean", "median"])

room_neighbourhood_analysis = room_neighbourhood_analysis[
    room_neighbourhood_analysis["count"] >= 30
]

print(
    room_neighbourhood_analysis
    .sort_values("mean", ascending=False)
    .head(20)
)

# ==================================================
# 7. AYKIRI FİYAT ANALİZİ
# ==================================================

print("\nAYKIRI FİYAT ANALİZİ")
print("-" * 50)

print("500 dolar üzerindeki ilan:", (df["price"] > 500).sum())
print("1000 dolar üzerindeki ilan:", (df["price"] > 1000).sum())

print("\nYüzde 99 fiyat sınırı:")
print(df["price"].quantile(0.99))

print("\n500 dolar üzerindeki ilanların oda tipleri:")

print(
    df[df["price"] > 500]
    .groupby("room_type")["price"]
    .agg(["count", "mean", "median"])
)

# ==================================================
# 8. ÖZELLİK MÜHENDİSLİĞİ
# ==================================================

print("\nÖZELLİK MÜHENDİSLİĞİ")
print("-" * 50)

df["neighbourhood_room_type"] = (
    df["neighbourhood"] + "_" + df["room_type"]
)

print("Mahalle ve oda tipi özellikleri oluşturuldu.")

# ==================================================
# 9. KMEANS KONUM KÜMELERİ
# ==================================================

print("\nKMEANS KONUM KÜMELERİ")
print("-" * 50)

print("K-Means kümeleme işlemi eğitim-test ayrımından sonra yapılacaktır.")


# ==================================================
# 10. RANDOM FOREST MODEL İYİLEŞTİRME TESTLERİ
# ==================================================

print("\nRANDOM FOREST MODEL İYİLEŞTİRME TESTLERİ")
print("-" * 50)

# Tahmin edilecek değer
# Mahalle ve oda tipi birleşik özelliği
df["neighbourhood_room_type"] = (
    df["neighbourhood"] + "_" + df["room_type"]
)

# Tahmin edilecek değer
X = df[
    [
        "neighbourhood_group",
        "neighbourhood",
        "latitude",
        "longitude",
        "room_type",
        "neighbourhood_room_type",
        "minimum_nights",
        "number_of_reviews",
        "reviews_per_month",
        "calculated_host_listings_count",
        "availability_365"
    ]
]

y = np.log1p(df["price"])

# Eğitim ve test verilerini ayır
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42
)


# KMEANS - SADECE EĞİTİM VERİSİYLE KÜMELEME ÖĞREN

location_model = KMeans(
    n_clusters=10,
    random_state=42,
    n_init=10
)

# Eğitim verisinden kümeleri öğren
X_train = X_train.copy()
X_test = X_test.copy()

X_train["location_cluster"] = location_model.fit_predict(
    X_train[["latitude", "longitude"]]
).astype(str)

# Test verisini öğrenilen kümelere yerleştir
X_test["location_cluster"] = location_model.predict(
    X_test[["latitude", "longitude"]]
).astype(str)

print("\nKMEANS EĞİTİM VE TEST AYRIMI")
print("-" * 50)
print("Eğitim kümeleri:", X_train["location_cluster"].nunique())
print("Test kümeleri:", X_test["location_cluster"].nunique())


y_test_original = np.expm1(y_test)

# Özellikleri dönüştür
numeric_features = [
    "latitude",
    "longitude",
    "minimum_nights",
    "number_of_reviews",
    "reviews_per_month",
    "calculated_host_listings_count",
    "availability_365"
]

categorical_features = [
    "neighbourhood_group",
    "neighbourhood",
    "room_type",
    "neighbourhood_room_type",
    "location_cluster"
]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", SimpleImputer(strategy="median"), numeric_features),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ]), categorical_features)
    ]
)

X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

print("\nVERİ DÖNÜŞTÜRME SONUCU")
print("-" * 50)
print("Eğitim verisi:", X_train_processed.shape)
print("Test verisi:", X_test_processed.shape)

# Denenecek parametreler
# ==================================================
# RANDOM FOREST MODEL KARŞILAŞTIRMASI
# ==================================================

test_models = {
    "Random Forest - Mevcut": RandomForestRegressor(
        n_estimators=100,
        max_depth=30,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    ),

    "Random Forest - Model 2": RandomForestRegressor(
        n_estimators=100,
        max_depth=20,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1
    ),

    "Random Forest - Model 3": RandomForestRegressor(
        n_estimators=100,
        max_depth=25,
        min_samples_leaf=4,
        random_state=42,
        n_jobs=-1
    )
}

optimization_results = []
trained_models = {}

for name, model in test_models.items():

    print(f"\n{name} eğitiliyor...")

    model.fit(X_train_processed, y_train)

    predictions = np.expm1(
        model.predict(X_test_processed)
    )

    mae = mean_absolute_error(y_test_original, predictions)

    rmse = np.sqrt(
        mean_squared_error(y_test_original, predictions)
    )

    r2 = r2_score(y_test_original, predictions)

    optimization_results.append({
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2
    })

    trained_models[name] = model

    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R2: {r2:.4f}")


# Sonuçları karşılaştır
optimization_df = pd.DataFrame(optimization_results)

print("\nRANDOM FOREST OPTİMİZASYON SONUÇLARI")
print("-" * 50)

print(optimization_df.to_string(index=False))


# En düşük RMSE değerine sahip modeli seç
best_model_name = optimization_df.loc[
    optimization_df["RMSE"].idxmin(), "Model"
]

best_model = trained_models[best_model_name]


# ==================================================
# EĞİTİLMİŞ MODELİ STREAMLIT İÇİN KAYDET
# ==================================================

MODEL_PATH = (
    Path(__file__).resolve().parent
    / "airbnb_model.pkl"
)

model_bundle = {
    "model": best_model,
    "preprocessor": preprocessor,
    "location_model": location_model,
    "numeric_features": numeric_features,
    "categorical_features": categorical_features
}

joblib.dump(model_bundle, MODEL_PATH)

print("\nMODEL BAŞARIYLA KAYDEDİLDİ")
print("Model dosyası:", MODEL_PATH)


print("\nSEÇİLEN EN İYİ MODEL:", best_model_name)

print("\nRANDOM FOREST OPTİMİZASYON SONUÇLARI")
print("-" * 50)

print(
    optimization_df
    .sort_values("MAE")
    .to_string(index=False)
)


# ==================================================
# 13. AYKIRI DEĞERLERİN MODEL PERFORMANSINA ETKİSİ
# ==================================================

print("\nAYKIRI DEĞERLERİN MODEL PERFORMANSINA ETKİSİ")
print("-" * 50)

# Eğitim verisindeki gerçek fiyatları elde et
y_train_original = np.expm1(y_train)

# 799 dolar üzerindeki eğitim ilanlarını belirle
normal_train_mask = y_train_original <= 799

# NumPy dizisine dönüştür
normal_train_mask = normal_train_mask.to_numpy()

X_train_normal = X_train_processed[normal_train_mask]
y_train_normal = y_train[normal_train_mask]

print("Normal eğitim ilanı:", len(y_train_normal))
print("Çıkarılan yüksek fiyatlı ilan:",
      len(y_train) - len(y_train_normal))

# Seçilen en iyi modeli kullan
baseline_model = best_model

# Aynı modelin eğitilmemiş kopyasını oluştur
clean_model = clone(best_model)

# İkinci model: 799 dolar altındaki eğitim verileri
print("Aykırı değerleri çıkarılmış model eğitiliyor...")
clean_model.fit(X_train_normal, y_train_normal)

# Her iki modelle aynı test verisini tahmin et
baseline_predictions = np.expm1(
    baseline_model.predict(X_test_processed)
)

clean_predictions = np.expm1(
    clean_model.predict(X_test_processed)
)

# Sonuçları karşılaştır
outlier_results = []

for name, predictions in [
    ("Tüm veriler", baseline_predictions),
    ("799 dolar altı eğitim", clean_predictions)
]:

    outlier_results.append({
        "Model": name,
        "MAE": mean_absolute_error(
            y_test_original, predictions
        ),
        "RMSE": np.sqrt(
            mean_squared_error(y_test_original, predictions)
        ),
        "R2": r2_score(
            y_test_original, predictions
        )
    })

outlier_df = pd.DataFrame(outlier_results)

print("\nAYKIRI DEĞER TEST SONUÇLARI")
print("-" * 50)
print(outlier_df.to_string(index=False))

# Sadece 799 dolar ve altındaki test ilanlarında da karşılaştır
normal_test_mask = y_test_original <= 799

print("\n799 DOLAR VE ALTI TEST İLANLARINDA SONUÇLAR")
print("-" * 50)

for name, predictions in [
    ("Tüm veriler", baseline_predictions),
    ("799 dolar altı eğitim", clean_predictions)
]:

    print(f"\n{name}")

    print("MAE:",
          round(mean_absolute_error(
              y_test_original[normal_test_mask],
              predictions[normal_test_mask]
          ), 2))



# ==================================================
# 12. GERÇEK VE TAHMİN EDİLEN FİYATLARI KARŞILAŞTIRMA
# ==================================================

print("\nGERÇEK VE TAHMİN EDİLEN FİYATLAR")
print("-" * 50)

comparison = pd.DataFrame({
    "Gerçek Fiyat": y_test_original.values,
    "Tahmin Edilen Fiyat": baseline_predictions
})

comparison["Hata"] = abs(
    comparison["Gerçek Fiyat"] -
    comparison["Tahmin Edilen Fiyat"]
)


# ==================================================
# TAHMİN SONUÇLARINI CSV OLARAK KAYDET
# ==================================================

output_path = (
    Path(__file__).resolve().parent
    / "airbnb_tahmin_sonuclari.csv"
)

comparison.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nTAHMİN SONUÇLARI KAYDEDİLDİ")
print("Dosya:", output_path)


print(comparison.head(15).round(2).to_string(index=False))

# ==================================================
# 13. TAHMİN HATA ANALİZİ
# ==================================================

print("\nTAHMİN HATA ANALİZİ")
print("-" * 50)

print("Ortalama hata:",
      round(comparison["Hata"].mean(), 2), "dolar")

print("En yüksek hata:",
      round(comparison["Hata"].max(), 2), "dolar")

print("Medyan hata:",
      round(comparison["Hata"].median(), 2), "dolar")

# ==================================================
# 14. GRAFİKLER
# ==================================================

import matplotlib.pyplot as plt

# Gerçek ve tahmin edilen fiyatlar
plt.figure(figsize=(9, 6))

plt.scatter(
    comparison["Gerçek Fiyat"],
    comparison["Tahmin Edilen Fiyat"],
    alpha=0.3
)

plt.plot(
    [0, 1000],
    [0, 1000],
    linestyle="--"
)

plt.xlim(0, 1000)
plt.ylim(0, 1000)

plt.xlabel("Gerçek Fiyat ($)")
plt.ylabel("Tahmin Edilen Fiyat ($)")
plt.title("Gerçek ve Tahmin Edilen Airbnb Fiyatları")

plt.tight_layout()
plt.savefig("machine_learning/gercek_tahmin_karsilastirmasi.png")
plt.show()

# Tahmin hatalarının dağılımı
plt.figure(figsize=(9, 6))

plt.hist(comparison["Hata"], bins=50)

plt.xlabel("Tahmin Hatası ($)")
plt.ylabel("İlan Sayısı")
plt.title("Airbnb Fiyat Tahmin Hatalarının Dağılımı")

plt.tight_layout()
plt.savefig("machine_learning/tahmin_hata_dagilimi.png")
plt.show()


print("\nTESTLER TAMAMLANDI")


# ==================================================
# 11. TAMAMLANDI
# ==================================================

print("\n" + "=" * 50)
print("TÜM VERİ ANALİZLERİ VE MODEL TESTLERİ TAMAMLANDI")
print("=" * 50)
