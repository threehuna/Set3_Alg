import math
import numpy as np
import matplotlib.pyplot as plt

x1, y1, r1 = 1.0, 1.0, 1.0
x2, y2, r2 = 1.5, 2.0, math.sqrt(5) / 2.0
x3, y3, r3 = 2.0, 1.5, math.sqrt(5) / 2.0

# точная площадь из условия
S_true = 0.25 * math.pi + 1.25 * math.asin(0.8) - 1.0


def get_box(kind: str):

    if kind == "narrow":
        left = max(x1 - r1, x2 - r2, x3 - r3)
        right = min(x1 + r1, x2 + r2, x3 + r3)
        bottom = max(y1 - r1, y2 - r2, y3 - r3)
        top = min(y1 + r1, y2 + r2, y3 + r3)
    else:
        left = min(x1 - r1, x2 - r2, x3 - r3)
        right = max(x1 + r1, x2 + r2, x3 + r3)
        bottom = min(y1 - r1, y2 - r2, y3 - r3)
        top = max(y1 + r1, y2 + r2, y3 + r3)
    return left, right, bottom, top


def mc_area(N: int, kind: str, rng: np.random.Generator) -> float:
    left, right, bottom, top = get_box(kind)
    w = right - left
    h = top - bottom
    rect_area = w * h

    xs = left + w * rng.random(N)
    ys = bottom + h * rng.random(N)

    inside1 = (xs - x1) ** 2 + (ys - y1) ** 2 <= r1 * r1
    inside2 = (xs - x2) ** 2 + (ys - y2) ** 2 <= r2 * r2
    inside3 = (xs - x3) ** 2 + (ys - y3) ** 2 <= r3 * r3

    inside_all = inside1 & inside2 & inside3

    return rect_area * inside_all.mean()


Ns = list(range(100, 100001, 500))

areas_narrow = []
areas_wide = []
rel_err_narrow = []
rel_err_wide = []

rng_narrow = np.random.default_rng(12345)
rng_wide = np.random.default_rng(54321)

for N in Ns:
    s_n = mc_area(N, "narrow", rng_narrow)
    s_w = mc_area(N, "wide", rng_wide)

    areas_narrow.append(s_n)
    areas_wide.append(s_w)

    rel_err_narrow.append(abs(s_n - S_true) / S_true)
    rel_err_wide.append(abs(s_w - S_true) / S_true)


plt.figure(figsize=(10, 5))
plt.plot(Ns, areas_narrow, label="Узкий прямоугольник")
plt.plot(Ns, areas_wide, color ="red", label="Широкий прямоугольник")
plt.axhline(S_true, linestyle="--", color="gray", label="Точное значение S")
plt.xlabel("N (число случайных точек)")
plt.ylabel("Оценка площади")
plt.title("Зависимость оценки площади от N и масштаба прямоугольника")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(Ns, rel_err_narrow, label="Узкий прямоугольник")
plt.plot(Ns, rel_err_wide, color="red", label="Широкий прямоугольник")
plt.xlabel("N (число случайных точек)")
plt.ylabel("Относительная ошибка")
plt.title("Зависимость относительной ошибки от N и масштаба прямоугольника")
plt.yscale("log")  # логарифмическая шкала по Y
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

