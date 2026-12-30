# New York Airbnb Veri Analizi ve Fiyat Tahmini

## Proje Hakkında

Bu proje, New York City Airbnb ilanlarının fiyatlarını ve özelliklerini analiz etmek, mahalleler ve oda türleri arasındaki fiyat farklılıklarını incelemek ve makine öğrenmesi yöntemleriyle gecelik ilan fiyatlarını tahmin etmek amacıyla geliştirilmiştir.

Proje kapsamında veri analizi, veri temizleme, veri ambarı oluşturma, ETL süreçleri, veri dönüştürme, Power BI görselleştirme ve makine öğrenmesi çalışmaları gerçekleştirilmiştir.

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

Projede Kaggle üzerinden alınan New York City Airbnb açık veri seti kullanılmıştır.

- Veri kaynağı: Kaggle - New York City Airbnb Açık Verileri
- Dosya adı: `AB_NYC_2019.csv`
- Toplam kayıt: 48.895
- Toplam sütun: 16
- Veri yılı: 2019

## Veri İnceleme ve Temizleme

Python, Pandas ve NumPy kullanılarak veri setinin genel yapısı incelenmiş ve veri kalitesi değerlendirilmiştir.

Gerçekleştirilen çalışmalar:

- Veri kümesinin satır ve sütun yapısının incelenmesi.
- Eksik değerlerin miktarının ve ayrıntılarının gösterilmesi.
- Yinelenen kayıtların kontrol edilmesi.
- Sıfır, negatif ve olağan dışı fiyat değerlerinin incelenmesi.
- Minimum konaklama sürelerinin değerlendirilmesi.
- Enlem ve boylam bilgilerinin kontrol edilmesi.
- Oda türü ve mahalle bilgilerinin analizi.
- Yorum ve müsaitlik bilgilerinin incelenmesi.

Veri incelemesinde tespit edilen sorunlar değerlendirilmiş, hatalı olduğu kesin olarak doğrulanamayan kayıtların gereksiz yere silinmemesine dikkat edilmiştir.

Veri inceleme ve temizleme çalışması `airbnb_veri_temizleme.ipynb` dosyasında bulunmaktadır.

## Veri Ambarı ve dbt Çalışmaları

Verilerin düzenlenmesi, dönüştürülmesi ve analizlere hazır hale getirilmesi amacıyla DuckDB ve dbt kullanılmıştır.

### Hazırlık Modeli

`stg_airbnb_listings`

- Ham CSV verisini okur.
- Veri tiplerini düzenler.
- Metin alanlarını temizler.
- Boş metinleri NULL değerlerine dönüştürür.
- Tarih ve sayısal alanların uygun veri tiplerine dönüştürülmesini sağlar.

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
- Enlem ve boylam bilgilerini sağlayarak makine öğrenmesi çalışmalarında konum verilerinin kullanılmasına yardımcı olur.

**mart_host_analysis**

- Ev sahiplerine göre ilan sayılarını ve fiyatlarını analiz eder.
- Ev sahiplerinin yorum ve müsaitlik bilgileriyle birlikte değerlendirilmesini sağlar.

**mart_availability_analysis**

- Bölge ve oda türüne göre müsaitlik durumlarını analiz eder.

**mart_neighborhood_room_type_analysis**

- Mahalle ve oda türüne göre ilan sayılarını ve fiyatları karşılaştırır.

## Veri Testleri ve dbt Dokümantasyonu

Verilerin doğruluğunu kontrol etmek amacıyla dbt testleri yapılmıştır.

Uygulanan kontroller:

- İlan numaralarının benzersiz olması.
- Gerekli alanların boş olmaması.
- Oda türlerinin tanımlanan değerler arasında bulunması.
- Enlem ve boylam değerlerinin geçerli aralıklarda olması.

Son başarılı dbt çalıştırmasında:

| Durum | Sayı |
|---|---:|
| GEÇ | 17 |
| UYARI | 0 |
| HATA | 0 |
| ATLA | 0 |

dbt Docs aracılığıyla modeller ve veri alanları için dokümantasyon oluşturulmuştur.

## Power BI Kontrol Paneli

dbt mart modellerinden alınan CSV dosyaları kullanılarak Power BI Desktop üzerinde etkileşimli bir kontrol paneli oluşturulmuştur.

### KPI Göstergeleri

- Toplam Airbnb ilan sayısı.
- Ortalama gecelik fiyat.
- Ortalama konaklama süresi.
- Bölgelere göre fiyat karşılaştırmaları.
- Oda türlerine göre fiyat ve ilan sayısı.

### Kontrol Paneli Grafikleri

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

Tahmin problemi, Airbnb ilanlarının özelliklerinden yararlanılarak gecelik fiyatın tahmin edilmesi şeklinde ele alınmıştır.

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
- K-Means yöntemiyle konumlar 10 kümeye ayrılmıştır.

### Kullanılan Algoritmalar

Üç farklı makine öğrenmesi algoritması karşılaştırılmıştır:

- Doğrusal Regresyon.
- Karar Ağacı.
- Rastgele Orman (Random Forest).

Random Forest modeli farklı parametrelerle test edilmiş ve modeller MAE, RMSE ve R² metrikleri üzerinden değerlendirilmiştir.

### Model Performansı

Seçilen Rastgele Orman modelinin test sonuçları:

| Performans metriği | Sonuç |
|---|---:|
| MAE | 55,83 $ |
| RMSE | 177,03 $ |
| R² | 0,2172 |

Ayrıca aykırı fiyat değerlerinin model performansına etkisi incelenmiş, gerçek ve tahmin edilen fiyatlar karşılaştırılmıştır.

