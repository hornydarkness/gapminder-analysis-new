import numpy as np

from load_data import ROOT, load_data
from plots import NAMES, draw_charts


def average(values):
    return sum(values) / len(values)


def group_means(rows, field):
    # Сначала собираем списки значений по годам или регионам.
    groups = {}
    for row in rows:
        key = row[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(row["lifeExp"])

    result = {}
    for key in sorted(groups):
        result[key] = average(groups[key])
    return result


def average_gdp(rows):
    # Для каждой строки получаем ВВП страны в миллиардах долларов.
    totals = []
    for row in rows:
        gdp = row["pop"] * row["gdpPercap"] / 1_000_000_000
        totals.append(gdp)
    return average(totals)


def numpy_results(rows):
    values = np.array([row["lifeExp"] for row in rows])
    above_average = values[values > values.mean()]
    table = np.array([[row["lifeExp"], row["gdpPercap"]] for row in rows])
    return [
        "NumPy",
        f"Форма массива lifeExp: {values.shape}",
        f"Среднее: {values.mean():.2f} года",
        f"Максимум: {values.max():.3f} года",
        f"Значений выше среднего: {len(above_average)}",
        f"Форма таблицы: {table.shape}",
        "Первые три строки (lifeExp, gdpPercap):",
        str(table[:3, :2]),
    ]


def main():
    rows = load_data()
    years = group_means(rows, "year")
    first = min(years)
    last = max(years)
    start_rows = [r for r in rows if r["year"] == first]
    end_rows = [r for r in rows if r["year"] == last]
    start = group_means(start_rows, "continent")
    end = group_means(end_rows, "continent")
    growth = {key: end[key] - start[key] for key in end}
    leader = max(end, key=end.get)
    fastest = max(growth, key=growth.get)
    mean_life = average([r["lifeExp"] for r in rows])

    lines = [
        f"1. Строк без заголовка: {len(rows)}",
        f"Стран и территорий: {len(set(r['country'] for r in rows))}",
        f"2. Средняя ожидаемая продолжительность жизни по всем строкам: {mean_life:.2f} года",
        f"3. Лидер в {last} году: {NAMES[leader]} ({end[leader]:.2f} года)",
        "4. Среднее по странам и территориям за каждый год, лет:",
    ]
    for year, value in years.items():
        lines.append(f"   {year} — {value:.2f}")
    lines.append(f"Изменение среднего за весь период: {years[last] - years[first]:+.2f} года")
    lines.append(f"\nРегионы | {first} | {last} | изменение, лет")
    for key in sorted(end, key=end.get, reverse=True):
        lines.append(f"{NAMES[key]} | {start[key]:.3f} | {end[key]:.2f} | {growth[key]:+.2f}")
    lines += [
        f"Наибольший прирост: {NAMES[fastest]} ({growth[fastest]:+.2f} года)",
        "\n5. Разница между Европой и Азией (Европа минус Азия):",
        f"   {first} — {start['Europe'] - start['Asia']:.2f} года",
        f"   {last} — {end['Europe'] - end['Asia']:.2f} года",
        "6. ВВП страны, млрд долл. = pop * gdpPercap / 1 000 000 000",
        f"Среднее по всем строкам: {average_gdp(rows):.2f} млрд долл.",
        f"Среднее по странам и территориям за {last} год: {average_gdp(end_rows):.2f} млрд долл.",
        "",
    ]
    count = sum(1 for r in end_rows if 70 <= r["lifeExp"] < 75)
    lines.append(f"От 70 включительно до 75 лет в {last} году: {count} стран и территорий")
    lines.append("")
    lines.extend(numpy_results(rows))
    answer = "\n".join(lines)
    print(answer)
    folder = ROOT / "results"
    folder.mkdir(exist_ok=True)
    (folder / "answers.txt").write_text(answer + "\n", encoding="utf-8")
    draw_charts(years, end, end_rows, last)


if __name__ == "__main__":
    main()
