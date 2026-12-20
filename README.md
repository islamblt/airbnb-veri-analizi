# New York Airbnb Veri Analizi ve Makine Öğrenmesi

## Proje Hakkında

Bu proje, New York City Airbnb ilanlarının fiyatlarını ve özelliklerini analiz etmek amacıyla hazırlanmıştır.

Projenin temel amacı, Airbnb ilan fiyatlarının mahallelere, bölgelere ve oda türlerine göre nasıl değiştiğini incelemek, veri analizi sonuçlarını görselleştirmek ve makine öğrenmesi yöntemleriyle ilan fiyatlarını tahmin etmektir.

Proje kapsamında Python, DuckDB, dbt ve Power BI teknolojileri kullanılmıştır.

## Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Scikit-learn
- DuckDB
- dbt Core
- dbt-duckdb
- Jupyter Notebook
- Git
- GitHub
- Power BI Desktop
- SQL

## Veri Seti

Projede Kaggle üzerinden alınan New York City Airbnb Open Data veri seti kullanılmıştır.

- **Veri kaynağı:** [Kaggle - New York City Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)
- **Dosya adı:** `AB_NYC_2019.csv`
- **Satır sayısı:** 48.895
- **Sütun sayısı:** 16
- **Veri yılı:** 2019

## Proje Yapısı

```text
airbnb_dbt/
│
├── data/
│   └── AB_NYC_2019.csv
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
├── tests/
│   ├── valid_airbnb_coordinates.sql
│   └── .gitkeep
│
├── powerbi_data/
│   ├── mart_availability_analysis.csv
│   ├── mart_dashboard_listings.csv
│   ├── mart_host_analysis.csv
│   ├── mart_neighborhood_prices.csv
│   ├── mart_neighborhood_room_type_analysis.csv
│   └── mart_room_type_analysis.csv
│
├── machine_learning/
│   ├── model_tests.py
│   ├── airbnb_tahmin_sonuclari.csv
│   ├── gercek_tahmin_karsilastirmasi.png
│   └── tahmin_hata_dagilimi.png
│
├── airbnb_veri_temizleme.ipynb
├── Airbnb_Veri_Analizi.pbix
├── dbt_project.yml
├── README.md
└── .gitignore
```

## Veri İnceleme ve Temizleme

Projeye Python, Pandas ve NumPy kullanılarak hazırlanan `airbnb_veri_temizleme.ipynb` dosyası eklenmiştir.

Bu çalışmada:

- Veri setinin genel yapısı ve sütunları incelenmiştir.
- Eksik verilerin sayısı ve oranı kontrol edilmiştir.
- Yinelenen kayıtlar araştırılmıştır.
- Sıfır, negatif ve olağan dışı fiyat değerleri incelenmiştir.
- Minimum konaklama süreleri değerlendirilmiştir.
- Enlem ve boylam bilgilerinin geçerliliği kontrol edilmiştir.
- Oda türleri ve bölge bilgileri incelenmiştir.
- Yorum sayıları, yorum tarihleri ve müsaitlik bilgileri değerlendirilmiştir.
- Eksik ilan ve ev sahibi bilgileri kontrol edilmiştir.

**Veri incelemesi sonucunda elde edilen bulgular:**

| Kontrol | Sonuç |
|---|---:|
| Toplam kayıt | 48.895 |
| Toplam sütun | 16 |
| Eksik ilan adı | 16 |
| Eksik ev sahibi adı | 21 |
| Eksik son yorum tarihi | 10.052 |
| Eksik aylık yorum sayısı | 10.052 |
| Yinelenen kayıt | 0 |
| Sıfır fiyatlı ilan | 11 |
| 365 günden fazla minimum gece | 14 |
| Geçersiz koordinat | 0 |

İnceleme sonucunda eksik ve olağan dışı değerler değerlendirilmiş, kesin hata olduğu doğrulanamayan kayıtların gereksiz yere silinmemesine karar verilmiştir.

## Veri İşleme ve Dönüştürme

Verilerin temizlenmesi ve analiz için hazırlanması amacıyla dbt kullanılmıştır.

