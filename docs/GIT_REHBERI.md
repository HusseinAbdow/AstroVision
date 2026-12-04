# Git ve İş Birliği Rehberi

Depo: `https://github.com/HusseinAbdow/AstroVision`

## Dallar

| Dal | Sorumlu | Kapsam |
|---|---|---|
| `main` | Ortak | Entegre ve kararlı sürüm |
| `feature/wp1-input` | Mohamed | Görüntü yükleme ve ön işleme |
| `feature/wp2-denoise` | Fatima | Gürültü giderme |
| `feature/wp3-enhance` | Hussein | Parlaklık, kontrast ve renklendirme |
| `feature/wp4-adaptive` | Gülsüm | Seçici iyileştirme |
| `feature/wp5-interface` | Doğa | Arayüz ve değerlendirme |

Beş geliştirme dalı başlangıç commit'inden oluşturulmuştur. Dal listede
görünmüyorsa `git ls-remote --heads origin` ile kontrol edin; yoksa dalı
`main` üzerinden oluşturup push edin. Var olan dalın üzerine yazmayın.

## İlk Kurulum

1. GitHub davetini kabul edin.
2. Depoyu klonlayın ve sanal ortamı oluşturun.

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

3. Kendi dalınıza geçin.

```bash
git switch feature/wp1-input     # kendi dalınızı kullanın
git pull --ff-only origin feature/wp1-input
```

## Günlük Akış

```bash
git status
python -m pytest tests/test_starter.py -q
python -m pytest tests/test_wpX.py -q
git add src/ilgili_modul.py tests/test_wpX.py docs/report/WPx.md
git commit -m "feat(wpX): kısa açıklama"
git push -u origin feature/wpX-...
```

Sonraki commit'lerde `git push` yeterlidir. Yalnızca sorumlu olduğunuz
dosyaları stage edin; ilgisiz değişiklikleri commit etmeyin.

## Pull Request

1. GitHub'da base `main`, compare kendi dalınız olacak şekilde PR açın.
2. Açıklamaya yapılan işi, test komutunu, örnek sonuçları ve sınırlamaları
   yazın.
3. En az bir ekip üyesi kodu inceler.
4. Depo sorumlusu uygun PR'ı merge eder.

Doğrudan `main` dalına geliştirme kodu göndermeyin. Ortak dosyalar
(`README.md`, `requirements.txt`, `src/contracts.py`, `src/pipeline.py`,
`.gitignore`) ekip koordinasyonu olmadan değiştirilmez.

## Güncelleme ve Çakışmalar

```bash
git fetch origin
git merge origin/main
python -m pytest tests/test_wpX.py -q
git push
```

Çakışma varsa ilgili dosya sahibiyle birlikte çözün. Force push yapmayın.
Büyük FITS/ZIP dosyaları, sanal ortam, önbellekler ve kimlik bilgileri commit
edilmemelidir; `.gitignore` bu dosyaları dışlar.

## İnceleme Kontrol Listesi

- Yalnızca beklenen dosyalar değişmiş.
- İlgili testler geçiyor.
- Giriş dizisi değiştirilmemiş; boyut ve tip korunmuş.
- Ham veri, arşiv, sanal ortam veya gizli bilgi commit edilmemiş.
- Rapor katkısı gerçek sonuçlarla güncellenmiş.
