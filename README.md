# Deprem Bölgelerinde Akıllı Afet Yönetimi

🌍 **Canlı Demo:** [Etkileşimli haritayı aç](https://abdux1.github.io/deprem-afet-yonetimi/)

Bu proje, 2010–2024 yılları arasında Türkiye ve çevresinde meydana gelen, büyüklüğü 4.5 ve üzeri depremleri analiz eder ve harita üzerinde görselleştirir.

## Özellikler

- USGS API üzerinden deprem verilerini çekme
- Verileri Pandas ile temizleme ve CSV olarak kaydetme
- Türkiye il sınırlarını (81 il) GeoJSON verisiyle gösterme
- Matplotlib ile statik harita
- Folium ile etkileşimli harita (konum, büyüklük ve tarih bilgisi)

## Dosya Yapısı

| Dosya | Açıklama |
|---|---|
| `main.py` | Tüm adımları sırayla çalıştırır |
| `fetch_data.py` | Verileri çeker ve temizler |
| `geo_utils.py` | İl sınırlarını indirir, doğrular ve yükler |
| `visualization.py` | Haritaları oluşturur |
| `tr.json` | Türkiye il sınırları |
| `cleaned_earthquake_data_turkey.csv` | Temizlenmiş deprem verisi |
| `earthquake_map_turkey_provinces_2010_2024.html` | Etkileşimli harita |
| `requirements.txt` | Gerekli kütüphaneler |

## Kurulum ve Çalıştırma

Python 3 gereklidir.

```bash
pip install -r requirements.txt
python main.py
```

Statik harita penceresi açılırsa, programın devam etmesi için pencereyi kapatın.

Sadece sonucu görmek için `earthquake_map_turkey_provinces_2010_2024.html` dosyasını tarayıcıda açın (internet bağlantısı gerekir).

## Renk Ölçeği (Etkileşimli Harita)

| Renk | Büyüklük (M) | Deprem sayısı |
|---|---|---|
| Sarı | 4.5 ≤ M ≤ 5.5 | 734 |
| Turuncu | 5.5 < M ≤ 7 | 44 |
| Kırmızı | M > 7 | 3 |

## Sonuçlar

- Toplam 781 deprem; yaklaşık 493’ü Türkiye il sınırları içinde, diğerleri denizlerde veya komşu ülkelerde.
- En büyük deprem: 6 Şubat 2023, Kahramanmaraş (M 7.8).

## Veri Kaynakları

- Deprem verileri: [USGS Earthquake Catalog](https://earthquake.usgs.gov/fdsnws/event/1/)
- İl sınırları: [turkey-geojson](https://github.com/ozdemirburak/turkey-geojson)
- Harita altlığı: Esri World Street Map

## Gelecek Çalışmalar

- İllere göre risk analizi
- Tahmine dayalı modüller
