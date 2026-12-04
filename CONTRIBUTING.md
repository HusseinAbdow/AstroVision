# Katkı Rehberi

AstroVision'a katkı sağlarken aşağıdaki kurallara uyun.

## Başlangıç

1. GitHub davetini kabul edin.
2. Depoyu klonlayın ve sanal ortamı oluşturun.
3. Kendi görev belgenizi ve [ortak sözleşmeyi](docs/ORTAK_SOZLESME.md) okuyun.
4. Size ait `feature/wpX-*` dalına geçin.

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch feature/wp1-input  # kendi dalınız
```

## Çalışma Kuralları

- Yalnızca sorumlu olduğunuz dosyaları değiştirin.
- `main` dalına doğrudan geliştirme göndermeyin.
- Ortak dosyaları (kök README, `requirements.txt`, `src/contracts.py`,
  `src/pipeline.py`, `.gitignore`) ekip koordinasyonu olmadan değiştirmeyin.
- Giriş görüntüsünü yerinde değiştirmeyin; boyut ve veri tipini koruyun.
- Ham FITS dosyalarını, ZIP arşivlerini, sanal ortamı ve kimlik bilgilerini
  commit etmeyin.
- Gerçek deneylerden elde edilen işlenmiş astronomik görüntüleri raporlarda ve
  deneylerde paylaşabilirsiniz.
- Uydurulmuş deney sonucu üretmeyin.
- Yapay görüntüleri gerçek gözlem olarak sunmayın.
- Uygulanmamış algoritmaların sonuçlarını gerçekleştirilmiş gibi göstermeyin.

## Test

```bash
python -m pytest tests/test_starter.py -q
python -m pytest tests/test_wpX.py -q
```

Algoritmalar tamamlanmadan ilgili kabul testlerinin başarısız olması
beklenir. Testleri yalnızca başarılı görünmek için değiştirmeyin.

## Commit ve Pull Request

```bash
git status
git add src/ilgili_modul.py tests/test_wpX.py docs/report/WPx.md
git commit -m "feat(wpX): kısa ve anlamlı açıklama"
git push -u origin feature/wpX-...
```

GitHub'da base `main`, compare kendi dalınız olacak şekilde Pull Request
açın. Açıklamada yapılan işi, test komutunu, örnek sonuçları ve sınırlamaları
belirtin. En az bir ekip üyesi kodu inceler; depo sorumlusu merge eder.

## Deney Çıktıları

Gerçek deneylerden elde edilen işlenmiş astronomik görüntüler rapor ve
deneylerde kullanılabilir. Küçük ve rapora gerekli çıktılar `results/wpX/`
altında PR ile paylaşılır. Büyük çıktılar, ham veri ve arşivler Git dışında
onaylı ortak depolama üzerinden paylaşılır.

Paylaşılan görüntülerin gerçek bir deneyde üretildiği, kullanılan yöntem ve
parametrelerle birlikte belirtilir. Uydurulmuş sonuçlar, sahte gözlem verisi ve
uygulanmamış yöntemlerin çıktıları paylaşılmaz.
