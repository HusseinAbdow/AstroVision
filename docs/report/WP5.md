# WP5 — Kullanıcı Arayüzü ve Deneysel Değerlendirme

**Yazar:** Doğa  
**İlgili dosyalar:** `app.py`, `src/metrics.py`, `tests/test_wp5.py`,
`results/wp5/`

## Yöntemin amacı

Ortak işlem hattını kullanıcı arayüzüne bağlamak; görsel karşılaştırma,
histogram, temel istatistikler ve dışa aktarma sunmak.

## Kullanılan algoritmalar

- Önce/sonra ve ara aşama gösterimi.
- Histogram hesaplama.
- Temel görüntü istatistikleri.
- PNG dışa aktarma.

## Fonksiyonlar ve parametreler

```python
image_metrics(image) -> dict
```

| Anahtar | Açıklama |
|---|---|
| `mean` | Ortalama piksel değeri |
| `std` | Standart sapma |
| `dark_pct` | <=15 piksellerin yüzdesi |
| `saturated_pct` | >=250 piksellerin yüzdesi |
| `histogram` | 256 elemanlı liste |

## Deney görüntüleri

| Görüntü | İşlem hattı ayarları | Arayüz durumu |
|---|---|---|
| | | |

## Elde edilen gerçek sonuçlar

> Deneyler henüz yapılmadı. Bu bölüm gerçek ölçümlerle doldurulacaktır.

| Görüntü | Önce | Sonra | Not |
|---|---|---|---|
| | | | |

## Yöntem karşılaştırmaları

Farklı işlem hattı ayarlarının ölçümler ve görsel sonuç üzerindeki etkisi
karşılaştırılacaktır.

## Sınırlamalar

Karanlık ve doygun piksel yüzdeleri tek başına görsel kaliteyi kanıtlamaz.
DEMO/MOCK çıktıları gerçek deney sonucu olarak sunulmaz.

## Kaynaklar

- Streamlit belgeleri.
- Matplotlib histogram belgeleri.
- OpenCV görüntü istatistikleri.
