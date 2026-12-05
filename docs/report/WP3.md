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

Asinh isteğe bağlıdır ve bu aşamada uygulanmamıştır.

## Deney görüntüleri ve ön işleme

Karşılaştırmalar, `scripts/wp3_enhancement_experiments.py` ile gerçek FITS
gözlemlerinden üretildi. Her yöntem aynı normalize edilmiş kaynak görüntüye
bağımsız olarak uygulandı; yöntem çıktıları birbirinin girdisi olarak
kullanılmadı.

| Görüntü | Seçilen HDU | FITS boyutu → çalışma boyutu | Normalizasyon sınırları | Geçersiz piksel |
|---|---|---|---|---:|
| `m16_eagle.fits` | 0 (`PRIMARY`) | 1600×1600 → 1024×1024 | p0.5=0.0000, p99.9=44.1820 | 0 |
| `m17_omega.fits` | 0 (`PRIMARY`) | 1600×1600 → 1024×1024 | p0.5=0.0000, p99.9=1076.6389 | 0 |

Deney okuyucusu ilk geçerli iki boyutlu sayısal görüntü HDU'sunu seçer; geçerli
bir `SCI` HDU'su varsa onu tercih eder. Bu iki FITS dosyasında HDU 0 `PRIMARY`
görüntüsüdür; sonraki HDU tablo olduğundan görüntü verisi olarak seçilmedi.
Astropy dosyaları salt okunur açtı. Sonlu piksellerin p0.5 ve p99.9 yüzdelikleri
0–255 aralığına ölçeklendi; sonlu olmayan pikseller sıfır çıktı değerine
dönüştürülür ve yüzdelik hesabına katılmaz. Sabit veya sonlu değeri olmayan
görüntü güvenli biçimde sıfır görüntü üretir. Uzun kenar 1024 olacak şekilde
en-boy oranı korunarak küçültüldü (`cv2.INTER_AREA`); ölçekleme sonrası
yuvarlama en yakın tam sayıya yapıldı. Sıfır piksel değerlerinden geçersiz
veri maskesi çıkarılmadı.

Karşılaştırma ayarları: özgün normalize edilmiş görüntü (`none`), gamma
`0.6`, global histogram eşitleme ve CLAHE (`clip_limit=2.0`,
`tile_grid_size=(8,8)`). Görüntü panellerinin tümü sabit 0–255 yoğunluk aralığı
kullanır. Histogramlar 256 bölme ile aynı 0–255 x aralığında çizildi; her
görüntünün dört yönteminde ortak doğrusal piksel sayısı ölçeği kullanıldı.
Doğrusal histogramlara ek olarak aynı bin ve x aralığıyla logaritmik y
frekans ölçekli histogramlar da üretildi. Logaritmik eksende sıfır sayımlı
binler gösterilemez; eksenin alt sınırı bir piksel sayısıdır.

## Gerçek deney sonuçları

Ölçümler çalışma boyutundaki uint8 çıktılardan hesaplandı. `zero_pct` tam sıfır
değerli pikselleri; `dark_pct` pikselleri ≤15; `saturated_pct` pikselleri ≥250
olarak sayar. Son iki eşik WP5 sözleşmesiyle aynıdır. Ortalama ve standart
sapma tek başına görüntü kalitesini göstermez.

| Görüntü | Yöntem | Ortalama | Std. sapma | `zero_pct` | `dark_pct` | `saturated_pct` |
|---|---|---:|---:|---:|---:|---:|
| M16 Eagle | Original | 34.84 | 28.78 | 28.186% | 32.444% | 0.082% |
| M16 Eagle | Gamma (0.6) | 65.90 | 46.66 | 28.186% | 28.214% | 0.085% |
| M16 Eagle | Equalization | 92.91 | 85.24 | 28.289% | 32.444% | 1.567% |
| M16 Eagle | CLAHE (2.0, 8×8) | 52.88 | 42.61 | 0.000% | 29.062% | 0.082% |
| M17 Omega | Original | 60.53 | 58.62 | 28.175% | 29.581% | 0.119% |
| M17 Omega | Gamma (0.6) | 89.44 | 70.36 | 28.175% | 28.189% | 0.157% |
| M17 Omega | Equalization | 92.23 | 84.77 | 28.275% | 31.765% | 1.577% |
| M17 Omega | CLAHE (2.0, 8×8) | 68.28 | 58.90 | 0.000% | 28.343% | 0.126% |

Global equalization produced the largest mean, standard deviation, and
near-saturated pixel fraction in both examples. The displayed results also
show stronger fine texture after equalization. Gamma raised the mean in both
examples while leaving the ≥250 fraction below 0.16%; CLAHE produced smaller
changes to those summary values. These measurements describe these two
normalized inputs only. They do not establish that one method is visually or
scientifically superior. The prominent zero-valued geometric regions create
a large zero bin in the linear histograms, making the remaining distribution
difficult to inspect; the supplementary log-frequency view makes lower counts
more visible.

Visual review of both figures found that gamma raises brightness while keeping
relatively smooth intensity transitions. Global equalization gives strong
contrast, but visibly amplifies grain and washes out some bright regions.
CLAHE appears visually balanced and reveals local nebular structures,
particularly in M17. These are qualitative observations from these figures,
not a general quality ranking.

The normalized originals contain 28.186% zero-valued pixels in M16 and
28.175% in M17. The zeros combine geometric regions outside image coverage with
low values clipped by percentile normalization; a histogram cannot distinguish
those causes, and this experiment does not infer a mask. Gamma preserved the
zero fraction. After equalization it changed only slightly, while CLAHE
produced no exact zero-valued output pixels in either image. Thus CLAHE can
change pixels whose input value was zero; it does not preserve zero-valued
regions as a missing-data convention. The reported output zero percentage is
an aggregate count, not a validity mask. Background noise and detail visibility
are not measured by mean or standard deviation.

## Karşılaştırma figürleri ve yeniden üretim

- [M16 Eagle: görüntüler ve histogramlar](../../results/wp3/wp3_m16_eagle_gamma06_equalize_clahe20_comparison.png)
- [M17 Omega: görüntüler ve histogramlar](../../results/wp3/wp3_m17_omega_gamma06_equalize_clahe20_comparison.png)
- [M16 Eagle: logaritmik frekans histogramları](../../results/wp3/wp3_m16_eagle_gamma06_equalize_clahe20_comparison_log_histogram.png)
- [M17 Omega: logaritmik frekans histogramları](../../results/wp3/wp3_m17_omega_gamma06_equalize_clahe20_comparison_log_histogram.png)

Depo kök dizininde, proje veri arşivi `data/README.md` içindeki düzene göre
`data/raw/` altına çıkarılmışken çalıştırın:

```bash
python -m scripts.wp3_enhancement_experiments
```

Betik kaynak yollarını kendi dosya konumundan depo köküne göre bulur; FITS
dosyalarına yazmaz ve figürleri `results/wp3/` altına üretir. Kullanılan
Astropy, NumPy, OpenCV ve Matplotlib bağımlılıkları `requirements.txt` içinde
zaten tanımlıdır. Ham FITS dosyaları Git dışında kalır. `results/wp3/` içindeki
seçili küçük figürler proje politikasına göre PR'a eklenebilir; sonuçlar
değişebilir veri kaynağıyla yeniden üretilmelidir.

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
