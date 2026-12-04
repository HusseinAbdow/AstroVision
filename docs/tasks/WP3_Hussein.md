# WP3 — Parlaklık, Kontrast İyileştirme ve Astronomik Renklendirme

- **Sorumlu:** Hussein
- **İş paketi:** WP3
- **Git dalı:** `feature/wp3-enhance`
- **Sorumlu dosyalar:** `src/enhance.py`, `src/colorization.py`,
  `tests/test_wp3.py`, `tests/test_colorization.py`, `docs/report/WP3.md`,
  `results/wp3/`

Önce [ortak teknik sözleşmeyi](../ORTAK_SOZLESME.md) okuyun.

## Görevin Amacı

Görüntülerin parlaklık ve kontrastını iyileştirmek; Eagle Nebula'nın O III,
H-alpha ve S II gözlemlerinden temsili bir RGB birleşimi üretmek. Renklendirme
bağımsız bir çıktı aşaması olarak tutulur ve ana gri tonlu işlem hattını
değiştirmez.

## Teknik Kapsam

- Gama düzeltmesi, histogram eşitleme, CLAHE ve `none` seçenekleri.
- Ayarlanabilir gamma, `clip_limit` ve `tile_grid_size` parametreleri.
- İyileştirme uygulanmayan karşılaştırma seçeneği.
- Gri tonlu sonuçlarda parlaklık ve kontrast karşılaştırması.
- Eagle Nebula için çok bantlı RGB birleştirme.
- Renk kanallarının normalizasyonu, boyut ve hizalama uyumluluğunun kontrolü.
- Gri tonlu ve renkli çıktıların ayrı tutulması.
- Renklendirme modülünün işlem hattına ekip koordinasyonu ile bağlanması.

Süre kalırsa isteğe bağlı yöntemler: logaritmik dönüşüm, asinh yoğunluk
dönüşümü, OpenCV renk haritaları, HSV parlaklık/doygunluk ayarları.

## Yöntemler ve Kütüphaneler

`np.power`, `cv2.equalizeHist`, `cv2.createCLAHE`, `cv2.calcHist`, NumPy
normalizasyonu; isteğe bağlı `np.arcsinh`, `np.log1p` ve `cv2.applyColorMap`.
Renk birleştirmede kanal sırası ve tip dönüşümü açıkça ele alınmalıdır.

## Fonksiyon Sözleşmeleri

```python
enhance(image, method='clahe', **params) -> np.ndarray
```

Desteklenen yöntemler: `none`, `gamma` (`gamma=0.6`), `equalize`, `clahe`
(`clip_limit=2.0`, `tile_grid_size=(8,8)`); isteğe bağlı `asinh` (`a=0.1`).
Çıktı girişle aynı boyutta ve `uint8` olmalıdır.

```python
validate_channel(image) -> np.ndarray
check_channel_compatibility(channels) -> tuple[int, int]
combine_rgb(blue, green, red) -> np.ndarray
combine_sho(oiii, halpha, sii) -> np.ndarray
```

Renkli çıktı `H x W x 3`, `uint8`, RGB kanal sırasında ve 0-255 aralığında
olmalıdır. OpenCV'nin BGR sırası kullandığı belgelenmeli; kaydetme veya
görüntüleme öncesinde gerekli dönüşüm yapılmalıdır.

## Astronomik RGB Birleştirme

| Gözlem | Dalga boyu | SHO kanalı |
|---|---|---|
| O III | 502 nm | Mavi |
| H-alpha | 656 nm | Yeşil |
| S II | 673 nm | Kırmızı |

Birleştirme öncesinde kanalların aynı bölgeyi temsil ettiği, boyutlarının
uyumlu olduğu ve yeterli mekânsal hizalamaya sahip olduğu doğrulanmalıdır.
Eşit boyut tek başına yeterli kanıt değildir; WCS başlıklarındaki farklılıklar
nedeniyle nihai hizalama doğrulaması tamamlanmamıştır. Hizalama uygun değilse
RGB birleştirme zorlanmaz; gri tonlu hat çalışmaya devam eder. İleri seviye
astronomik hizalama ve bilimsel fotometrik kalibrasyon kapsam dışıdır.

Üretilen renkler dalga boylarına atanmış temsili renklerdir; gerçek insan gözü
renkleri veya bilimsel olarak kalibre edilmiş ölçümler değildir.

## Bağımsız Geliştirme

Gri tonlu iyileştirme ve renklendirme modülleri WP1, WP2, WP4 ve WP5
tamamlanmasını beklemeden geliştirilebilir. Testler küçük NumPy dizileri
kullanır. Renklendirme, ana işlem hattına bağlanmadan önce bağımsız
doğrulanabilir. Arayüz entegrasyonu WP5 ile dosya değişiklikleri koordine
edilerek yapılır.

## Test Komutları

```bash
python -m pytest tests/test_wp3.py -q
python -m pytest tests/test_colorization.py -q
python -m pytest tests/test_starter.py -q
```

## Git Akışı

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch feature/wp3-enhance
# geliştirme sonrası
git add src/enhance.py src/colorization.py tests/test_wp3.py \
  tests/test_colorization.py docs/report/WP3.md
git commit -m "feat(wp3): add contrast enhancement and SHO composition"
git push -u origin feature/wp3-enhance
```

`main` dalına doğrudan geliştirme gönderilmez. Ortak dosyalar ekip
koordinasyonu olmadan değiştirilmez.

## Deneysel Çıktı ve Rapor

En az iki görüntüde gama, eşitleme ve CLAHE karşılaştırılır; doygunluk ve arka
plan gürültüsü tartışılır. Eagle Nebula için kanal uyumluluğu ve hizalama
durumu raporlanır. Gerçek sonuçlar, parametreler, karşılaştırmalar ve
sınırlamalar `docs/report/WP3.md` içine yazılır. Renkli ve gri tonlu çıktılar
ayrı tutulur; seçili küçük çıktılar `results/wp3/` altında paylaşılır.

## Tamamlanma Kriterleri

- Dört temel gri tonlu yöntem çalışır; gamma=1 girişe eşittir.
- Giriş dizisi değişmez; boyut ve tip korunur.
- Renk modülü sözleşmeye uygun `H x W x 3` RGB çıktı üretir.
- Kanal uyumluluğu ve hizalama durumu belgelenir.
- Renklendirme ana işlem hattından bağımsız çalışır.
- `tests/test_wp3.py` ve `tests/test_colorization.py` geçer.

## Teslim Süreci

6 Aralık 2026, 18.00'e kadar `feature/wp3-enhance` dalında Pull Request açılır.
PR açıklamasında yöntemler, SHO eşleştirmesi, test komutu, sonuçlar ve
sınırlamalar belirtilir. 7 Aralık entegrasyon çalışmasına katılınır.
