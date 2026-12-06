# AstroVisionn

AstroVision, astronomik gözlem görüntülerini geleneksel görüntü işleme
yöntemleriyle iyileştiren bir Python projesidir. Proje; gürültü giderme,
parlaklık ve kontrast iyileştirme, seçici iyileştirme ve çok bantlı RGB
birleştirme adımlarını ortak bir işlem hattında toplar.

## Projenin Amacı

Amaç, ham astronomik görüntülerdeki gürültüyü azaltmak, soluk detayların
görünürlüğünü artırmak, parlaklık ve kontrastı iyileştirmek, iyileştirmeyi
karanlık bölgelere seçici biçimde uygulamak ve Eagle Nebula gözlemlerinden
temsili bir çok bantlı RGB birleşimi üretmektir.

Proje yalnızca geleneksel görüntü işleme yöntemlerini kullanır. Yapay zekâ,
derin öğrenme, nesne tespiti ve kaybolmuş bilimsel verinin yeniden
oluşturulması kapsam dışıdır. İyileştirilmiş görüntüler bilimsel ölçüm
verisinin yerine geçmez.

## Kullanılan Yöntemler

- Yüzdelik tabanlı normalizasyon ve gri tonlama.
- Gaussian, medyan ve bilateral gürültü giderme.
- Gama düzeltmesi, histogram eşitleme ve CLAHE ile parlaklık/kontrast
  iyileştirme.
- Parlaklık tabanlı yumuşak maske ile seçici iyileştirme.
- Eagle Nebula için O III, H-alpha ve S II bantlarından temsili RGB
  birleştirme.
- Önce/sonra karşılaştırması için temel görüntü ölçümleri.

## Kullanılan Teknolojiler

Python, NumPy, OpenCV, Astropy, Matplotlib, Streamlit ve pytest.

## Görüntü İşleme Akışı

1. Görüntü yükleme ve ön işleme: FITS/PNG/JPEG kaynakları gri tonlu `uint8`
   biçimine dönüştürülür.
2. Gürültü giderme: Gaussian, medyan veya bilateral filtre uygulanır.
3. İyileştirme: gama, histogram eşitleme veya CLAHE ile parlaklık ve kontrast
   düzenlenir.
4. Seçici iyileştirme: parlaklık tabanlı maske ile iyileştirme karanlık
   bölgelere ağırlıklı uygulanır.
5. Değerlendirme: histogram ve temel istatistikler hesaplanır; sonuçlar
   arayüzde gösterilir.
6. Renklendirme: Eagle Nebula bantları ayrı bir çıktı aşaması olarak temsili
   RGB görüntüsünde birleştirilir.

Renklendirme ana gri tonlu işlem hattından bağımsızdır ve gri tonlu çıktılar
ayrı tutulur.

## Proje Yapısı

```text
AstroVision/
├── app.py            # Streamlit arayüzü
├── data/             # metadata, veri belgesi ve ham FITS verisi (Git dışında)
├── docs/             # proje rehberi, sözleşme, görev ve rapor belgeleri
├── results/          # deney çıktıları
├── src/              # görüntü işleme modülleri ve ortak sözleşmeler
└── tests/            # birim testleri
```

Temel modüller `src/` altında yer alır: `input_image.py` (yükleme ve ön
işleme), `denoise.py` (gürültü giderme), `enhance.py` (parlaklık ve kontrast),
`colorization.py` (RGB birleştirme), `adaptive.py` (seçici iyileştirme),
`metrics.py` (ölçümler) ve `pipeline.py` (ortak işlem hattı).

## Kurulum ve Çalıştırma

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests/test_starter.py -q
```

Algoritma testleri ilgili modül tamamlandığında çalıştırılır. Arayüz için:

```bash
python -m streamlit run app.py
```

## Veri Seti

Veri seti 10 farklı astronomik hedefe ait 12 orijinal FITS gözleminden oluşur:
5 bulutsu, 3 galaksi, 2 yıldız kümesi ve 2 diğer gözlem. Ham veri `data/raw/`
altında tutulur ve Git deposunda yer almaz. Dosyaların kaynakları, atıf
bilgileri, SHA-256 doğrulaması, Eagle Nebula bant eşleştirmesi ve kullanım
koşulları [data/README.md](data/README.md) ile `data/metadata.csv` içinde
belgelenmiştir.

## Teknik Belgeler

- [Ortak proje rehberi](docs/PROJE_REHBERI.md)
- [Ortak teknik sözleşme](docs/ORTAK_SOZLESME.md)
- [Katkı rehberi](CONTRIBUTING.md)
- [Git ve iş birliği rehberi](docs/GIT_REHBERI.md)
- [Geliştirme planı](docs/PROJE_PLANI.md)
- [Veri seti belgesi](data/README.md)

## Projenin Mevcut Durumu

Proje altyapısı, veri seti kayıtları, ortak fonksiyon sözleşmeleri, test
iskeleti ve belgeler hazırdır. Görüntü işleme fonksiyonları henüz
uygulanmamıştır ve `NotImplementedError` ile işaretlidir; testler bu nedenle
beklenen biçimde başarısız olur. Algoritmalar tamamlandıkça ilgili testlerin
geçmesi hedeflenir. Arayüz başlangıç şablonu durumundadır.