### Staging Model

**stg_airbnb_listings**

- Ham CSV verisini okur.
- Sütunların veri tiplerini düzenler.
- Metin alanlarındaki gereksiz boşlukları temizler.
- Boş metinleri NULL değerine dönüştürür.
- Tarih ve sayısal alanları uygun veri tiplerine dönüştürür.

### Mart Modelleri

**mart_neighborhood_prices**

- Mahallelere göre toplam ilan sayısını hesaplar.
- Ortalama gecelik fiyatı hesaplar.
- Minimum ve maksimum fiyatları gösterir.

**mart_room_type_analysis**

- Oda türlerine göre toplam ilan sayısını hesaplar.
- Ortalama gecelik fiyatı karşılaştırır.
- Ortalama minimum konaklama süresini hesaplar.
- Ortalama müsaitlik günlerini hesaplar.
- Toplam yorum sayılarını gösterir.

**mart_dashboard_listings**

- Her Airbnb ilanını ayrı bir satırda tutar.
- İlanların mahalle ve oda türü bilgilerini içerir.
- Gecelik fiyat ve minimum konaklama süresini gösterir.
- Yorum sayısı ve müsaitlik bilgilerini içerir.
- Power BI dashboard üzerinde KPI, grafik ve filtre oluşturulmasını destekler.

**mart_host_analysis**

- Ev sahiplerine göre toplam ilan sayılarını hesaplar.
- Ev sahiplerinin ilanlarının ortalama, minimum ve maksimum fiyatlarını gösterir.
- Ev sahiplerinin toplam yorum sayılarını hesaplar.
- Ortalama müsaitlik günlerini analiz eder.

**mart_availability_analysis**

- Bölge ve oda türüne göre ilan sayılarını hesaplar.
- Ortalama müsait günleri gösterir.
- Minimum ve maksimum müsaitlik günlerini karşılaştırır.
- Yıllık müsaitlik oranını hesaplar.

**mart_neighborhood_room_type_analysis**

- Mahalle ve oda türüne göre ilan sayılarını hesaplar.
- Ortalama ve medyan fiyatları karşılaştırır.
- Ortalama minimum konaklama süresini gösterir.
- Toplam yorum sayılarını ve ortalama müsaitlik günlerini analiz eder.

## Veri Testleri

Verilerin doğruluğunu ve tutarlılığını kontrol etmek amacıyla dbt testleri oluşturulmuştur.

Uygulanan testler:

- İlan numaralarının benzersiz olması (`unique`).
- İlan numaralarının boş olmaması (`not_null`).
- Mahalle bilgilerinin boş olmaması (`not_null`).
- Fiyat bilgilerinin boş olmaması (`not_null`).
- Enlem ve boylam bilgilerinin boş olmaması (`not_null`).
- Oda türlerinin boş olmaması (`not_null`).
- Oda türlerinin belirlenen değerlerden oluşması (`accepted_values`).
- Minimum konaklama süresinin boş olmaması (`not_null`).
- Enlem ve boylam değerlerinin geçerli koordinat aralıklarında olması.

Test sonuçları dbt çalıştırma çıktıları üzerinden kontrol edilmiştir.

## dbt Dokümantasyonu ve Proje Kontrolü

- Modeller için açıklamalar eklenmiştir.
- dbt Docs oluşturulmuştur.
- Modeller ve veri akışı dokümantasyon üzerinden görüntülenmiştir.
- `dbt build` komutu ile modellerin ve testlerin çalıştırılması sağlanmıştır.

**Model sayısı: 7**

- 1 Staging modeli
- 6 Mart modeli

## Power BI Dashboard

Proje kapsamında, dbt ile hazırlanan mart modelleri kullanılarak Power BI Desktop üzerinde etkileşimli bir dashboard oluşturulmuştur.

### Dashboard İçeriği

