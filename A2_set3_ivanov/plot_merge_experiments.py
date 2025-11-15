import numpy as np
import matplotlib.pyplot as plt

CSV_FILE = "results320.csv"

data = np.genfromtxt(
    CSV_FILE,
    delimiter=",",
    names=True,
    dtype=None,
    encoding="utf-8"
)

type_names = {
    0: "Случайные массивы",
    1: "Обратная сортировка (по невозрастанию)",
    2: "Почти отсортированные массивы"
}

algo_labels = {
    "standard": "mergeSort (чистый MERGE SORT)",
    "hybrid": "MERGE+INSERTION SORT (threshold = 320)"
}

types_to_plot = [0, 1, 2]

for t in types_to_plot:
    mask_type = (data["type"] == t)
    subset = data[mask_type]

    mask_std = (subset["algo"] == "standard")
    mask_hyb = (subset["algo"] == "hybrid")

    std_data = subset[mask_std]
    hyb_data = subset[mask_hyb]

    std_order = np.argsort(std_data["n"])
    hyb_order = np.argsort(hyb_data["n"])

    n_std = std_data["n"][std_order]
    t_std = std_data["avg_ms"][std_order]

    n_hyb = hyb_data["n"][hyb_order]
    t_hyb = hyb_data["avg_ms"][hyb_order]

    plt.figure(figsize=(8, 5))

    plt.plot(n_std, t_std, marker="o", linewidth=1.2, label=algo_labels["standard"])
    plt.plot(n_hyb, t_hyb, marker="s", linewidth=1.2, color = "red", label=algo_labels["hybrid"])

    plt.xlabel("Размер массива n")
    plt.ylabel("Время, мс (среднее)")
    plt.title(type_names.get(t, f"Тип {t}"))
    plt.grid(True, alpha=0.3)
    plt.legend()

plt.show()
