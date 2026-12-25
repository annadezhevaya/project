import numpy as np
from load_data import load_data

records = load_data()
values = np.array([float(rec["popularity"]) for rec in records])

print("Форма массива:", values.shape)
print("Количество измерений:", values.ndim)
print("Количество элементов:", values.size)
print("Тип данных:", values.dtype)
print("Средняя популярность:", round(values.mean(), 2))
print("Максимальная популярность:", values.max())

above_average = values[values > values.mean()]
print("Количество треков выше среднего:", len(above_average))

table = np.array([
    [float(rec["popularity"]), float(rec["duration_ms"])]
    for rec in records
])

print("\nФорма таблицы:", table.shape)
print("Количество измерений:", table.ndim)
print("Первые три строки таблицы:")
print(table[:3, :2])