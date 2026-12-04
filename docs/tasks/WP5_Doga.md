# WP5 — Kullanıcı Arayüzü ve Deneysel Değerlendirme

- **Sorumlu:** Doğa
- **İş paketi:** WP5
- **Git dalı:** `feature/wp5-interface`
- **Sorumlu dosyalar:** `app.py`, `src/metrics.py`, `tests/test_wp5.py`,
  `docs/report/WP5.md`, `results/wp5/`

Önce [ortak teknik sözleşmeyi](../ORTAK_SOZLESME.md) okuyun.

## Görevin Amacı

Ortak gri tonlu işlem hattını Streamlit tabanlı bir arayüze bağlamak;
kullanıcıya görüntü seçme, yöntem ve parametre belirleme, önce/sonra
karşılaştırması, ara aşamalar, histogram, temel istatistikler ve dışa aktarma
imkânı sunmak.

## Teknik Kapsam

- Streamlit tabanlı kullanıcı arayüzü.
- Görüntü yükleme ve mevcut FITS/örnek seçimi.
- Yöntem ve parametre seçimi.
- Önce/sonra ve ara işlem aşamalarının gösterimi.
- Histogram oluşturma.
- Temel görüntü istatistiklerinin hesaplanması.
- Sonuçların PNG olarak dışa aktarılması.
- `image_metrics` fonksiyonunun uygulanması.
- Ortak `run_pipeline` akışının arayüze bağlanması.

WP5 kapsamında başka ekip üyelerine ait görüntü işleme algoritmaları
geliştirilmez. Algoritmalar hazır olmadan arayüz, açıkça DEMO/MOCK olarak
işaretlenmiş geçici çıktılarla geliştirilebilir; bu çıktılar gerçek deney
sonucu olarak sunulmaz.

## Yöntemler ve Kütüphaneler

Streamlit, Matplotlib, `cv2.calcHist`, NumPy istatistikleri ve PNG dışa
aktarma. Karanlık ve doygun piksel yüzdeleri tek başına görsel kalite kanıtı
değildir; rapor ve sunumda bu sınırlama belirtilir.

## Fonksiyon Sözleşmesi

```python
image_metrics(image) -> dict
```

Dönen sözlük JSON uyumlu olmalı ve şu anahtarları içermelidir: `mean`, `std`,
`dark_pct` (<=15), `saturated_pct` (>=250), `histogram` (256 elemanlı Python
listesi). Arayüzde `load_image` ve `run_pipeline` çağrıları entegrasyon
aşamasında bağlanır.

## Bağımsız Geliştirme

WP1–WP4 tamamlanmasını beklemeyin. Metrikleri ve arayüz iskeletini küçük
NumPy dizileri ve geçici çıktılarla geliştirin. Renklendirme özelliğinin
arayüze bağlanması WP3 kapsamındadır; dosya değişiklikleri WP3 sahibiyle
koordine edilir. Başka modüllerin algoritmalarını yazmayın.

## Test Komutları

```bash
python -m pytest tests/test_wp5.py -q
python -m pytest tests/test_starter.py -q
python -m streamlit run app.py
```

## Git Akışı

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch feature/wp5-interface
# geliştirme sonrası
git add app.py src/metrics.py tests/test_wp5.py docs/report/WP5.md
git commit -m "feat(wp5): add Streamlit interface and image metrics"
git push -u origin feature/wp5-interface
```

`main` dalına doğrudan geliştirme gönderilmez. Ortak dosyalar ekip
koordinasyonu olmadan değiştirilmez.

## Deneysel Çıktı ve Rapor

En az iki görüntü için önce/sonra ekranları, histogram ve sayısal ölçümler
hazırlanır. Kullanılan yöntem, parametreler, gerçek sonuçlar ve en az bir
sınırlama `docs/report/WP5.md` içine yazılır. Seçili küçük ekran görüntüleri
`results/wp5/` altında paylaşılır; büyük çıktılar Git dışında tutulur.

## Tamamlanma Kriterleri

- `image_metrics` sözleşmeye ve testlere uyar.
- Kullanıcı görüntü seçebilir veya yükleyebilir.
- Yöntem ve parametre seçimi çalışır.
- En az iki aşama aynı ölçekte gösterilir.
- Histogram, ölçüm tablosu ve indirilebilir PNG sunulur.
- Hatalı girişte anlaşılır hata mesajı görünür.
- `tests/test_wp5.py` geçer ve arayüz çalışır.

## Teslim Süreci

6 Aralık 2026, 18.00'e kadar `feature/wp5-interface` dalında Pull Request açılır.
PR açıklamasında ekranlar, test komutu, entegrasyon durumu ve sınırlamalar
belirtilir. 7 Aralık entegrasyon ve 8 Aralık sunum provasına katılınır.
