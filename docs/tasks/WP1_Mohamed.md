# WP1 — Görüntü Yükleme ve Ön İşleme

- **Sorumlu:** Mohamed
- **İş paketi:** WP1
- **Git dalı:** `feature/wp1-input`
- **Sorumlu dosyalar:** `src/input_image.py`, `tests/test_wp1.py`,
  `docs/report/WP1.md`, `results/wp1/`

Önce [ortak teknik sözleşmeyi](../ORTAK_SOZLESME.md) okuyun.

## Görevin Amacı

FITS, PNG ve JPEG dosyalarını doğrulayarak iki boyutlu, `uint8`, 0-255
aralığında gri tonlu görüntülere dönüştürmek ve işlemeye uygun metadata
üretmek. Veri toplama işlemi tamamlanmıştır; WP1 bir veri indirme görevi
değildir.

## Teknik Kapsam

- FITS dosyasından ilk geçerli iki boyutlu sayısal görüntü HDU'sunu okumak.
- NaN ve Inf piksellerini ayırmak, geçersiz piksel sayısını raporlamak.
- Yüzdelik tabanlı normalizasyon uygulamak (`lower`, `upper`).
- PNG/JPEG dosyalarını gri tona dönüştürmek.
- En-boy oranını koruyarak `max_side` sınırına göre yeniden boyutlandırmak.
- Sabit piksel yoğunluğuna sahip geçerli FITS görüntüleri için sıfır değerli
  çıktı üretmek; boş dosya, geçersiz/desteklenmeyen dosya ve geçersiz
  parametreler için açık hata üretmek.
- Metadata sözlüğünü JSON uyumlu değerlerle döndürmek.
- Kaynak FITS dosyasına hiçbir koşulda yazmamak.

## Yöntemler ve Kütüphaneler

`astropy.io.fits`, `cv2.imread`, `cv2.cvtColor`, `cv2.resize`, NumPy
`percentile`, `np.nan_to_num`/maskeleme ve temel istatistikler. Yüzdelik
sınırların seçimi görsel sonucu etkiler; iki farklı sınır ayarı
karşılaştırılmalıdır.

## Fonksiyon Sözleşmesi

```python
load_image(path, *, lower=0.5, upper=99.9, max_side=1024) -> (np.ndarray, dict)
```

Dönen görüntü iki boyutlu `uint8` olmalıdır. Metadata en az şu anahtarları
içermelidir: `source_format`, `original_shape`, `working_shape`, `hdu`,
`limits`, `invalid_pixels`. `max_side=None` yeniden boyutlandırma yapmaz.

## Bağımsız Geliştirme

Diğer iş paketlerini beklemeden başlanabilir. Testler küçük NumPy dizileri ve
geçici PNG/FITS dosyaları üretir; kalıcı sentetik görsel oluşturulmaz. Gerçek
FITS dosyalarıyla salt okunur deneme yapılabilir.

## Test Komutları

```bash
python -m pytest tests/test_wp1.py -q
python -m pytest tests/test_starter.py -q
```

## Git Akışı

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch feature/wp1-input
# geliştirme sonrası
git add src/input_image.py tests/test_wp1.py docs/report/WP1.md
git commit -m "feat(wp1): implement FITS and raster image loading"
git push -u origin feature/wp1-input
```

`main` dalına doğrudan geliştirme gönderilmez. Ortak dosyalar değiştirilecekse
önce ekip koordinasyonu gerekir.

## Deneysel Çıktı ve Rapor

En az iki gerçek gözlemde iki farklı yüzdelik sınır karşılaştırılır. Sonuçlar,
parametreler ve en az bir sınırlama `docs/report/WP1.md` içine gerçek
ölçümlerle yazılır. Seçili küçük çıktılar `results/wp1/` altında tutulur ve
PR üzerinden paylaşılır.

## Tamamlanma Kriterleri

- PNG/JPEG ve iki boyutlu FITS dosyaları okunur.
- Çıktı `uint8`, iki boyutlu ve 0-255 aralığındadır.
- NaN/Inf güvenli ele alınır; sabit piksel yoğunluklu geçerli FITS görüntüsü
  sıfır değerli `uint8` çıktı üretir.
- Metadata anahtarları eksiksizdir.
- Geçersiz yol ve parametreler açık hata verir.
- `tests/test_wp1.py` geçer; rapor katkısı doldurulur.

## Teslim Süreci

6 Aralık 2026, 18.00'e kadar `feature/wp1-input` dalında Pull Request açılır.
PR açıklamasında yapılan iş, test komutu, örnek sonuçlar ve sınırlamalar
belirtilir. 7 Aralık entegrasyon ve hata düzeltme çalışmasına katılınır.
