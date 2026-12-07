# WP1 — Görüntü Yükleme ve Ön İşleme

**Yazar:** Mohamed  
**İlgili dosyalar:** `src/input_image.py`, `tests/test_wp1.py`, `results/wp1/`

## Yöntemin amacı

FITS, PNG ve JPEG kaynaklarını ortak gri tonlu `uint8` biçimine dönüştürmek,
geçersiz pikselleri yönetmek ve işlemeye uygun metadata üretmek. FITS
verisindeki NaN/Inf pikselleri ayrılır, sonlu pikseller yüzdelik tabanlı
normalizasyonla 0-255 aralığına ölçeklenir. PNG/JPEG dosyaları gri tona
dönüştürülür. Çıktı her durumda iki boyutlu, `uint8` ve 0-255 aralığındadır.

## Kullanılan algoritmalar

- **HDU seçimi:** FITS dosyasında ilk geçerli iki boyutlu, sayısal ve karmaşık
  olmayan görüntü HDU'su okunur; varsa `SCI` uzantısı tercih edilir. Üç boyutlu
  veri, tablo HDU'ları ve karmaşık veri atlanır.
- **Geçersiz piksel ayrıştırması:** `np.isfinite` ile NaN, `+Inf` ve `-Inf`
  pikselleri belirlenir. Sayıları `invalid_pixels` olarak raporlanır ve
  istatistiklere/percentile hesabına dahil edilmez. Bu pikseller çıktıda siyah
  (0) olur.
- **Yüzdelik normalizasyon:** Sonlu piksellerin `lower` ve `upper`
  percentile değerleri alt/üst sınır alınır; değerler kırpılıp 0-255'e
  ölçeklenir. Tamamen sabit görüntüde sıfır değerli çıktı üretilir.
- **Gri tonlama:** PNG/JPEG dosyaları `cv2.imread` ile okunup
  `cv2.COLOR_BGR2GRAY` ile gri tona çevrilir; 8-bit dışı girişler OpenCV
  tarafından 8-bit'e indirgenir.
- **Yeniden boyutlandırma:** En uzun kenar `max_side` değerini aşıyorsa
  en-boy oranı korunarak `cv2.INTER_AREA` ile küçültülür. Büyütme yapılmaz;
  `max_side=None` yeniden boyutlandırmayı kapatır.
- **Salt okunur erişim:** FITS dosyaları `fits.open(..., mode="readonly")` ile
  açılır ve veri kopyalanır; kaynak dosyaya hiçbir koşulda yazılmaz.

## Fonksiyonlar ve parametreler

```python
load_image(path, *, lower=0.5, upper=99.9, max_side=1024) -> (image, metadata)
```

| Parametre | Varsayılan | Açıklama |
|---|---|---|
| `path` | — | FITS, PNG veya JPEG dosya yolu (salt okunur) |
| `lower` | 0.5 | Alt yüzdelik sınır; `0 <= lower < upper <= 100` |
| `upper` | 99.9 | Üst yüzdelik sınır; `0 <= lower < upper <= 100` |
| `max_side` | 1024 | En uzun kenar sınırı; `None` devre dışı |

Dönen metadata anahtarları JSON uyumludur:

| Anahtar | Değer |
|---|---|
| `source_format` | `"fits"`, `"png"`, `"jpg"` / `"jpeg"` |
| `original_shape` | Yükleme sonrası, küçültme öncesi `[H, W]` |
| `working_shape` | Küçültme sonrası `[H, W]` |
| `hdu` | FITS HDU indeksi; PNG/JPEG için `None` |
| `limits` | Kullanılan `{"lower": ..., "upper": ...}`; PNG/JPEG için `None` |
| `invalid_pixels` | NaN/Inf piksel sayısı |

Geçersiz yol, boş dosya, desteklenmeyen uzantı, bozuk FITS, görüntü HDU'su
bulunmayan FITS ve geçersiz parametreler açık hata (`ValueError` /
`FileNotFoundError`) üretir.

## Deney görüntüleri

Gerçek gözlemler ekip arşivinden salt okunur kullanıldı. Kalıcı sentetik
görsel oluşturulmadı.

| Gözlem | Arşiv yolu | Araç / Filtre | Poz | Orijinal boyut | HDU |
|---|---|---|---|---|---|
| Eagle Nebula (M16), H-alpha | `data/raw/nebulae/m16_halpha.fits` | HST / WFPC2, F656N | 1100 s | 1600 × 1600 | 0 (PRIMARY) |
| Antennae Galaxies | `data/raw/galaxies/antennae.fits` | HST / ACS, F814W | 1680 s | 1075 × 1055 | 0 (PRIMARY) |

Her iki gözlemde de geçersiz piksel sayısı 0'dır.

## Elde edilen gerçek sonuçlar

Karşılaştırılan iki sınır ayarı (`max_side=1024`):

- **A (varsayılan):** `lower=0.5`, `upper=99.9`
- **B (dar pencere):** `lower=1.0`, `upper=99.0`