- Toplam Airbnb ilan sayısı KPI göstergesi.
- Ortalama gecelik fiyat KPI göstergesi.
- Ortalama minimum konaklama süresi KPI göstergesi.
- Bölgeye göre fiyat karşılaştırmaları.
- Oda türlerine göre ortalama fiyat karşılaştırmaları.
- Oda türlerine göre ilan sayıları.
- Mahalle gruplarına göre filtreleme (`neighbourhood_group`).
- Oda türlerine göre filtreleme (`room_type`).

### Dashboard Grafikleri

**Mahallelere Göre Ortalama Airbnb Fiyatları**

New York mahallelerindeki Airbnb ilanlarının ortalama gecelik fiyatlarını karşılaştırır.

**Oda Türlerine Göre Ortalama Airbnb Fiyatları**

Entire home/apt, Private room ve Shared room kategorilerindeki ortalama gecelik fiyatları karşılaştırır.

**Bölgelere Göre Airbnb İlan Dağılımı**

Bronx, Brooklyn, Manhattan, Queens ve Staten Island bölgelerindeki Airbnb ilanlarının dağılımını gösterir.

### Kullanılan Veri Dosyaları

- `mart_dashboard_listings.csv`
- `mart_neighborhood_prices.csv`
- `mart_room_type_analysis.csv`
- `mart_host_analysis.csv`
- `mart_availability_analysis.csv`
- `mart_neighborhood_room_type_analysis.csv`

**Dashboard dosyası:** `Airbnb_Veri_Analizi.pbix`

## Makine Öğrenmesi ile Airbnb Fiyat Tahmini

Projenin makine öğrenmesi aşamasında, Airbnb ilanlarının özelliklerinden yararlanılarak gecelik fiyat tahmini yapılmıştır.

Çalışma Python ve Scikit-learn kütüphanesi kullanılarak gerçekleştirilmiştir.

### Kullanılan Özellikler

Model eğitiminde aşağıdaki değişkenler kullanılmıştır:

- neighbourhood_group
- neighbourhood
- latitude
- longitude
- room_type
- minimum_nights
- number_of_reviews
- reviews_per_month
- calculated_host_listings_count
- availability_365

Tahmin edilmek istenen değişken `price` olarak belirlenmiştir.

### Veri Ön İşleme

- Sıfır fiyatlı ilanlar model verisinden çıkarılmıştır.
- Eksik `reviews_per_month` değerleri 0 ile doldurulmuştur.
- Sayısal değişkenlerde eksik değerler için medyan yöntemi kullanılmıştır.
- Kategorik değişkenler One-Hot Encoding yöntemiyle sayısal verilere dönüştürülmüştür.
- Fiyat değişkenindeki yüksek değer farklılıklarını azaltmak amacıyla `log1p` dönüşümü uygulanmıştır.
- Veriler %80 eğitim ve %20 test olacak şekilde ayrılmıştır.

### Konum Kümeleme

K-Means algoritması kullanılarak ilanların coğrafi konumları 10 kümeye ayrılmıştır.

Kümeleme işlemi yalnızca eğitim verisi üzerinden öğrenilmiş, test verileri ise öğrenilen kümelere yerleştirilmiştir.

Böylece test verisinin model eğitimini etkilemesinin önüne geçilmiştir.

### Denenen Algoritmalar

Fiyat tahmini için üç farklı makine öğrenmesi algoritması değerlendirilmiştir:

- Linear Regression
- Decision Tree
- Random Forest

Yapılan karşılaştırmalar sonucunda Random Forest modeli en uygun model olarak seçilmiştir.

Ayrıca Random Forest modelinin farklı parametreleri ve yüksek fiyatlı ilanların model performansına etkisi incelenmiştir.

### Model Performans Sonuçları

Son Random Forest modelinin test verisi üzerindeki sonuçları:

| Değerlendirme Ölçütü | Sonuç |
|---|---:|
| MAE | 55,83 $ |
| RMSE | 177,03 $ |
| R² | 0,2172 |

**Değerlendirme ölçütlerinin anlamları:**

