# Ortak Teknik Sözleşme (v2)

## Görüntü Biçimi

Ana gri tonlu işlem hattındaki bütün işleme fonksiyonları **iki boyutlu gri
tonlu NumPy dizisi, dtype `uint8`, [0,255]** alır ve aynı boyutta `uint8`
çıktı döndürür. Giriş dizisi yerinde değiştirilmez. Görüntü işleme
fonksiyonları görüntü boyutunu korur. FITS bilimsel verisi ayrı tutulur;
normalize edilmiş `uint8` yalnızca görsel işleme için kullanılır.

- **FITS:** İlk geçerli iki boyutlu sayısal görüntü HDU'su (tercihen SCI)
  seçilir. NaN/Inf ayrılır, sonlu pikseller p0.5-p99.9 aralığıyla 0-255'e
  ölçeklenir. Sabit görüntü için sıfır çıktı üretilir. Büyük görüntüler en
  uzun kenar 1024 olacak şekilde orantılı küçültülebilir. Normalizasyon ve
  küçültme bilgi kaybına yol açabilir; bilimsel ölçüm için kullanılmaz.
- **PNG/JPEG:** Standart 8-bit görüntüler gri tona dönüştürülür. 16-bit PNG
  desteği isteğe bağlıdır. Desteklenmeyen dosya için açık hata verilir.
- Girdi doğrulaması `src/contracts.py` ile ortak yapılabilir; bu dosya
  koordinasyon olmadan değiştirilmez.

## Fonksiyon İmzaları

| Modül | İmza | Dönüş |
|---|---|---|
| `src/input_image.py` | `load_image(path, *, lower=0.5, upper=99.9, max_side=1024)` | `(image, metadata)` |
| `src/denoise.py` | `denoise(image, method='bilateral', **params)` | `image` |
| `src/enhance.py` | `enhance(image, method='clahe', **params)` | `image` |
| `src/adaptive.py` | `selective_enhance(image, candidate, *, threshold=110, strength=0.8, softness=30)` | `(image, mask)` |
| `src/colorization.py` | `combine_rgb(blue, green, red)` | `H x W x 3 uint8 RGB` |
| `src/colorization.py` | `combine_sho(oiii, halpha, sii)` | `H x W x 3 uint8 RGB` |
| `src/metrics.py` | `image_metrics(image)` | JSON uyumlu `dict` |
| `src/pipeline.py` | `run_pipeline(image, *, denoise_method='bilateral', enhance_method='clahe', denoise_params=None, enhance_params=None, selective=True, selective_params=None)` | aşamalar sözlüğü |

### WP1

Metadata anahtarları: `source_format`, `original_shape`, `working_shape`,
`hdu`, `limits`, `invalid_pixels`. Değerler JSON uyumludur (liste, sayı, `str`,
`None`). FITS dışı kaynaklarda `hdu=None`, `limits=None` olabilir.
`max_side=None` küçültme yapmaz.

### WP2

Yöntemler: `none`, `gaussian` (`ksize=3`, `sigma=0`), `median` (`ksize=3`),
`bilateral` (`d=5`, `sigma_color=35`, `sigma_space=35`). Bilinmeyen yöntem
`ValueError` verir. Kernel boyutları pozitif ve tek olmalıdır; geçersiz
parametreler açık hata üretir.

### WP3

Yöntemler: `none`, `gamma` (`gamma=0.6`), `equalize`, `clahe`
(`clip_limit=2.0`, `tile_grid_size=(8,8)`); isteğe bağlı `asinh` (`a=0.1`).
Gamma normalize edilmiş piksel üzerinde `x**gamma` olarak uygulanır; `gamma > 0`
doğrulanır. Parametre sınırları kontrol edilir.

### WP4

`candidate` aynı boyutta `uint8` görüntüdür (örneğin WP3 çıktısı). Maske
`float32` ve [0,1] aralığında, aynı boyuttadır. Önerilen yumuşak ağırlık:

```text
mask = strength * clip((threshold - image_float) / softness, 0, 1)
output = image * (1 - mask) + candidate * mask
```

Sonuç yuvarlanır, kırpılır ve `uint8` yapılır. `strength=0` orijinali
döndürür; `image >= threshold` pikselleri korunur. `softness > 0`,
`strength` [0,1], `threshold` [0,255] aralığındadır. WP4 astronomik
renklendirme içermez.

### WP5

`image_metrics` anahtarları: `mean`, `std`, `dark_pct` (<=15),
`saturated_pct` (>=250), `histogram` (256 elemanlı Python listesi). Bu
ölçümler tek başına görsel kaliteyi kanıtlamaz. PSNR/SSIM eklenirse temiz
referansla aynı boyutta ve aynı normalizasyonlu kontrollü deney yapılır.

## Astronomik Renklendirme (WP3)

Renkli çıktı `H x W x 3` NumPy dizisi, `uint8`, 0-255 aralığı ve **RGB** kanal
sırasındadır. OpenCV `BGR` sırası kullanır; `cv2.imwrite` veya `cv2.imshow`
öncesinde RGB'den BGR'ye dönüşüm yapılmalıdır.

SHO eşleştirmesi: O III -> mavi, H-alpha -> yeşil, S II -> kırmızı. Üretilen
renkler dalga boylarına atanmış temsili renklerdir; bilimsel olarak kalibre
edilmiş insan gözü renkleri değildir. Birleştirme öncesinde kanal boyutları ve
mekânsal hizalama doğrulanır; eşit boyut tek başına yeterli değildir. Hizalama
uygun değilse birleştirme zorlanmaz.

Renklendirme bağımsız bir çıktı aşamasıdır; ana gri tonlu işlem hattını ve
mevcut fonksiyon imzalarını değiştirmez. Gri tonlu ve renkli çıktılar ayrı
tutulur.

## Pipeline Sözlüğü

`original`, `denoised`, `enhanced`, `final`, `mask` (`None` seçici kapalıysa).
WP4 girişi `denoised`, adayı `enhanced` olur. Her aşama arayüzde ayrı
gösterilebilir.

## Dosya Sahipliği

| İş Paketi | Sorumlu | Kod | Test | Rapor |
|---|---|---|---|---|
| WP1 | Mohamed | `src/input_image.py` | `tests/test_wp1.py` | `docs/report/WP1.md` |
| WP2 | Fatima | `src/denoise.py` | `tests/test_wp2.py` | `docs/report/WP2.md` |
| WP3 | Hussein | `src/enhance.py`, `src/colorization.py` | `tests/test_wp3.py`, `tests/test_colorization.py` | `docs/report/WP3.md` |
| WP4 | Gülsüm | `src/adaptive.py` | `tests/test_wp4.py` | `docs/report/WP4.md` |
| WP5 | Doğa | `app.py`, `src/metrics.py` | `tests/test_wp5.py` | `docs/report/WP5.md` |

Ortak sözleşme, `requirements.txt`, `src/pipeline.py`, kök `README.md` ve
`.gitignore` değişiklikleri ekip koordinasyonu gerektirir.
