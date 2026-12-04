# WP1 — Görüntü Yükleme ve Ön İşleme

**Yazar:** Mohamed  
**İlgili dosyalar:** `src/input_image.py`, `tests/test_wp1.py`, `results/wp1/`

## Yöntemin amacı

FITS, PNG ve JPEG kaynaklarını ortak gri tonlu `uint8` biçimine dönüştürmek,
geçersiz pikselleri yönetmek ve işlemeye uygun metadata üretmek.

## Kullanılan algoritmalar

- FITS HDU seçimi ve iki boyutlu veri okuma.
- NaN/Inf ayrıştırması.
- Yüzdelik tabanlı normalizasyon (`lower`, `upper`).
- Gri tonlama ve orantılı yeniden boyutlandırma.

## Fonksiyonlar ve parametreler

```python
load_image(path, *, lower=0.5, upper=99.9, max_side=1024) -> (image, metadata)
```

| Parametre | Varsayılan | Açıklama |
|---|---|---|
| `lower` | 0.5 | Alt yüzdelik sınır |
| `upper` | 99.9 | Üst yüzdelik sınır |
| `max_side` | 1024 | En uzun kenar sınırı; `None` devre dışı |

## Deney görüntüleri

Gerçek FITS gözlemleri `data/raw/` altından salt okunur kullanılır. Sentetik
kalıcı görsel kullanılmaz.

| Görüntü | Boyut | Kaynak biçim |
|---|---|---|
| | | |

## Elde edilen gerçek sonuçlar

> Deneyler henüz yapılmadı. Bu bölüm gerçek ölçümlerle doldurulacaktır.

| Görüntü | Sınırlar | Geçersiz piksel | Çalışma boyutu | Gözlem |
|---|---|---|---|---|
| | | | | |

## Yöntem karşılaştırmaları

Farklı `lower`/`upper` sınırlarının kontrast ve kırpma üzerindeki etkisi
karşılaştırılacaktır.

## Sınırlamalar

Normalizasyon ve yeniden boyutlandırma bilgi kaybına yol açabilir; bilimsel
ölçüm için kullanılmaz.

## Kaynaklar

- Astropy FITS belgeleri.
- OpenCV görüntü okuma ve yeniden boyutlandırma belgeleri.
