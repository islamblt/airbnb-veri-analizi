"""Model tahminlerini ilan bilgileriyle birleştirip Power BI için CSV üretir.

Çalıştırma (proje ana klasöründen):
    python machine_learning/powerbi_tahmin_verisi.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

KOK = Path(__file__).resolve().parent.parent
ML = KOK / "machine_learning"

ilanlar = pd.read_csv(KOK / "data" / "AB_NYC_2019.csv")
ilanlar = ilanlar[ilanlar["price"] > 0]

# model_tests.py ile aynı ayrım: aynı test ilanları, aynı sırada
_, test = train_test_split(ilanlar, test_size=0.20, random_state=42)
test = test.reset_index(drop=True)

tahmin = pd.read_csv(ML / "airbnb_tahmin_sonuclari.csv", encoding="utf-8-sig")
assert len(test) == len(tahmin) and np.allclose(test["price"], tahmin["Gerçek Fiyat"]), \
    "Tahminler ilanlarla eşleşmiyor."

gercek = tahmin["Gerçek Fiyat"].round(2)
fark = tahmin["Tahmin Edilen Fiyat"] - gercek


def grupla(seri, sinirlar, etiketler):
    sira = np.searchsorted(sinirlar, seri, side="left")
    return np.array(etiketler)[sira], sira + 1


hata_araligi, hata_sira = grupla(
    fark.abs(), [25, 50, 100, 250],
    ["0-25 $", "25-50 $", "50-100 $", "100-250 $", "250 $ üzeri"])
segment, segment_sira = grupla(
    gercek, [75, 150, 300, 500],
    ["0-75 $", "76-150 $", "151-300 $", "301-500 $", "500 $ üzeri"])

sonuc = pd.DataFrame({
    "Tahmin_ID": np.arange(1, len(tahmin) + 1),
    "listing_id": test["id"],
    "neighbourhood_group": test["neighbourhood_group"],
    "neighbourhood": test["neighbourhood"],
    "room_type": test["room_type"],
    "Gerçek Fiyat": gercek,
    "Tahmin Edilen Fiyat": tahmin["Tahmin Edilen Fiyat"].round(4),
    "Hata": fark.abs().round(4),
    "Fark": fark.round(4),
    "Yuzde_Hata": (fark.abs() / gercek).round(6),
    "Hata_Yonu": np.where(fark > 0, "Yüksek tahmin", "Düşük tahmin"),
    "Hata_Araligi": hata_araligi,
    "Hata_Araligi_Sira": hata_sira,
    "Fiyat_Segmenti": segment,
    "Fiyat_Segmenti_Sira": segment_sira,
})
sonuc.to_csv(ML / "airbnb_tahmin_sonuclari_guncel.csv", index=False, encoding="utf-8-sig")
print(f"{len(sonuc)} tahmin kaydedildi.")
