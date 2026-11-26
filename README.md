# Elektr maydon vizualizatori

Python yordamida ixtiyoriy nuqtaviy zaryadlar tizimi uchun **maydon kuch chiziqlari** va **ekvipotensial chiziqlarni** superpozitsiya prinsipi asosida chizadigan dastur.

## Fizik asos

- Maydon kuchlanganligi: `E(r) = Σ k·qᵢ·(r − rᵢ) / |r − rᵢ|³`
- Potensial: `V(r) = Σ k·qᵢ / |r − rᵢ|`
- Kuch chiziqlari ekvipotensial chiziqlarga doim perpendikulyar (`E = −∇V`).

## O'rnatish va ishga tushirish

```bash
pip install -r requirements.txt
python elektr_maydon.py
```

Dastur 5 ta holat uchun rasm yaratadi (`rasm1.png` … `rasm5.png`).

## O'z zaryadlaringizni qo'shish

```python
from elektr_maydon import Zaryad, chizish
chizish([Zaryad(-1, 0, 1e-9), Zaryad(1, 0, -1e-9)], "Mening holatim", "natija.png")
```

`Zaryad(x, y, q)` — koordinatalar metrda, zaryad Kulonda.

## Natijalar

| Yakka zaryad | Dipol |
|---|---|
| ![1](rasm1.png) | ![2](rasm2.png) |

| Ikkita musbat zaryad | Kvadrupol |
|---|---|
| ![3](rasm3.png) | ![4](rasm4.png) |

![5](rasm5.png)

## Muallif

Nematjonov Xo'jiakbar — Fizika fanidan mustaqil ish
