"""Построение четырёх графиков по данным Netflix в папку charts/."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from load_data import read_records, clean_records
import analysis


def save(fig, name):
    fig.savefig(f"charts/{name}", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    rows = clean_records(read_records())
    os.makedirs("charts", exist_ok=True)

    # 1. Линия: тайтлы по годам добавления
    per_year = analysis.titles_per_year(rows)
    years = list(per_year.keys())
    counts = list(per_year.values())

    fig, ax = plt.subplots()
    ax.plot(years, counts, marker="o")
    ax.set_title("Тайтлы, добавленные на Netflix по годам")
    ax.set_xlabel("Год добавления")
    ax.set_ylabel("Количество тайтлов")
    ax.grid(True, alpha=0.3)
    save(fig, "by_year.png")

    # 2. Столбцы: тайтлы по жанрам (топ-8)
    genre_counts = analysis.count_by_key(rows, "main_genre")
    top_genres = sorted(genre_counts.items(), key=lambda x: -x[1])[:8]
    names = [g for g, _ in top_genres]
    nums = [n for _, n in top_genres]

    fig, ax = plt.subplots()
    ax.bar(names, nums)
    ax.set_title("Тайтлы по жанрам (топ-8)")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Количество тайтлов")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", rotation=30)
    save(fig, "by_genre.png")

    # 3. Гистограмма: распределение длительности фильмов
    film_rows = analysis.films(rows)
    minutes = [r["minutes"] for r in film_rows]

    fig, ax = plt.subplots()
    ax.hist(minutes, bins=30)
    ax.set_title("Распределение длительности фильмов")
    ax.set_xlabel("Длительность, мин")
    ax.set_ylabel("Число фильмов")
    save(fig, "duration_hist.png")

    # 4. Точки: год выпуска против длительности фильма
    xs = [r["release_year"] for r in film_rows]
    ys = [r["minutes"] for r in film_rows]

    fig, ax = plt.subplots()
    ax.scatter(xs, ys, s=12, alpha=0.4)
    ax.set_title("Длительность фильма и год выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Длительность, мин")
    ax.grid(True, alpha=0.3)
    save(fig, "year_vs_duration.png")

    print("Графики сохранены в charts/: by_year.png, by_genre.png, duration_hist.png, year_vs_duration.png")


if __name__ == "__main__":
    main()
