"""Блок NumPy: массивы из тех же данных Netflix."""
import numpy as np

from load_data import read_records, clean_records


def main():
    rows = clean_records(read_records())
    films = [r for r in rows if r["type"] == "Movie" and r["minutes"] is not None]

    # массив длительностей фильмов
    values = np.array([r["minutes"] for r in films])
    print("shape:", values.shape)
    print("среднее и максимум:", round(values.mean(), 1), values.max())

    # сколько фильмов длиннее среднего
    above_average = values[values > values.mean()]
    print("фильмов длиннее среднего:", len(above_average))

    # маленькая таблица из двух числовых столбцов: длительность и год выпуска
    table = np.array([[r["minutes"], r["release_year"]] for r in films])
    print("таблица shape:", table.shape)
    print("срез [первые 3 строки, 2 столбца]:")
    print(table[:3, :2])


if __name__ == "__main__":
    main()
