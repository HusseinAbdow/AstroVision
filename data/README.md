# Veri Seti

Proje, `data/raw/` altında 10 farklı astronomik hedefe ait 12 orijinal FITS
gözlemi kullanır. Eagle Nebula (M16) üç ayrı dar bant gözlemiyle temsil edilir;
diğer hedefler tek gözlem içerir. Dosyalar işlenmemiş kaynak veridir ve
değiştirilmeden saklanır.

## Veri Arşivinin Kurulumu

Ham FITS dosyaları GitHub deposunda tutulmaz ve depo klonlandığında otomatik
olarak indirilmez. Ekip içinde ayrıca paylaşılan FITS arşivini proje kök
dizinine (`AstroVision/`) çıkarın. Arşiv, `data/raw/` altındaki mevcut klasör
yapısını oluşturacak biçimde hazırlanmıştır:

```bash
cd AstroVision
unzip /yol/astrovision_fits.zip -d .
```

Çıkarma sonrasında beklenen yapı:

- `data/raw/nebulae/`: 5 bulutsu gözlemi.
- `data/raw/galaxies/`: 3 galaksi gözlemi.
- `data/raw/star_clusters/`: 2 yıldız kümesi gözlemi.
- `data/raw/other/`: 2 diğer astronomik gözlem.

Toplam 12 FITS dosyası ve 10 farklı astronomik hedef bulunmalıdır. Orijinal
FITS dosyalarını değiştirmeyin; `data/metadata.csv` içindeki kaynak adresleri
ve SHA-256 değerleri korunmalıdır. Çıkarma sonrasında bütünlüğü `data/metadata.csv`
ile karşılaştırarak doğrulayın.

## Dosya Düzeni

| Dosya | Hedef | Filtre / Bant | Kaynak |
|---|---|---|---|
| `data/raw/nebulae/m16_eagle.fits` | Eagle Nebula (M16) | F502N (O III) | HST / WFPC2 |
| `data/raw/nebulae/m16_halpha.fits` | Eagle Nebula (M16) | F656N (H-alpha) | HST / WFPC2 |
| `data/raw/nebulae/m16_sii.fits` | Eagle Nebula (M16) | F673N (S II) | HST / WFPC2 |
| `data/raw/nebulae/m17_omega.fits` | M17 | F656N | HST / WFPC2 |
| `data/raw/nebulae/m42_orion.fits` | Orion Nebula (M42) | R | UK Schmidt / DSS2 |
| `data/raw/galaxies/ngc1068.fits` | NGC 1068 | F791W | HST / WFPC2 |
| `data/raw/galaxies/m31_andromeda.fits` | Andromeda (M31) | R | Palomar Schmidt / DSS2 |
| `data/raw/galaxies/antennae.fits` | Antennae Galaxies | F814W | HST / ACS |
| `data/raw/star_clusters/m12_globular.fits` | Messier 12 | B | ESO VLT-U1 / FORS1 |
| `data/raw/star_clusters/m35_open.fits` | Messier 35 | I | Palomar Schmidt / DSS2 |
| `data/raw/other/venus_uv.fits` | Venus | F255W (UV) | HST / WFPC2 |
| `data/raw/other/rosat_allsky.fits` | ROSAT All-Sky Survey | X-ışını (bant doğrulanmadı) | ROSAT |

## Kaynaklar ve Atıf

- Hubble gözlemleri ESA/Hubble FITS Liberator üzerinden alınmıştır.
  Atıf: NASA/ESA Hubble Space Telescope; ESA/Hubble FITS Liberator.
- DSS2 tabanlı gözlemler STScI üzerinden alınmıştır. Orijinal FITS telif
  koşulları ayrıca kontrol edilmelidir.
- M12 gözlemi ESO Very Large Telescope (FORS1) ürünüdür.
- ROSAT All-Sky Survey görüntüsü Astropy veri sunucusundan alınmıştır.
- Kaynak URL'leri ve ürün düzeyi bilgileri `data/metadata.csv` içinde kayıtlıdır.

Kaynak sayfalarında açıkça doğrulanmamış lisans veya yeniden dağıtım koşulu
bu belgede iddia edilmez. Kullanım ve paylaşım öncesinde ilgili arşivin güncel
koşulları kontrol edilmelidir.

## Metadata

`data/metadata.csv` 12 gözlemin tamamını içerir. Başlıca alanlar: dosya adı,
hedef, kaynak URL, gözlem aracı, filtre, işleme düzeyi, atıf, kategori, piksel
boyutları, bit derinliği, gözlem tarihi, geçerli/geçersiz piksel sayıları,
yoğunluk istatistikleri ve SHA-256 özeti. Bilinmeyen alanlar `unknown` veya
doğrulanmamış olarak işaretlenmiştir.

## Bütünlük Doğrulaması

Tüm FITS dosyalarının SHA-256 değerleri `data/metadata.csv` ile
karşılaştırılmış ve 12/12 dosya eşleşmiştir. Dosyalar Astropy ile salt okunur
olarak açılıp iki boyutlu görüntü HDU'su içerdikleri doğrulanmıştır.

## Eagle Nebula ve SHO Eşleştirmesi

| Gözlem | Dalga boyu | SHO kanalı |
|---|---|---|
| O III | 502 nm | Mavi |
| H-alpha | 656 nm | Yeşil |
| S II | 673 nm | Kırmızı |

Bu renkler dalga boylarına atanmış temsili renklerdir; insan gözünün gerçek
algısına veya bilimsel fotometrik kalibrasyona karşılık gelmez. Birleştirme
öncesinde kanal boyutları ve mekânsal hizalama ayrıca doğrulanmalıdır. Eşit
görüntü boyutu tek başına hizalama kanıtı değildir; FITS koordinat
başlıklarındaki farklılıklar nedeniyle nihai hizalama doğrulaması
tamamlanmamıştır.

## Erişim ve Saklama

`data/raw/` ve FITS/ZIP dosyaları `.gitignore` ile herkese açık Git deposunun
dışında tutulur. Veri seti ekip içinde onaylı ortak depolama veya dosya
paylaşımı üzerinden dağıtılır. Orijinal dosyalara normalizasyon, filtreleme,
yeniden boyutlandırma veya renklendirme uygulanmaz; işleme yalnızca bellekte
türetilen kopyalar üzerinde yapılır.

## Notlar

- Sentetik örnek görüntüler kaldırılmıştır. Testler küçük NumPy dizilerini
  çalışma anında üretir; gerçek gözlem olarak sunulan yapay görsel yoktur.
- `processing_level` alanı tüm kayıtlarda doğrulanmamış eğitim ürünü olarak
  işaretlidir. Bilimsel ölçüm için ham kalibrasyon verisi kullanılmamalıdır.
