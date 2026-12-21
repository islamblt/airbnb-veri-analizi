# New York Airbnb Veri Analizi ve Fiyat Tahmini

## Proje Hakkında

Bu proje, New York City Airbnb ilanlarının fiyatlarını ve özelliklerini analiz etmek, mahalleler ve oda türleri arasındaki fiyat farklılıklarını incelemek ve makine öğrenmesi yöntemleriyle gecelik ilan fiyatlarını tahmin etmek amacıyla geliştirilmiştir.

Proje kapsamında veri analizi, veri temizleme, veri ambarı oluşturma, ETL süreçleri, veri modelleme, Power BI görselleştirme ve makine öğrenmesi çalışmaları gerçekleştirilmiştir.

## Kullanılan Teknolojiler

- Python
- Pandas ve NumPy
- Scikit-learn
- DuckDB
- dbt Core
- dbt-duckdb
- Joblib
- Git ve GitHub
- Git LFS
- Power BI Desktop
- Jupyter Notebook
- Streamlit

## Veri Seti

Projede Kaggle üzerinden alınan New York City Airbnb Open Data veri seti kullanılmıştır.

- Veri kaynağı: [Kaggle - New York City Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)
- Dosya adı: `AB_NYC_2019.csv`
- Toplam kayıt: 48.895
- Toplam sütun: 16
- Veri yılı: 2019

## Veri İnceleme ve Temizleme

Python, Pandas ve NumPy kullanılarak veri setinin genel yapısı incelenmiş ve veri kalitesi değerlendirilmiştir.

Gerçekleştirilen çalışmalar:

- Veri setinin satır ve sütun yapısının incelenmesi.
- Eksik değerlerin sayısının ve oranının hesaplanması.
- Yinelenen kayıtların kontrol edilmesi.
- Sıfır, negatif ve olağan dışı fiyat değerlerinin incelenmesi.
- Minimum konaklama sürelerinin değerlendirilmesi.
- Enlem ve boylam bilgilerinin kontrol edilmesi.
- Oda türü ve mahalle bilgilerinin analiz edilmesi.
- Yorum ve müsaitlik bilgilerinin incelenmesi.

Veri incelemesinde tespit edilen sorunlar değerlendirilmiş, kesin hata olduğu doğrulanamayan kayıtların gereksiz yere silinmemesine dikkat edilmiştir.

Veri temizleme çalışması `airbnb_veri_temizleme.ipynb` dosyasında bulunmaktadır.

## Veri Ambarı ve dbt Çalışmaları

Verilerin düzenlenmesi, dönüştürülmesi ve analizlere hazır hale getirilmesi amacıyla DuckDB ve dbt kullanılmıştır.

### Staging Model

`stg_airbnb_listings`

- Ham CSV verisini okur.
- Veri tiplerini düzenler.
- Metin alanlarını temizler.
- Boş metinleri NULL değerlerine dönüştürür.
- Tarih ve sayısal alanları uygun veri tiplerine dönüştürür.

### Mart Modelleri

**mart_neighborhood_prices**

- Mahallelere göre ilan sayılarını hesaplar.
- Ortalama, minimum ve maksimum fiyatları analiz eder.

**mart_room_type_analysis**

- Oda türlerine göre ilan sayılarını ve ortalama fiyatları karşılaştırır.
- Minimum konaklama ve müsaitlik bilgilerini analiz eder.

**mart_dashboard_listings**

- Her ilanı ayrı bir satırda tutar.
- Mahalle, oda türü, fiyat, yorum ve müsaitlik bilgilerini içerir.
- Enlem ve boylam bilgilerini de içererek makine öğrenmesi çalışmalarına veri sağlar.

**mart_host_analysis**

- Ev sahiplerine göre ilan sayılarını ve fiyatları analiz eder.
- Ev sahibi performansını yorum ve müsaitlik bilgileriyle değerlendirir.

**mart_availability_analysis**

- Bölge ve oda türüne göre müsaitlik durumlarını analiz eder.

**mart_neighborhood_room_type_analysis**

- Mahalle ve oda türüne göre ilan sayılarını ve fiyatları karşılaştırır.

