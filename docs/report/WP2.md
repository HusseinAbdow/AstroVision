# WP2 — Gürültü Giderme ve Detay Koruma

**Yazar:** Fatima  
**İlgili dosyalar:** `src/denoise.py`, `tests/test_wp2.py`, `results/wp2/`

## Yöntemin amacı

Gürültüyü azaltırken yıldız ve ince yapı detaylarını koruyan filtreleri
uygulamak ve yöntemleri karşılaştırmak.

## Kullanılan algoritmalar

- Gaussian filtreleme.
- Medyan filtreleme.
- Bilateral filtreleme.
- `none` karşılaştırma seçeneği.
- İsteğe bağlı Sobel/Laplacian kenar analizi.

## Fonksiyonlar ve parametreler

```python
denoise(image, method='bilateral', **params) -> image
```

| Yöntem | Parametreler |
|---|---|
| `none` | - |
| `gaussian` | `ksize=3`, `sigma=0` |
| `median` | `ksize=3` |
| `bilateral` | `d=5`, `sigma_color=35`, `sigma_space=35` |

## Deney görüntüleri

| Görüntü | Yöntem | Parametreler |
|---|---|---|
| | | |

## Elde edilen gerçek sonuçlar

> Deneyler henüz yapılmadı. Bu bölüm gerçek ölçümlerle doldurulacaktır.

| Görüntü | Yöntem | Önce/sonra ölçümleri | Gözlem |
|---|---|---|---|
| | | | |

## Yöntem karşılaştırmaları

Gürültü azaltma gücü ile küçük yıldız kaybı arasındaki denge
karşılaştırılacaktır.

## Sınırlamalar

Aşırı filtreleme soluk detayları ve küçük yıldızları silebilir.

## Kaynaklar

- OpenCV yumuşatma ve kenar belirleme belgeleri.
