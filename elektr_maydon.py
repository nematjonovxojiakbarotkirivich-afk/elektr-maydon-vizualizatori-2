"""
Elektr maydon vizualizatori
---------------------------
Ixtiyoriy nuqtaviy zaryadlar tizimi uchun maydon kuch chiziqlari va
ekvipotensial chiziqlarni superpozitsiya prinsipi asosida chizadi.

Fizik asos:
    E(r) = sum_i  k * q_i * (r - r_i) / |r - r_i|^3      (maydon kuchlanganligi)
    V(r) = sum_i  k * q_i / |r - r_i|                    (potensial)
"""

import numpy as np
import matplotlib.pyplot as plt

K = 8.9875517923e9  # Kulon doimiysi, N*m^2/C^2


class Zaryad:
    """Nuqtaviy zaryad: koordinatalari (x, y) va qiymati q (Kulon)."""

    def __init__(self, x, y, q):
        self.x = x
        self.y = y
        self.q = q


def maydon(zaryadlar, X, Y):
    """Superpozitsiya prinsipi: barcha zaryadlar maydonini vektor ko'rinishida qo'shadi."""
    Ex = np.zeros_like(X, dtype=float)
    Ey = np.zeros_like(Y, dtype=float)
    for z in zaryadlar:
        dx = X - z.x
        dy = Y - z.y
        r3 = (dx**2 + dy**2) ** 1.5
        r3 = np.where(r3 < 1e-12, np.nan, r3)  # zaryad ichidagi singulyarlikdan qochish
        Ex += K * z.q * dx / r3
        Ey += K * z.q * dy / r3
    return Ex, Ey


def potensial(zaryadlar, X, Y):
    """Superpozitsiya prinsipi: skalyar potensiallar yig'indisi."""
    V = np.zeros_like(X, dtype=float)
    for z in zaryadlar:
        r = np.sqrt((X - z.x) ** 2 + (Y - z.y) ** 2)
        r = np.where(r < 1e-6, np.nan, r)
        V += K * z.q / r
    return V


def chizish(zaryadlar, sarlavha, fayl=None, chegara=3.0, zichlik=400,
            kuch_chiziqlari=True, ekvipotensial=True):
    """Kuch chiziqlari (streamplot) va ekvipotensial chiziqlarni (contour) chizadi."""
    x = np.linspace(-chegara, chegara, zichlik)
    y = np.linspace(-chegara, chegara, zichlik)
    X, Y = np.meshgrid(x, y)

    Ex, Ey = maydon(zaryadlar, X, Y)
    V = potensial(zaryadlar, X, Y)

    fig, ax = plt.subplots(figsize=(7, 7))

    if ekvipotensial:
        # Potensialni logarifmik shkalada kesib, ekvipotensial chiziqlar sonini boshqaramiz
        Vk = np.clip(V, -np.nanpercentile(np.abs(V), 92), np.nanpercentile(np.abs(V), 92))
        ax.contour(X, Y, Vk, levels=25, cmap="coolwarm", linewidths=1.0)

    if kuch_chiziqlari:
        E = np.hypot(Ex, Ey)
        # Yo'nalishni saqlab, kattalikni yumshatamiz (chiziqlar tekis taqsimlansin)
        Ex_n = Ex / E
        Ey_n = Ey / E
        ax.streamplot(X, Y, Ex_n, Ey_n, color="black", density=1.6,
                      linewidth=0.8, arrowsize=1.1)

    for z in zaryadlar:
        rang = "red" if z.q > 0 else "blue"
        ax.plot(z.x, z.y, "o", color=rang, markersize=14,
                markeredgecolor="black", zorder=5)
        ax.text(z.x, z.y, "+" if z.q > 0 else "−", color="white",
                ha="center", va="center", fontsize=12, fontweight="bold", zorder=6)

    ax.set_xlim(-chegara, chegara)
    ax.set_ylim(-chegara, chegara)
    ax.set_aspect("equal")
    ax.set_xlabel("x, m")
    ax.set_ylabel("y, m")
    ax.set_title(sarlavha)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    if fayl:
        fig.savefig(fayl, dpi=150)
    return fig


if __name__ == "__main__":
    nC = 1e-9

    # 1) Yakka musbat zaryad
    chizish([Zaryad(0, 0, +1 * nC)], "1-holat: yakka musbat zaryad", "rasm1.png")

    # 2) Elektr dipol
    chizish([Zaryad(-1, 0, +1 * nC), Zaryad(1, 0, -1 * nC)],
            "2-holat: elektr dipol (+q va −q)", "rasm2.png")

    # 3) Ikkita bir xil ishorali zaryad
    chizish([Zaryad(-1, 0, +1 * nC), Zaryad(1, 0, +1 * nC)],
            "3-holat: ikkita musbat zaryad", "rasm3.png")

    # 4) Kvadrupol (to'rtta zaryad)
    chizish([Zaryad(-1, -1, +1 * nC), Zaryad(1, 1, +1 * nC),
             Zaryad(-1, 1, -1 * nC), Zaryad(1, -1, -1 * nC)],
            "4-holat: kvadrupol (4 ta zaryad)", "rasm4.png")

    # 5) Turli kattalikdagi zaryadlar (+2q, -q)
    chizish([Zaryad(-1.2, 0, +2 * nC), Zaryad(1.2, 0, -1 * nC)],
            "5-holat: +2q va −q zaryadlar", "rasm5.png")

    plt.show()
