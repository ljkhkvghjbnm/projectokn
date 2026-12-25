"""Чтение и разбор CSV-файла с каталогом Netflix."""
import csv
import io

CSV_PATH = "data/source.csv"

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def unwrap_line(line):
    """Снимает внешний слой кавычек: в этом файле каждая строка обёрнута в кавычки целиком."""
    parts = list(csv.reader(io.StringIO(line)))
    if len(parts) == 1 and len(parts[0]) == 1:
        return parts[0][0]
    return None


def parse_line(line, header_len):
    """Разбирает строку в список полей; возвращает None, если строка неполная."""
    inner = unwrap_line(line)
    if inner is None:
        return None
    fields = list(csv.reader(io.StringIO(inner)))[0]
    if len(fields) == header_len:
        return fields
    return None


def read_records(path=CSV_PATH):
    """Читает файл и возвращает список записей-словарей.

    Поддерживает оба формата данных: строки, обёрнутые во внешние кавычки
    (как в задании), и обычный CSV, где записи разорваны переносом строки
    внутри описания. Формат определяется по заголовку.
    """
    with open(path, encoding="utf-8-sig", newline="") as f:
        lines = f.read().splitlines()

    wrapped = lines[0].startswith('"')
    if wrapped:
        header = unwrap_line(lines[0]).split(",")
    else:
        header = next(csv.reader(io.StringIO(lines[0])))
    header_len = len(header)

    if not wrapped:
        # обычный CSV: csv.reader сам склеивает записи, разорванные
        # переносом строки внутри кавычек
        records = []
        for fields in csv.reader(io.StringIO("\n".join(lines[1:]))):
            if len(fields) == header_len:
                records.append(dict(zip(header, fields)))
        return records

    records = []
    buf = ""
    for line in lines[1:]:
        full_line = buf + "\n" + line if buf else line
        fields = parse_line(full_line, header_len)
        if fields is None:
            # запись разорвана переносом строки внутри описания - копим дальше
            buf = full_line
            continue
        buf = ""
        records.append(dict(zip(header, fields)))
    return records


def to_int(value):
    """Безопасное превращение строки в число; при ошибке возвращает None."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def clean_records(records):
    """Добавляет к каждой записи числовые и производные поля."""
    for r in records:
        country = r.get("country", "").strip()
        r["main_country"] = country.split(",")[0].strip() if country else "Неизвестно"

        listed = r.get("listed_in", "").strip()
        r["main_genre"] = listed.split(",")[0].strip() if listed else "Неизвестно"

        r["release_year"] = to_int(r.get("release_year"))

        minutes = None
        dur = r.get("duration", "")
        if dur.endswith(" min"):
            minutes = to_int(dur.replace(" min", ""))
        r["minutes"] = minutes

        r["month_added"] = None
        r["year_added"] = None
        parts = r.get("date_added", "").replace(",", "").split()
        if len(parts) == 3 and parts[0] in MONTHS:
            r["month_added"] = MONTHS.index(parts[0]) + 1
            r["year_added"] = to_int(parts[2])
    return records
