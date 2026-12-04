# WP4 — Seçici Görüntü İyileştirme ve Maskeleme

**Yazar:** Gülsüm  
**İlgili dosyalar:** `src/adaptive.py`, `tests/test_wp4.py`, `results/wp4/`

## Yöntemin amacı

Parlaklık tabanlı yumuşak maske ile karanlık bölgeleri seçici olarak
iyileştirmek ve parlak bölgeleri korumak.

## Kullanılan algoritmalar

- Parlaklık tabanlı yumuşak maske.
- Değişken ağırlıklı harmanlama.
- Eşik ve yumuşaklık parametreleri.

## Fonksiyonlar ve parametreler

```python
selective_enhance(image, candidate, *, threshold=110, strength=0.8,
                  softness=30) -> (output, mask)
```

| Parametre | Varsayılan | Açıklama |
|---|---|---|
| `threshold` | 110 | Maske eşiği |
| `strength` | 0.8 | Maksimum harmanlama ağırlığı |
| `softness` | 30 | Geçiş yumuşaklığı |

```text
mask = strength * clip((threshold - image_float) / softness, 0, 1)
output = image * (1 - mask) + candidate * mask
```

## Deney görüntüleri

| Görüntü | Candidate kaynağı | Parametreler |
|---|---|---|
| | | |

## Elde edilen gerçek sonuçlar

> Deneyler henüz yapılmadı. Bu bölüm gerçek ölçümlerle doldurulacaktır.

| Görüntü | Global sonuç | Seçici sonuç | Maske ölçümü |
|---|---|---|---|
| | | | |

## Yöntem karşılaştırmaları

Global iyileştirme ile seçici iyileştirme; parlak bölge koruması ve karanlık
bölge kazancı açısından karşılaştırılacaktır.

## Sınırlamalar

Eşik seçimi görüntüye bağlıdır; yanlış eşik istenmeyen bölgeleri de
etkileyebilir.

## Kaynaklar

- OpenCV harmanlama belgeleri.
- NumPy maskeleme ve vektörel işlemler.