## Veri Testleri ve dbt Dokümantasyonu

Verilerin doğruluğunu ve tutarlılığını kontrol etmek amacıyla dbt testleri hazırlanmıştır.

Uygulanan kontroller:

- İlan numaralarının benzersiz olması.
- Zorunlu alanların boş olmaması.
- Oda türlerinin belirlenen değerlerden oluşması.
- Enlem ve boylam değerlerinin geçerli aralıklarda olması.

Son başarılı dbt çalıştırmasında:

| Durum | Sayı |
|---|---:|
| PASS | 17 |
| WARN | 0 |
| ERROR | 0 |
| SKIP | 0 |

dbt Docs kullanılarak modeller ve veri akışı için dokümantasyon oluşturulmuştur.

## Power BI Dashboard

dbt mart modellerinden oluşturulan CSV dosyaları kullanılarak Power BI Desktop üzerinde etkileşimli bir dashboard hazırlanmıştır.

### KPI Göstergeleri

- Toplam Airbnb ilan sayısı.
- Ortalama gecelik fiyat.
- Ortalama minimum konaklama süresi.
- Bölgeye göre fiyat göstergeleri.
- Oda türüne göre fiyat ve ilan sayısı göstergeleri.

### Dashboard Grafikleri

- Mahallelere göre ortalama Airbnb fiyatları.
- Oda türlerine göre ortalama Airbnb fiyatları.
- Bölgelere göre Airbnb ilan dağılımı.

### Filtreler

- Mahalle grubu (`neighbourhood_group`).
- Oda türü (`room_type`).

### Kullanılan CSV Dosyaları

- `mart_dashboard_listings.csv`
- `mart_neighborhood_prices.csv`
- `mart_room_type_analysis.csv`
- `mart_host_analysis.csv`
- `mart_availability_analysis.csv`
- `mart_neighborhood_room_type_analysis.csv`

Power BI rapor dosyası:

`Airbnb_Veri_Analizi.pbix`

## Makine Öğrenmesi ve Fiyat Tahmini

New York Airbnb ilanlarının gecelik fiyatlarını tahmin etmek amacıyla makine öğrenmesi çalışması gerçekleştirilmiştir.

### Modelleme Problemi

Tahmin problemi, Airbnb ilanlarının özelliklerinden yararlanarak gecelik fiyatın tahmin edilmesi şeklinde tanımlanmıştır.

- Hedef değişken: `price`
- Veri kaynağı: DuckDB içerisindeki `mart_dashboard_listings` tablosu.
- Kullanılan kayıt sayısı: 48.884.

### Kullanılan Özellikler

- Mahalle grubu.
- Mahalle.
- Enlem ve boylam.
- Oda türü.
- Minimum konaklama süresi.
- Yorum sayısı.
- Aylık yorum sayısı.
- Ev sahibinin toplam ilan sayısı.
- Yıllık müsaitlik.

### Veri Ön İşleme ve Özellik Mühendisliği

- Eğitim ve test verileri %80 ve %20 oranında ayrılmıştır.
- Eksik sayısal değerler medyan ile doldurulmuştur.
- Kategorik değişkenlere One-Hot Encoding uygulanmıştır.
- Fiyat değişkenine logaritmik dönüşüm uygulanmıştır.
- K-Means algoritmasıyla coğrafi konumlar 10 kümeye ayrılmıştır.

### Kullanılan Algoritmalar

Üç farklı makine öğrenmesi algoritması karşılaştırılmıştır:

- Linear Regression
- Decision Tree
- Random Forest

Random Forest algoritması farklı parametrelerle test edilmiş ve modeller MAE, RMSE ve R² metrikleri üzerinden değerlendirilmiştir.

### Model Performansı

Seçilen Random Forest modelinin test sonuçları:

| Performans metriği | Sonuç |
|---|---:|
| MAE | 55,83 $ |
| RMSE | 177,03 $ |
| R² | 0,2172 |

Ayrıca aykırı fiyat değerlerinin model performansına etkisi incelenmiş, gerçek ve tahmin edilen fiyatlar karşılaştırılmıştır.

### Modelin Kaydedilmesi

