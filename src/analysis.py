"""Расчёты по данным Netflix: ответы на исследовательский вопрос.

Вопрос: какие жанры и страны дают больше всего контента на Netflix,
как менялся объём добавленных тайтлов по годам и месяцам и чем
отличаются крупнейшие страны-поставщики контента?
"""
import os

from load_data import read_records, clean_records


def count_rows(rows):
    """1. Сколько строк прочитано из файла."""
    return len(rows)


def films(rows):
    """Только фильмы с известной длительностью."""
    return [r for r in rows if r["type"] == "Movie" and r["minutes"] is not None]


def mean(values):
    """Среднее значение списка чисел."""
    return sum(values) / len(values) if values else 0


def mean_duration(rows):
    """2. Средняя длительность фильма, мин."""
    return mean([r["minutes"] for r in films(rows)])


def count_by_key(rows, key):
    """Сколько записей приходится на каждое значение категории."""
    counts = {}
    for r in rows:
        counts[r[key]] = counts.get(r[key], 0) + 1
    return counts


def best_category(counts):
    """3. Категория с самым большим значением."""
    return max(counts.items(), key=lambda x: x[1])


def titles_per_year(rows):
    """4. Число добавленных тайтлов по годам."""
    counts = {}
    for r in rows:
        if r["year_added"] is not None:
            counts[r["year_added"]] = counts.get(r["year_added"], 0) + 1
    return dict(sorted(counts.items()))


def titles_per_month(rows):
    """4. Число добавленных тайтлов по месяцам (1-12)."""
    counts = {}
    for r in rows:
        if r["month_added"] is not None:
            counts[r["month_added"]] = counts.get(r["month_added"], 0) + 1
    return {m: counts.get(m, 0) for m in range(1, 13)}


def compare_countries(rows, name_a, name_b):
    """5. Сравнение двух групп: двух стран-поставщиков контента."""
    result = {}
    for name in (name_a, name_b):
        sub = [r for r in rows if r["main_country"] == name]
        sub_films = films(sub)
        result[name] = {
            "тайтлов": len(sub),
            "фильмов": len(sub_films),
            "средняя_длительность": round(mean([r["minutes"] for r in sub_films]), 1),
            "доля_от_файла_%": round(100 * len(sub) / len(rows), 1),
        }
    return result


def mean_content_age(rows):
    """6. Своя производная метрика: возраст контента при добавлении на Netflix.

    Формула: год добавления на платформу минус год выпуска.
    """
    ages = []
    for r in rows:
        if r["year_added"] is not None and r["release_year"] is not None:
            ages.append(r["year_added"] - r["release_year"])
    return mean(ages) if ages else 0


def fmt(n):
    """Форматирует число с пробелами между разрядами."""
    return f"{n:,}".replace(",", " ")


def build_answers(rows):
    films_n = len(films(rows))
    genre_counts = count_by_key(rows, "main_genre")
    country_counts = count_by_key(rows, "main_country")
    best_genre, best_genre_n = best_category(genre_counts)
    best_country, best_country_n = best_category(country_counts)
    per_year = titles_per_year(rows)
    per_month = titles_per_month(rows)
    best_year, best_year_n = max(per_year.items(), key=lambda x: x[1])
    best_month, best_month_n = max(per_month.items(), key=lambda x: x[1])
    us = compare_countries(rows, "United States", "India")["United States"]
    india = compare_countries(rows, "United States", "India")["India"]

    return [
        f"Строк прочитано из файла: {fmt(count_rows(rows))}",
        f"Фильмов с известной длительностью: {fmt(films_n)}",
        f"Средняя длительность фильма: {mean_duration(rows):.1f} мин",
        f"Жанр с наибольшим числом тайтлов: {best_genre} ({fmt(best_genre_n)})",
        f"Страна с наибольшим числом тайтлов: {best_country} ({fmt(best_country_n)})",
        f"Тайтлов добавлено в пиковый {best_year} год: {fmt(best_year_n)}",
        f"Тайтлов добавлено в самый популярный месяц (декабрь): {fmt(best_month_n)}",
        f"Тайтлов добавлено в январе: {fmt(per_month[1])}",
        f"Средний возраст контента при добавлении на Netflix: {mean_content_age(rows):.1f} года",
        f"США: {fmt(us['тайтлов'])} тайтлов, средняя длительность фильма {us['средняя_длительность']} мин",
        f"Индия: {fmt(india['тайтлов'])} тайтлов, средняя длительность фильма {india['средняя_длительность']} мин",
        f"Доля фильмов от всех записей: {100 * films_n / count_rows(rows):.1f}%",
    ]


def main():
    rows = clean_records(read_records())
    answers = build_answers(rows)

    for line in answers:
        print(line)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(answers) + "\n")
    print("\nРезультаты записаны в results/answers.txt")


if __name__ == "__main__":
    main()
