# WP3 — Parlaklık, Kontrast İyileştirme ve Astronomik Renklendirme

**Yazar:** Hussein  
**İlgili dosyalar:** `src/enhance.py`, `src/colorization.py`,
`tests/test_wp3.py`, `tests/test_colorization.py`, `results/wp3/`

## Yöntemin amacı

Parlaklık ve kontrastı iyileştirmek; Eagle Nebula gözlemlerinden temsili bir
RGB birleşimi üretmek. Renklendirme, gri tonlu ana işlem hattından bağımsız
bir çıktı aşamasıdır.

## Kullanılan algoritmalar

- Gama düzeltmesi.
- Global histogram eşitleme.
- CLAHE.
- `none` karşılaştırma seçeneği.
- Çok bantlı RGB birleştirme.
- İsteğe bağlı logaritmik/asinh dönüşüm.

## Fonksiyonlar ve parametreler

```python
enhance(image, method='clahe', **params) -> image
combine_rgb(blue, green, red) -> rgb_image
combine_sho(oiii, halpha, sii) -> rgb_image
```

| Yöntem | Parametreler |
|---|---|
| `none` | - |
| `gamma` | `gamma=0.6` |
| `equalize` | - |
| `clahe` | `clip_limit=2.0`, `tile_grid_size=(8,8)` |
| `asinh` | `a=0.1` (isteğe bağlı) |

## Deney görüntüleri

| Görüntü | Yöntem | Parametreler |
|---|---|---|
| | | |

## Elde edilen gerçek sonuçlar

> Deneyler henüz yapılmadı. Bu bölüm gerçek ölçümlerle doldurulacaktır.

| Görüntü | Yöntem | Önce/sonra ölçümleri | Gözlem |
|---|---|---|---|
| | | | |

## Astronomik RGB birleştirme ve renk eşleştirme

| Gözlem | Dalga boyu | SHO kanalı |
|---|---|---|
| O III | 502 nm | Mavi |
| H-alpha | 656 nm | Yeşil |
| S II | 673 nm | Kırmızı |

Renkli çıktı `H x W x 3`, `uint8`, RGB sırasındadır. OpenCV BGR kullanır;
kaydetme/görüntüleme öncesinde dönüşüm gerekir. Eşit boyut tek başına hizalama
kanıtı değildir; WCS farklılıkları nedeniyle nihai doğrulama tamamlanmamıştır.
Hizalama uygun değilse birleştirme zorlanmaz.

Üretilen renkler dalga boylarına atanmış temsili renklerdir; bilimsel olarak
kalibre edilmiş insan gözü renkleri değildir.

## Yöntem karşılaştırmaları

Gama, eşitleme ve CLAHE; doygunluk, arka plan gürültüsü ve ayrıntı görünürlüğü
açısından karşılaştırılacaktır.

## Sınırlamalar

CLAHE ve gama parlak bölgeleri kırpabilir ve arka plan gürültüsünü
artırabilir. Renk birleştirme fotometrik kalibrasyon içermez.

## Kaynaklar

- OpenCV histogram eşitleme ve CLAHE belgeleri.
- ESA/Hubble FITS Liberator veri sayfaları.