Eğitilmiş model ve veri dönüştürme bileşenleri Joblib kullanılarak kaydedilmiştir.

Model dosyası:

`machine_learning/airbnb_model.pkl`

Yaklaşık 220 MB boyutundaki model dosyası, GitHub'a Git LFS (Large File Storage) kullanılarak yüklenmiştir.

## Proje Dosya Yapısı

```text
airbnb_dbt/
│
├── data/
│   └── AB_NYC_2019.csv
│
├── machine_learning/
│   ├── model_tests.py
│   ├── airbnb_model.pkl
│   ├── airbnb_tahmin_sonuclari.csv
│   ├── gercek_tahmin_karsilastirmasi.png
│   └── tahmin_hata_dagilimi.png
│
├── models/
│   ├── staging/
│   │   ├── stg_airbnb_listings.sql
│   │   └── schema.yml
│   │
│   └── marts/
│       ├── mart_availability_analysis.sql
│       ├── mart_dashboard_listings.sql
│       ├── mart_host_analysis.sql
│       ├── mart_neighborhood_prices.sql
│       ├── mart_neighborhood_room_type_analysis.sql
│       └── mart_room_type_analysis.sql
│
├── powerbi_data/
│   ├── mart_availability_analysis.csv
│   ├── mart_dashboard_listings.csv
│   ├── mart_host_analysis.csv
│   ├── mart_neighborhood_prices.csv
│   ├── mart_neighborhood_room_type_analysis.csv
│   └── mart_room_type_analysis.csv
│
├── tests/
│   └── valid_airbnb_coordinates.sql
│
├── airbnb_veri_temizleme.ipynb
├── Airbnb_Veri_Analizi.pbix
├── app.py
├── requirements.txt
├── dbt_project.yml
├── README.md
└── .gitignore
```

## GitHub

Proje dosyaları GitHub üzerinde tutulmaktadır.

- Proje kodları ve SQL modelleri depoya yüklenmiştir.
- Power BI raporu ve ilgili CSV dosyaları eklenmiştir.
- Makine öğrenmesi kodu ve tahmin sonuçları yüklenmiştir.
- Büyük boyutlu model dosyası Git LFS ile yönetilmektedir.

GitHub deposu:

[New York Airbnb Veri Analizi](https://github.com/islamblt/airbnb-veri-analizi)

## Streamlit Arayüzü ve Airbnb Fiyat Tahmini

Proje kapsamında, eğitilmiş makine öğrenmesi modelinin kullanıcılar tarafından etkileşimli şekilde kullanılabilmesi için Streamlit tabanlı bir web arayüzü geliştirilmiştir.

### Uygulama Özellikleri

- Veri setine ait genel istatistiklerin görüntülenmesi.
- Bölge, mahalle ve oda türü seçimi.
- İlan özelliklerinin kullanıcı tarafından girilmesi.
- K-Means algoritmasıyla elde edilen konum kümesinin tahmin sürecinde kullanılması.
- Random Forest modeli ile tahmini gecelik fiyat hesaplanması.
- Tahmin sonucunun kompakt bir fiyat kartında gösterilmesi.
- Oda türlerine ve bölgelere göre ilan dağılımlarının görselleştirilmesi.
- Airbnb fiyat dağılımının grafiklerle incelenmesi.
- Veri setinin uygulama üzerinden görüntülenmesi.

### Uygulama Bağımlılıkları ve Çalıştırma

Uygulamanın farklı bilgisayarlarda ve sunucu ortamlarında çalışabilmesi için gerekli Python kütüphaneleri `requirements.txt` dosyasında tanımlanmıştır. Kütüphane sürümleri de bu dosyada sabitlenmiştir.

Gerekli kütüphaneleri yüklemek için:

```bash
pip install -r requirements.txt
```

Streamlit uygulamasını başlatmak için:

```bash
streamlit run app.py
```

### Uygulama Dosyaları

- `app.py`: Streamlit uygulamasının kaynak kodu.
- `requirements.txt`: Gerekli Python kütüphanelerini ve sürümlerini tanımlar.
- `machine_learning/airbnb_model.pkl`: Fiyat tahmininde kullanılan eğitilmiş model.