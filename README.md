# Коллаборации и сольные треки популярных артистов

**Автор:** Дежевая Анна Александровна, группа ММ-6

## Вопрос
Чем коллаборации отличаются от сольных треков по популярности и как менялась популярность треков в 2010–2020 годах?

## Данные
Источник: [Spotify Tracks Dataset, Kaggle](https://www.kaggle.com/datasets/gauthamvijayaraj/spotify-tracks-dataset-updated-every-week).

Файл `data/source.csv` — выборка из исходного набора (640 треков):

- годы 2010–2020;
- артисты: Ed Sheeran, Taylor Swift, The Weeknd, Rihanna, Shakira, Justin Bieber, Sia, Madonna;
- из повторов одной песни оставлена самая популярная версия;
- по 80 треков на артиста: до 40 коллабораций, остальные сольные, выбор случайный;
- добавлена колонка `main_artist`.

## Как запустить
Нужны библиотеки NumPy и Matplotlib. Команды выполняются из папки проекта:

```
pip install numpy matplotlib
python src/load_data.py
python src/analysis.py
python src/numpy_analysis.py
python src/visualization.py
```

Результаты расчётов — в `results/answers.txt`, графики — в `charts/`.

## Дашборд
Публичная ссылка — в `dashboard/LINK.txt`, скриншот — в `dashboard/dashboard.png`.
