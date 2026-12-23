import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from load_data import ROOT

NAMES = {"Africa": "Африка", "Americas": "Америка", "Asia": "Азия",
         "Europe": "Европа", "Oceania": "Океания"}
COLORS = {"Africa": "#bb542b", "Americas": "#396ccb", "Asia": "#008477",
          "Europe": "#7351ab", "Oceania": "#21516b"}


def new_plot(title, x_label, y_label):
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.set_title(title, fontsize=15, color="#193449", fontweight="bold", pad=16)
    ax.set_xlabel(x_label, labelpad=9)
    ax.set_ylabel(y_label, labelpad=9)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dde6ea")
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def save(fig, filename):
    fig.savefig(ROOT / "charts" / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw_charts(years, regions, rows, year):
    (ROOT / "charts").mkdir(exist_ok=True)
    fig, ax = new_plot("Ожидаемая продолжительность жизни по годам",
                       "Год", "Среднее по странам, лет")
    ax.plot(list(years), list(years.values()), marker="o", color="#007e72", linewidth=2.5)
    ax.set_xticks(list(years))
    ax.margins(y=0.16)
    for x in (min(years), max(years)):
        ax.annotate(f"{years[x]:.2f}", (x, years[x]), xytext=(0, 10),
                    textcoords="offset points", ha="center", weight="bold")
    save(fig, "by_year.png")

    keys = sorted(regions, key=regions.get, reverse=True)
    fig, ax = new_plot(f"Ожидаемая продолжительность жизни по регионам, {year}",
                       "Регион", "Среднее по странам, лет")
    bars = ax.bar([NAMES[k] for k in keys], [regions[k] for k in keys],
                  color=[COLORS[k] for k in keys], width=0.68)
    ax.set_ylim(0, max(regions.values()) * 1.14)
    ax.bar_label(bars, fmt="%.2f", padding=4)
    save(fig, "by_region.png")

    fig, ax = new_plot(f"Распределение стран по продолжительности жизни, {year}",
                       "Ожидаемая продолжительность жизни, лет", "Число стран и территорий")
    values = [r["lifeExp"] for r in rows]
    ax.hist(values, bins=range(35, 91, 5), color="#246c91", edgecolor="white")
    ax.set_xticks(range(35, 91, 5))
    save(fig, "histogram.png")

    fig, ax = new_plot(f"ВВП на душу населения и продолжительность жизни, {year}",
                       "ВВП на душу населения, долл.", "Ожидаемая продолжительность жизни, лет")
    for key in keys:
        group = [r for r in rows if r["continent"] == key]
        x = [r["gdpPercap"] for r in group]
        y = [r["lifeExp"] for r in group]
        ax.scatter(x, y, color=COLORS[key], label=NAMES[key], alpha=0.82,
                   s=43, edgecolors="white", linewidths=0.5)
    ax.legend(loc="lower right", frameon=False)
    save(fig, "scatter.png")
