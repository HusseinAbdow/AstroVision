# AstroVision Ekip Proje Rehberi

Bu belge, ekip üyelerinin projeye hızlı başlaması için hazırlanmıştır. Teknik
ayrıntılar için kişisel görev belgelerine ve ortak sözleşmeye başvurun.

## 1. Projenin Kısa Açıklaması

AstroVision, astronomik görüntülerde gürültü giderme, parlaklık/kontrast
iyileştirme, seçici iyileştirme ve temsili RGB renklendirme yapan geleneksel
bir görüntü işleme projesidir. Yapay zekâ ve bilimsel veri yeniden oluşturma
kapsam dışıdır. Sunum 9 Aralık 2026, Çarşamba günüdür.

## 2. Görev Dağılımı

| İş Paketi | Sorumlu | Görev | Dal |
|---|---|---|---|
| WP1 | Mohamed | Görüntü Yükleme ve Ön İşleme | `feature/wp1-input` |
| WP2 | Fatima | Gürültü Giderme ve Detay Koruma | `feature/wp2-denoise` |
| WP3 | Hussein | Parlaklık, Kontrast ve Astronomik Renklendirme | `feature/wp3-enhance` |
| WP4 | Gülsüm | Seçici İyileştirme ve Maskeleme | `feature/wp4-adaptive` |
| WP5 | Doğa | Arayüz ve Deneysel Değerlendirme | `feature/wp5-interface` |

Ayrıntılar: [WP1_Mohamed](tasks/WP1_Mohamed.md), [WP2_Fatima](tasks/WP2_Fatima.md),
[WP3_Hussein](tasks/WP3_Hussein.md), [WP4_Gulsum](tasks/WP4_Gulsum.md),
[WP5_Doga](tasks/WP5_Doga.md).

## 3. İş Paketlerinin İlişkisi

WP1 görüntüyü ortak `uint8` gri tonlu biçime getirir. WP2 gürültüyü azaltır,
WP3 parlaklık/kontrastı iyileştirir, WP4 bu iyileştirmeyi karanlık bölgelere
seçici uygular. WP5 bu aşamaları arayüze bağlar ve ölçümleri sunar. WP3 ayrıca
Eagle Nebula için bağımsız bir RGB çıktısı üretir. Renklendirme ana gri tonlu
hattı değiştirmez.

Her paket diğerlerini beklemeden başlayabilir. Ortak biçim
[ORTAK_SOZLESME.md](ORTAK_SOZLESME.md) içinde tanımlıdır.

## 4. Klasör Yapısı

```text
src/       ortak görüntü işleme modülleri
tests/     birim testleri
docs/      plan, sözleşme, görev ve rapor belgeleri
data/      metadata, README ve ham FITS (Git dışında)
results/   iş paketi deney çıktıları
app.py     Streamlit arayüzü
```

## 5. Her Üyenin Çalışacağı Dosyalar

| Üye | Kod | Test | Rapor |
|---|---|---|---|
| Mohamed | `src/input_image.py` | `tests/test_wp1.py` | `docs/report/WP1.md` |
| Fatima | `src/denoise.py` | `tests/test_wp2.py` | `docs/report/WP2.md` |
| Hussein | `src/enhance.py`, `src/colorization.py` | `tests/test_wp3.py`, `tests/test_colorization.py` | `docs/report/WP3.md` |
| Gülsüm | `src/adaptive.py` | `tests/test_wp4.py` | `docs/report/WP4.md` |
| Doğa | `app.py`, `src/metrics.py` | `tests/test_wp5.py` | `docs/report/WP5.md` |

Ortak dosyalar (`README.md`, `requirements.txt`, `src/contracts.py`,
`src/pipeline.py`, `.gitignore`) ekip koordinasyonu olmadan değiştirilmez.

## 6. Veri Seti

10 hedefe ait 12 orijinal FITS gözlemi `data/raw/` altındadır. Dosya listesi,
kaynaklar, atıf, SHA-256 doğrulaması ve Eagle Nebula SHO eşleştirmesi için
[data/README.md](../data/README.md) ve `data/metadata.csv` kullanılır. Ham
veri değiştirilmez ve herkese açık depoya yüklenmez.

## 7. GitHub Çalışma Düzeni

Depo: `https://github.com/HusseinAbdow/AstroVision`

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch <kendi-dalınız>
```

Doğrudan `main` dalına kod gönderilmez. Herkes yalnızca kendi dalında ve kendi
dosyalarında çalışır. Ayrıntılar için [GIT_REHBERI.md](GIT_REHBERI.md).

## 8. Test, Commit, Push ve Pull Request

```bash
python -m pytest tests/test_starter.py -q
python -m pytest tests/test_wpX.py -q
git status
git add <yalnızca ilgili dosyalar>
git commit -m "feat(wpX): kısa açıklama"
git push -u origin <kendi-dalınız>
```

Ardından GitHub'da base `main`, compare kendi dalınız olacak şekilde Pull
Request açın. PR açıklamasına yapılan işi, test komutunu, örnek sonuçları ve
sınırlamaları yazın. En az bir ekip üyesi inceler.

## 9. Deney Sonuçlarının Kaydedilmesi

Gerçek sonuçlar `docs/report/WP*.md` içine yazılır. Görseller aynı boyut ve
ölçekte karşılaştırılır. Dosya adlandırma biçimi:
`wpX_<nesne>_<yöntem>_<parametre>.png`. Seçili küçük çıktılar `results/wpX/`
altında PR ile paylaşılır; büyük çıktılar Git dışında tutulur. Sentetik veya
DEMO çıktılar gerçek deney sonucu olarak sunulmaz.

## 10. Ekip İçi Teslim Takvimi

| Tarih | Hedef |
|---|---|
| 4 Aralık | Depo hazırlığı, görev dağılımı, ortam kurulumu |
| 5 Aralık | Bağımsız modül geliştirme |
| 6 Aralık, 18.00 | İlk tamamlanmış modüller ve Pull Request'ler |
| 7 Aralık | Entegrasyon, gerçek görüntü testleri, hata düzeltmeleri |
| 8 Aralık | Nihai deneyler, rapor, sunum hazırlığı ve prova |
| 9 Aralık | Proje sunumu |

Bu saatler önerilen çalışma takvimidir; öğretim elemanının teslim koşulları
ayrıca teyit edilmelidir.
