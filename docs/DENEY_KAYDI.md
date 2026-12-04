# Deney Kayıt Şablonu

Her üye kendi `docs/report/WP*.md` dosyasında en az iki gerçek örnek üzerinde
aşağıdaki bilgileri doldurur. Henüz tamamlanmayan deneyler için alanlar boş
bırakılır; sonuç uydurulmaz.

| Görüntü / kaynak | Yöntem | Parametreler | Önce/sonra ölçümleri | Gözlem | Sınırlama |
|---|---|---|---|---|---|
| | | | | | |

## Görsel Kuralları

- Baseline, ara aşama ve çıktı aynı boyutta ve aynı gösterim ölçeğinde olur.
- Dosya adı: `wpX_<nesne>_<yöntem>_<parametre>.png`.
- Histogram ve sayısal sonuçlar gerçek deneyden alınır.
- Seçili küçük görseller `results/wpX/` altında PR ile paylaşılır; büyük
  çıktılar Git dışında tutulur.

## Yönteme Özel Kontroller

- Gürültü giderme: küçük yıldızların kaybolup kaybolmadığı kontrol edilir.
- CLAHE/gama: parlak bölge kırpılması ve arka plan gürültüsü izlenir.
- Seçici yöntem: global aday, seçici sonuç ve maske birlikte gösterilir.
- Renklendirme: kanal boyutları, hizalama ve RGB/BGR sırası doğrulanır.
- Sentetik veya DEMO çıktılar gerçek teleskop sonuçlarından ayrı raporlanır.