### Modelin Kaydedilmesi

Eğitilmiş model ve dönüştürme bileşenleri Joblib kullanılarak kaydedilmiştir.

Model dosyası:

`machine_learning/airbnb_model.pkl`

Yaklaşık 220 MB boyutundaki model dosyası, GitHub'a Git LFS (Büyük Dosya Depolama) aracılığıyla yüklenmiştir.

## Proje Dosyası Yapısı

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

Proje dosyaları GitHub üzerinde yönetilmektedir.

- Proje kodları ve SQL modelleri depoya yüklenmiştir.
- Power BI raporu ve ilgili CSV dosyaları eklenmiştir.
- Makine öğrenmesi kodu ve tahmin sonuçları yüklenmiştir.
- Büyük boyutlu model dosyası Git LFS ile yönetilmektedir.
- Streamlit uygulamasında yapılan geliştirmeler ayrı bir Git dalında hazırlanmış ve Pull Request üzerinden ana projeye aktarılmak üzere sunulmuştur.

GitHub projesi:

[New York Airbnb Veri Analizi ve Fiyat Tahmini](https://github.com/islamblt/airbnb-veri-analizi)

## Streamlit Arayüzü ve Airbnb Fiyat Tahmini

Proje kapsamında, geliştirilen makine öğrenmesi modelinin kullanıcılar tarafından etkileşimli şekilde kullanılabilmesi için Streamlit tabanlı bir web uygulaması hazırlanmıştır.

Uygulama, veri setine ait genel bilgileri görüntülemenin yanında kullanıcıların kendi ilan özelliklerini girerek gecelik fiyat tahmini almasına imkân sağlamaktadır.

### Uygulama Özellikleri

- Veri setine ait genel istatistiklerin görüntülenmesi.
- Bölge, mahalle ve oda türü seçimi.
- İlan özelliklerinin kullanıcı tarafından girilmesi.
- K-Means uygulamasıyla elde edilen konum kümesinin tahmin sürecinde kullanılması.
- Rastgele Orman modeli ile gecelik fiyat tahmini yapılması.
- Tahmin sonucunun kompakt bir fiyat kartında gösterilmesi.
- Oda türlerine ve bölgelere göre ilan dağılımlarının görsel olarak incelenmesi.
- Airbnb ilanlarının fiyat durumlarının ayrıntılı olarak incelenmesi.
- Veri setinin uygulama üzerinden görüntülenmesi.

### Makine Öğrenmesi Modelinin Uygulamaya Entegrasyonu

Eğitilmiş Random Forest modeli Joblib kullanılarak Streamlit uygulamasına entegre edilmiştir.

- Uygulama başlatıldığında kayıtlı model yüklenmektedir.
- Kullanıcının girdiği ilan özellikleri tahmin sürecine aktarılmaktadır.
- Girilen bilgiler modelin beklediği veri yapısına uygun şekilde işlenmektedir.
- Model tarafından üretilen tahmin sonucu kullanıcıya gösterilmektedir.
- Tahmin sonucu uygulama içerisinde fiyat kartı üzerinden görüntülenmektedir.

### Tahmin İşlemlerinin Test Edilmesi ve Hata Kontrolleri

Uygulamanın tahmin işlemleri farklı kullanıcı girişleriyle test edilmiştir.

Gerçekleştirilen kontroller:

- Farklı ilan özellikleri girilerek tahmin sonuçlarının kontrol edilmesi.
- Enlem ve boylam bilgilerinin eksik olması durumunun kontrol edilmesi.
- Tahmin sırasında oluşabilecek hataların kontrol edilmesi.
- Modelden dönen tahmin değerinin geçerli olup olmadığının kontrol edilmesi.
- Sıfır veya negatif fiyat gibi geçersiz tahmin sonuçlarının kullanıcıya gösterilmesinin engellenmesi.

Tahmin işlemleri sırasında oluşabilecek hatalar için hata yakalama mekanizması eklenmiştir. Böylece uygulamanın beklenmeyen girişlerde daha kontrollü çalışması sağlanmıştır.

### Uygulamanın Yayınlanması

Streamlit uygulaması, kullanıcıların yerel bilgisayarlarında kurulum yapmadan erişebilmesi amacıyla Streamlit Community Cloud üzerinden yayınlanacak şekilde hazırlanmıştır.

Yayınlanan uygulamaya aşağıdaki bağlantı üzerinden erişilebilir:

**Canlı uygulama:** [Airbnb Fiyat Tahmini Uygulaması](https://airbnb-fiyat-tahmini.streamlit.app/)

Uygulamanın GitHub deposuyla bağlantılı olarak çalışması ve gerekli Python bağımlılıklarının `requirements.txt` dosyası üzerinden yüklenmesi planlanmıştır.

## Uygulama Bağımlılıkları ve Çalıştırma

Uygulamanın farklı bilgisayarlarda ve sunucu ortamlarında çalışabilmesi için gerekli Python modülleri `requirements.txt` dosyasında belirtilmiştir.

Gerekli kütüphaneleri yüklemek için:

```bash
pip install -r requirements.txt
```

Streamlit uygulamasını başlatmak için:

```bash
streamlit run app.py
```

## Uygulama Dosyaları

- `app.py`: Streamlit uygulamasının kaynak kodu.
- `requirements.txt`: Gerekli Python kütüphanelerini ve sürümlerini içerir.
- `machine_learning/airbnb_model.pkl`: Fiyat tahmininde kullanılan eğitilmiş Random Forest modelini içerir.
