# WP2 — Gürültü Giderme ve Detay Koruma

- **Sorumlu:** Fatima
- **İş paketi:** WP2
- **Git dalı:** `feature/wp2-denoise`
- **Sorumlu dosyalar:** `src/denoise.py`, `tests/test_wp2.py`,
  `docs/report/WP2.md`, `results/wp2/`

Önce [ortak teknik sözleşmeyi](../ORTAK_SOZLESME.md) okuyun.

## Görevin Amacı

Astronomik görüntülerde gürültüyü azaltırken yıldız ve ince yapı detaylarını
mümkün olduğunca koruyan filtreleri uygulamak ve yöntemleri karşılaştırmak.

## Teknik Kapsam

- Gaussian, medyan ve bilateral filtreleme.
- Filtre uygulanmayan `none` karşılaştırma seçeneği.
- Ayarlanabilir kernel ve sigma parametreleri.
- Giriş görüntüsünü değiştirmeme ve boyut/veri tipini koruma.
- Bilinmeyen yöntem ve geçersiz parametreler için açık hata.
- Zaman kalırsa Sobel/Laplacian tabanlı kenar analizi (ayrı yardımcı fonksiyon).

## Yöntemler ve Kütüphaneler

`cv2.GaussianBlur`, `cv2.medianBlur`, `cv2.bilateralFilter`; isteğe bağlı
`cv2.Sobel` ve `cv2.Laplacian`. Pozitif ve tek kernel boyutları kullanılmalıdır.
Yüksek filtreleme küçük yıldızları kaybedebilir; bu risk deneylerde
gösterilmelidir.

## Fonksiyon Sözleşmesi

```python
denoise(image, method='bilateral', **params) -> np.ndarray
```

Desteklenen yöntemler: `none`, `gaussian` (`ksize=3`, `sigma=0`), `median`
(`ksize=3`), `bilateral` (`d=5`, `sigma_color=35`, `sigma_space=35`). Çıktı
girişle aynı boyutta ve `uint8` olmalıdır.

## Bağımsız Geliştirme

WP1 veya WP3 tamamlanmasını beklemeyin. Testler küçük NumPy dizileri üretir;
gerçek FITS dosyaları salt okunur olarak WP1 tamamlandığında ayrıca denenebilir.
Modül başka iş paketlerinden import edilmemelidir.

## Test Komutları

```bash
python -m pytest tests/test_wp2.py -q
python -m pytest tests/test_starter.py -q
```

## Git Akışı

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch feature/wp2-denoise
# geliştirme sonrası
git add src/denoise.py tests/test_wp2.py docs/report/WP2.md
git commit -m "feat(wp2): add Gaussian, median and bilateral denoising"
git push -u origin feature/wp2-denoise
```

`main` dalına doğrudan geliştirme gönderilmez. Ortak dosyalar ekip
koordinasyonu olmadan değiştirilmez.

## Deneysel Çıktı ve Rapor

En az iki görüntüde en az iki parametre ayarı karşılaştırılır. Gürültü azaltma
ile detay kaybı arasındaki denge, kenar/analiz çıktıları ve en az bir sınırlama
`docs/report/WP2.md` içine gerçek ölçümlerle yazılır. Seçili küçük çıktılar
`results/wp2/` altında tutulur ve PR ile paylaşılır.

## Tamamlanma Kriterleri

- Dört yöntem de çalışır ve giriş dizisi değişmez.
- Çıktı aynı boyut ve `uint8` tipindedir.
- Bilinmeyen yöntem/parametre açık hata verir.
- En az bir karşılaştırma ve sınırlama rapora işlenir.
- `tests/test_wp2.py` geçer.

## Teslim Süreci

6 Aralık 2026, 18.00'e kadar `feature/wp2-denoise` dalında Pull Request açılır.
PR açıklamasında yöntemler, parametreler, test komutu, sonuçlar ve sınırlamalar
belirtilir. 7 Aralık entegrasyon çalışmasına katılınır.
