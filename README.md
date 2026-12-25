# Анализ каталога Netflix

Учебный проект: разбор CSV с каталогом Netflix и ответы на исследовательский вопрос —
какие жанры и страны дают больше всего контента, как менялся объём добавленных
тайтлов по годам и месяцам и чем отличаются крупнейшие страны-поставщики.

## Структура

```
project/
├── data/
│   └── source.csv        # исходный csv.csv (нестандартный формат: строки в кавычках, разорванные описания)
├── src/
│   ├── load_data.py      # чтение и разбор CSV (срез внешних кавычек, склейка разорванных записей)
│   ├── analysis.py       # 6 расчётов отдельными функциями + запись results/answers.txt
│   ├── numpy_block.py    # NumPy: массив, среднее/максимум, маска, таблица со срезом
│   └── make_charts.py    # 4 графика в charts/
├── results/              # создастся при запуске analysis.py (answers.txt)
├── charts/               # создастся при запуске make_charts.py (4 PNG)
├── dashboard/            # DataLens: ссылка в LINK.txt, скриншот dashboard.png
└── README.md
```

## Запуск

Из корня папки `project`:

```bash
python src/analysis.py      # расчёты и results/answers.txt
python src/numpy_block.py   # NumPy-блок
python src/make_charts.py   # графики (нужен matplotlib)
```

Зависимости: Python 3, numpy, matplotlib.

## Что получается

`results/answers.txt` — 12 строк с ответами на вопрос проекта (числа должны
совпасть с таблицей в report.md, допустимая разница ±пара записей из-за
склеенных разорванных строк).

`charts/` — по годам добавления (линия), по жанрам топ-8 (столбцы),
гистограмма длительности фильмов, год выпуска против длительности (точки).

## Сдача (GitHub)

1. По ходу работы делайте коммиты по списку из отчёта — историю смотрите преподаватели,
   поэтому коммитьте по мере выполнения, а не одним пушем в конце.
2. Что кладётся в репозиторий: `src/` (4 скрипта), `data/source.csv` (~2.4 МБ — в лимиты
   GitHub влезает свободно), `report.md`, `README.md`, `charts/` и `results/` —
   они генерируются скриптами, но коммитить их удобно как подтверждение результата.
3. Что не кладётся: `__pycache__/` и прочее из `.gitignore`.
4. После публикации дашборда добавьте `dashboard/LINK.txt` со ссылкой и
   `dashboard.png` со скриншотом.
5. Репозиторий: публичный или приватный — по требованиям преподавателя;
   если приватный, откройте доступ проверяющему. Сдавайте ссылку на репозиторий.

Типовая последовательность на своей машине:

```bash
git init
git add src data README.md report.md .gitignore
git commit -m "init project structure"
git add results charts
git commit -m "write answers to file"
git remote add origin git@github.com:<логин>/<репозиторий>.git
git push -u origin main
# затем коммиты с charts/ и dashboard/ по ходу работы
```

## DataLens

1. datalens.yandex.ru → воркспейс → подключение «Файлы CSV» → загрузить `data/source.csv` → датасет.
2. Вычисляемые поля в датасете:
   - `Минуты` = `IF(CONTAINS([duration], 'min'), INT(REPLACE([duration], ' min', '')), NULL)`
   - `Год добавления` = `INT(REGEXP_EXTRACT([date_added], '\d{4}'))`
3. Чарты: столбцы X=`listed_in`, Y=`COUNT()`; линия X=`Год добавления`, Y=`COUNT()`;
   круговая по `type`; таблица по `title`, `country`, `listed_in`, `Год добавления`, `Минуты`.
4. Селекторы: `main_country`-поле `country` и `type`. Опубликовать дашборд,
   ссылку положить в `dashboard/LINK.txt`, скриншот — в `dashboard.png`.
