# WP4 — Seçici Görüntü İyileştirme ve Maskeleme

- **Sorumlu:** Gülsüm
- **İş paketi:** WP4
- **Git dalı:** `feature/wp4-adaptive`
- **Sorumlu dosyalar:** `src/adaptive.py`, `tests/test_wp4.py`,
  `docs/report/WP4.md`, `results/wp4/`

Önce [ortak teknik sözleşmeyi](../ORTAK_SOZLESME.md) okuyun.

## Görevin Amacı

Parlaklık tabanlı yumuşak bir maske ile karanlık bölgelerde iyileştirmeyi
artırmak, parlak bölgeleri korumak ve global iyileştirme ile seçici
iyileştirmeyi karşılaştırmak. Modül çıktısı ortak gri tonlu standarda uyar.

## Teknik Kapsam

- Parlaklık tabanlı maske üretimi.
- Karanlık bölgelerin aday görüntüden seçici biçimde iyileştirilmesi.
- Parlak bölgelerin korunması.
- Ağırlıklı harmanlama ve ayarlanabilir `strength`.
- Maske çıktısının ayrıca döndürülmesi.
- Global ve seçici sonuçların karşılaştırılması.
- Parametre doğrulaması ve `strength=0` durumunda girişin korunması.

WP4 kapsamında astronomik renklendirme geliştirilmez. Çıktı iki boyutlu,
`uint8` gri tonlu görüntüdür.

## Yöntemler ve Kütüphaneler

Eşikleme mantığı, piksel bazlı yumuşak ağırlık, NumPy harmanlama ve
`cv2.addWeighted` kavramı. Sabit `addWeighted` tek başına yeterli değildir;
değişken ağırlık ekip tarafından geliştirilir. Önerilen ağırlık:

```text
mask = strength * clip((threshold - image_float) / softness, 0, 1)
output = image * (1 - mask) + candidate * mask
```

## Fonksiyon Sözleşmesi

```python
selective_enhance(image, candidate, *, threshold=110, strength=0.8,
                  softness=30) -> (np.ndarray, np.ndarray)
```

`image` ve `candidate` aynı boyutta `uint8` olmalıdır. Çıktı `uint8`, maske
`float32` ve [0,1] aralığında olmalıdır. `softness > 0`, `strength` [0,1],
`threshold` [0,255] aralığında doğrulanır.

## Bağımsız Geliştirme

WP2, WP3 veya WP5 tamamlanmasını beklemeyin. Testlerde basit bir aday görüntü
(örneğin `np.clip(image.astype(float) * 1.8, 0, 255).astype(np.uint8)`)
üretilebilir. Gerçek aday daha sonra ortak işlem hattından gelir. Diğer iş
paketlerinin modüllerini import etmeyin.

## Test Komutları

```bash
python -m pytest tests/test_wp4.py -q
python -m pytest tests/test_starter.py -q
```

## Git Akışı

```bash
git clone https://github.com/HusseinAbdow/AstroVision.git
cd AstroVision
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git switch feature/wp4-adaptive
# geliştirme sonrası
git add src/adaptive.py tests/test_wp4.py docs/report/WP4.md
git commit -m "feat(wp4): add luminance-based selective enhancement"
git push -u origin feature/wp4-adaptive
```

`main` dalına doğrudan geliştirme gönderilmez. Ortak dosyalar ekip
koordinasyonu olmadan değiştirilmez.

## Deneysel Çıktı ve Rapor

En az iki görüntüde farklı `threshold` ve `strength` değerleri denenir.
Global aday, seçici sonuç ve maske aynı ölçekte gösterilir. Parlak bölge
koruması ve karanlık bölge kazancı gerçek ölçümlerle `docs/report/WP4.md`
içine yazılır. Seçili küçük çıktılar `results/wp4/` altında paylaşılır.

## Tamamlanma Kriterleri

- Çıktı ve maske aynı boyuttadır.
- Maske `float32` ve [0,1] aralığındadır.
- `strength=0` girişi aynen döndürür.
- Eşik üstü pikseller korunur; karanlık bölgeler adaydan katkı alır.
- Giriş ve aday dizileri değiştirilmez.
- `tests/test_wp4.py` geçer; rapor katkısı doldurulur.

## Teslim Süreci

6 Aralık 2026, 18.00'e kadar `feature/wp4-adaptive` dalında Pull Request açılır.
PR açıklamasında maske formülü, parametreler, test komutu, sonuçlar ve
sınırlamalar belirtilir. 7 Aralık entegrasyon çalışmasına katılınır.
