# 4-9 Aralık 2026 Geliştirme ve Sunum Planı

## Kapsam

Zorunlu: FITS/PNG/JPEG yükleme, gri tonlu görüntü, yüzdelik normalizasyon,
Gaussian/medyan/bilateral filtreleme, gama/histogram eşitleme/CLAHE,
parlaklık tabanlı seçici harmanlama, Eagle Nebula için temsili RGB birleştirme,
önce-sonra arayüzü, histogram ve temel sayısal ölçümler, PNG dışa aktarma.

İsteğe bağlı: asinh/log dönüşümü, Sobel/Laplacian görseli, HSV ayarları,
PSNR/SSIM (yalnızca uygun referans varsa).

Kapsam dışı: yapay zekâ, derin öğrenme, nesne tespiti, kaybolmuş bilimsel
verinin yeniden oluşturulması, ileri seviye astronomik hizalama ve bilimsel
fotometrik kalibrasyon.

## Görev Dağılımı

| İş Paketi | Sorumlu | Görev | Dal |
|---|---|---|---|
| WP1 | Mohamed | Görüntü Yükleme ve Ön İşleme | `feature/wp1-input` |
| WP2 | Fatima | Gürültü Giderme ve Detay Koruma | `feature/wp2-denoise` |
| WP3 | Hussein | Parlaklık, Kontrast ve Astronomik Renklendirme | `feature/wp3-enhance` |
| WP4 | Gülsüm | Seçici İyileştirme ve Maskeleme | `feature/wp4-adaptive` |
| WP5 | Doğa | Arayüz ve Deneysel Değerlendirme | `feature/wp5-interface` |

## Takvim (önerilen)

| Tarih | Hedef |
|---|---|
| 4 Aralık | Depo hazırlığı, görev dağılımı ve ortam kurulumu |
| 5 Aralık | Bağımsız modül geliştirme |
| 6 Aralık, 18.00 | İlk tamamlanmış modüller ve Pull Request teslimleri |
| 7 Aralık | Entegrasyon, gerçek görüntü testleri ve hata düzeltmeleri |
| 8 Aralık | Nihai deneyler, akademik rapor, sunum hazırlığı ve prova |
| 9 Aralık | Proje sunumu |

Saatler önerilen çalışma takvimidir. Öğretim elemanının rapor teslim koşulları
ayrıca teyit edilmelidir.

## Bağımlılık Stratejisi

İş paketleri aynı anda başlar. WP2 ve WP3 testlerinde küçük NumPy dizileri
kullanır. WP4 adayını kendi testinde üretir. WP5 geçici çıktılarla arayüzü
kurar ve gerçek işlem hattını entegrasyonda bağlar. `src/pipeline.py` ortak
entegrasyon şablonudur.

## Tamamlanma Ölçütleri

- Her paket kendi fonksiyon sözleşmesine uyar ve testlerini geçer.
- Her paket en az iki görüntüde karşılaştırma sunar.
- Ortak işlem hattı en az üç gerçek astronomik örnekte çalışır.
- Orijinal FITS verisi değiştirilmez; karşılaştırmalar aynı normalizasyonlu
  başlangıç görüntüsüne göre yapılır.
- Sonuçlar gerçek deneylerden elde edilir; önceden uydurulmaz.
- Her üye yöntemini ve en az bir sınırlamasını açıklayabilir.

## Rapor Bölümleri

1. Giriş, amaç ve kapsam.
2. Veri seti ve ön işleme (WP1).
3. Gürültü giderme (WP2).
4. Parlaklık, kontrast ve renklendirme (WP3).
5. Seçici iyileştirme ve sistem akışı (WP4).
6. Arayüz, ölçümler ve deneyler (WP5 ve tüm ekip).
7. Sonuç, sınırlamalar ve kaynakça (ortak).