- **MAE (Mean Absolute Error):** Tahmin edilen fiyatlar ile gerçek fiyatlar arasındaki ortalama mutlak farkı gösterir.
- **RMSE (Root Mean Squared Error):** Büyük tahmin hatalarına daha fazla ağırlık veren hata ölçütüdür.
- **R² (Determination Coefficient):** Modelin fiyatlardaki değişimin ne kadarını açıklayabildiğini gösterir.

Modelin R² değeri yaklaşık 0,2172 olup fiyat değişkenliğinin %21,72'sini açıklamaktadır.

### Aykırı Değer Analizi

Fiyat değişkeninin yüzde 99'luk dilim değeri 799 dolar olarak belirlenmiştir.

Bu sınır kullanılarak yüksek fiyatlı ilanların model performansına etkisi incelenmiştir.

İki farklı eğitim senaryosu karşılaştırılmıştır:

- Bütün eğitim verileriyle eğitilen Random Forest modeli.
- 799 dolar üzerindeki eğitim ilanları çıkarılarak eğitilen Random Forest modeli.

Karşılaştırma sonucunda yüksek fiyatlı ilanların çıkarılması MAE değerinde küçük bir iyileşme sağlarken RMSE ve R² değerlerinde olumsuz sonuç oluşturmuştur.

Bu nedenle nihai modelde bütün eğitim verilerinin kullanılması tercih edilmiştir.

### Tahmin Sonuçlarının İncelenmesi

Test verisindeki 9.777 ilan için gerçek ve tahmin edilen fiyatlar karşılaştırılmıştır.

Tahmin sonuçları aşağıdaki dosyaya kaydedilmiştir:

`machine_learning/airbnb_tahmin_sonuclari.csv`

Dosyada bulunan sütunlar:

- Gerçek Fiyat
- Tahmin Edilen Fiyat
- Hata

Ayrıca gerçek fiyatlar ile tahmin edilen fiyatların karşılaştırılması ve tahmin hatalarının dağılımı grafiklerle incelenmiştir.

Kullanılan grafik dosyaları:

- `gercek_tahmin_karsilastirmasi.png`
- `tahmin_hata_dagilimi.png`

### Makine Öğrenmesi Sonuçlarının Değerlendirilmesi

Random Forest modeli, diğer denenen algoritmalara kıyasla daha iyi sonuç vermiştir.

Bununla birlikte modelin tahmin performansı tüm fiyat aralıklarında aynı değildir. Özellikle yüksek fiyatlı ilanlarda tahmin hataları artmaktadır.

Bu durum, veri setindeki fiyat dağılımının dengesizliği ve yüksek fiyatlı ilanların özelliklerinin farklılaşmasıyla ilişkili olabilir.

Sonuç olarak model, Airbnb fiyatlarını tahmin etmek için uygulanabilir bir başlangıç çalışması sunmakta ancak daha yüksek doğruluk için ek özelliklere ve geliştirmelere ihtiyaç duymaktadır.

## GitHub

- GitHub üzerinde proje deposu oluşturulmuştur.
- Proje dosyaları GitHub'a yüklenmiştir.
- Takım arkadaşlarına depo erişimi verilmiştir.
- Power BI raporu ve CSV dosyaları depoya eklenmiştir.
- Makine öğrenmesi kodları ve tahmin sonuçları depoya eklenmiştir.

## Genel Sonuç

Bu projede New York City Airbnb ilanları veri analizi, veri ambarı oluşturma, görselleştirme ve makine öğrenmesi aşamalarından geçirilmiştir.

Python ile veri inceleme ve temizleme çalışmaları gerçekleştirilmiş, DuckDB ve dbt kullanılarak veri modelleri oluşturulmuş, Power BI ile etkileşimli dashboard hazırlanmıştır.

Son aşamada Scikit-learn kullanılarak farklı makine öğrenmesi algoritmaları denenmiş ve Random Forest modeliyle Airbnb ilan fiyatları tahmin edilmiştir.

Proje sonucunda hem Airbnb fiyatlarının bölgelere ve oda türlerine göre dağılımı incelenmiş hem de ilan özelliklerinden yararlanılarak fiyat tahmini yapılmıştır.