| Görüntü | Ayar | Çalışma boyutu | Sınırlar (low / high) | Ort. | Std | Medyan | p99 | ≤15 (%) | ≥250 (%) |
|---|---|---|---|---|---|---|---|---|---|
| M16 H-alpha | A | 1024 × 1024 | 0.00 / 336.93 | 56.12 | 43.41 | 66 | 163 | 28.23 | 0.10 |
| M16 H-alpha | B | 1024 × 1024 | 0.00 / 215.86 | 86.99 | 65.83 | 103 | 252 | 28.20 | 1.05 |
| Antennae | A | 1024 × 1005 | 5.01 / 358.19 | 14.68 | 21.64 | 6 | 96 | 69.45 | 0.08 |
| Antennae | B | 1024 × 1005 | 5.15 / 138.04 | 37.24 | 48.30 | 15 | 246 | 50.13 | 0.94 |

`≤15 (%)` koyu piksel oranı, `≥250 (%)` doygun piksel oranıdır. Tüm çıktılar
256 gri seviyesi kullanır. Ölçümler `results/wp1/comparison.json` içinde tam
olarak saklanır.

Seçili çıktılar:

- `results/wp1/m16_halpha_A.png`
- `results/wp1/m16_halpha_B.png`
- `results/wp1/antennae_A.png`
- `results/wp1/antennae_B.png`

Depo politikası gereği `results/wp1/` altındaki çıktılar `.gitignore` ile
sürüm kontrolünden hariç tutulur; bu dosyalar PR açıklamasına eklenerek veya
ekip depolama alanı üzerinden paylaşılır.

## Yöntem karşılaştırmaları

**M16 (H-alpha).** Ayar B, üst sınırı 336.93'ten 215.86'ya düşürdüğü için
parlak gazın üst kuyruğu daha geniş bir aralığa yayılır: ortalama 56.12'den
86.99'a, medyan 66'dan 103'e, standart sapma 43.41'den 65.83'e çıkar. Soluk
diffüz bulutsu B'de daha parlak görünür; ancak iyonizasyon cephesi ve parlak
düğümler daha fazla kırpılır. Doygun piksel oranı %0.10'dan %1.05'e yükselir.
Koyu piksel oranı neredeyse değişmez (%28.23 → %28.20), çünkü arka plan her iki
ayarda da alt sınıra yakındır.

**Antennae (F814W).** Ayar B, üst sınırı 358.19'dan 138.04'e indirir. Bu,
galaksilerin dış halo ve gelgit kuyruklarını belirgin biçimde görünür kılar:
koyu piksel oranı %69.45'ten %50.13'e düşer, medyan 6'dan 15'e, ortalama
14.68'den 37.24'e çıkar. Buna karşılık parlak çekirdekler doygunlaşır ve
doygun piksel oranı %0.08'den %0.94'e yükselir; arka plan gürültüsü de daha
görünür hale gelir.

Genel olarak A ayarı parlak yapıları ve çekirdek ayrıntısını korurken soluk
detayları daha karanlık bırakır. B ayarı soluk diffüz yapıları öne çıkarır,
fakat parlak bölgelerde bilgi kaybına ve gürültünün güçlenmesine yol açar.
Bu nedenle tek bir global yüzdelik ayarı iki hedefi aynı anda en iyi biçimde
karşılamaz; seçici/uyarlamalı iyileştirme (WP4) bu dengenin gerekçesini
oluşturur.

## Sınırlamalar

- Yüzdelik normalizasyon yalnızca görselleştirme içindir; bilimsel fotometri
  veya kalibre edilmiş ölçüm için kullanılmaz. Kırpma, alt/üst kuyruktaki
  piksellerin bilgisini kaybettirir.
- Tek bir global `lower`/`upper` çifti hem soluk detayı hem parlak çekirdeği
  aynı anda koruyamaz. Antennae deneyinde B ayarı soluk gelgit yapılarını
  görünür kılarken çekirdek doygunluğunu yaklaşık 12 kat artırmıştır.
- `max_side` küçültmesi bilgi kaybına yol açar: M16 1600 × 1600'den
  1024 × 1024'e, Antennae 1075 × 1055'ten 1024 × 1005'e indirgenmiştir.
- Yalnızca ilk geçerli iki boyutlu HDU (tercihen `SCI`) kullanılır; çoklu
  uzantılardaki `ERR`, `DQ` gibi yardımcı veriler ve renk kanalları işlenmez.
- PNG/JPEG kaynakları 8-bit gri tona indirgenir; JPEG sıkıştırması ve 16-bit
  PNG'lerin 8-bit'e dönüşümü ek bilgi kaybı yaratabilir.
- NaN/Inf pikselleri siyah olarak eşlenir; bu piksellerin gerçek parlaklığı
  bilinmediğinden istatistiksel olarak dışlanır.

## Doğrulama

```bash
python -m pytest tests/test_wp1.py -q      # 27 passed
python -m pytest tests/test_starter.py -q  # 2 passed
```

Testler; PNG/JPEG okuma, NaN/Inf sayımı, sabit FITS için sıfır çıktı,
tüm-geçersiz FITS hatası, SCI tercihi, 3B HDU atlama, en-boy oranlı küçültme,
metadata JSON uyumluluğu, geçersiz yol/parametre hataları ve kaynak FITS
dosyasının değişmediğinin SHA-256 ile doğrulanmasını kapsar. Testler geçici
dizinde küçük diziler üretir; kalıcı sentetik görsel oluşturmaz.

## Kaynaklar

- Astropy FITS belgeleri: `astropy.io.fits`.
- OpenCV görüntü okuma, gri tonlama ve yeniden boyutlandırma belgeleri.
- NASA/ESA Hubble Space Telescope; ESA/Hubble FITS Liberator gözlem ürünleri.
