# AstroVision

AstroVision, Bartın Üniversitesi Bilgisayar Mühendisliği Bölümü Görüntü İşlemenin
Temelleri dersi kapsamında geliştirilen astronomik görüntü iyileştirme projesidir.
Sunum: 9 Aralık 2026, Çarşamba. Başlangıç altyapısı hazırdır; modüller henüz
tamamlanmamıştır.

## Projenin Amacı

Astronomik görüntülerde gürültüyü azaltmak, soluk detayların görünürlüğünü
artırmak, parlaklık ve kontrastı iyileştirmek, seçici görüntü işleme
uygulamak ve Eagle Nebula gözlemlerinden temsili bir RGB birleşimi üretmektir.
Yalnızca geleneksel görüntü işleme yöntemleri kullanılır. Yapay zekâ, derin
öğrenme, nesne tespiti ve kaybolmuş bilimsel verinin yeniden oluşturulması
kapsam dışıdır. İyileştirilmiş görüntüler bilimsel ölçüm verisinin yerine
geçmez.

## Kullanılan Teknolojiler
Python, NumPy, OpenCV, Astropy, Matplotlib, Streamlit ve pytest.

## Görev Dağılımı

| İş Paketi | Sorumlu | Görev | Git Dalı | Görev Belgesi |
|---|---|---|---|---|
| WP1 | Mohamed | Görüntü Yükleme ve Ön İşleme | `feature/wp1-input` | [WP1_Mohamed.md](docs/tasks/WP1_Mohamed.md) |
| WP2 | Fatima | Gürültü Giderme ve Detay Koruma | `feature/wp2-denoise` | [WP2_Fatima.md](docs/tasks/WP2_Fatima.md) |
| WP3 | Hussein | Parlaklık, Kontrast İyileştirme ve Astronomik Renklendirme | `feature/wp3-enhance` | [WP3_Hussein.md](docs/tasks/WP3_Hussein.md) |
| WP4 | Gülsüm | Seçici Görüntü İyileştirme ve Maskeleme | `feature/wp4-adaptive` | [WP4_Gulsum.md](docs/tasks/WP4_Gulsum.md) |
| WP5 | Doğa | Kullanıcı Arayüzü ve Deneysel Değerlendirme | `feature/wp5-interface` | [WP5_Doga.md](docs/tasks/WP5_Doga.md) |

## Proje Yapısı

```text
AstroVision/
├── app.py      # WP5 Streamlit arayüzü
├── data/       # metadata ve ham FITS verisi (Git dışında)
├── docs/       # plan, sözleşme, görev ve rapor belgeleri
├── results/    # iş paketi deney çıktıları
├── src/        # ortak görüntü işleme modülleri
└── tests/      # birim testleri
```

## Kurulum ve Çalıştırma

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests/test_starter.py -q
```

Paket testleri, ilgili algoritma tamamlandığında çalıştırılır. Arayüz için
`python -m streamlit run app.py` komutu kullanılır; arayüz başlangıç
sürümünde yalnızca şablon içerir.

## Veri Seti

Veri seti 10 hedefe ait 12 orijinal FITS gözleminden oluşur. Ham veri
`data/raw/` altında tutulur ve herkese açık depoya yüklenmez. Kaynaklar, atıf
bilgileri, SHA-256 doğrulaması, Eagle Nebula bant eşleştirmesi ve kullanım
koşulları [data/README.md](data/README.md) ile `data/metadata.csv` içinde
belgelenmiştir.

## Geliştirme Belgeleri

- [Ekip proje rehberi](docs/PROJE_REHBERI.md)
- [Geliştirme planı](docs/PROJE_PLANI.md)
- [Ortak görüntü işleme sözleşmesi](docs/ORTAK_SOZLESME.md)
- [Git ve iş birliği rehberi](docs/GIT_REHBERI.md)
- [Katkı rehberi](CONTRIBUTING.md)
- [Deney kayıt şablonu](docs/DENEY_KAYDI.md) ve [rapor katkı şablonları](docs/report/)

## Proje Durumu

Altyapı, veri seti kayıtları, test iskeleti ve belgeler hazırdır. Fonksiyon
sözleşmeleri tanımlanmış, algoritmalar `NotImplementedError` ile işaretlenmiştir.
Her ekip üyesi kendi dalında sorumlu olduğu modülü, testleri ve rapor katkısını
geliştirir. Ortak dosyalar ekip koordinasyonu ile değiştirilir.
