import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from load_data import load_data

charts = Path("charts")
charts.mkdir(exist_ok=True)
records = load_data()

total = {}
count = {}

for rec in records:
    year = int(rec["year"])
    total[year] = total.get(year, 0.0) + float(rec["popularity"])
    count[year] = count.get(year, 0) + 1

years = sorted(total)
popularity = [total[y] / count[y] for y in years]

fig, ax = plt.subplots()
ax.plot(years, popularity, marker="o")
ax.set_title("Средняя популярность треков по годам выпуска")
ax.set_xlabel("Год выпуска")
ax.set_ylabel("Популярность, баллы")
ax.grid()

fig.savefig(charts / "01_popularity_by_year.png", dpi=160, bbox_inches="tight")
plt.show()


total = {}
count = {}

for rec in records:
    artist = rec["selected_artist"]
    total[artist] = total.get(artist, 0.0) + float(rec["popularity"])
    count[artist] = count.get(artist, 0) + 1

artists = list(total)
popularity = [round(total[a] / count[a], 2) for a in artists]

fig, ax = plt.subplots(figsize=(11, 5))
bars = ax.bar(artists, popularity)
ax.set_title("Средняя популярность треков по артистам")
ax.set_xlabel("Артист")
ax.set_ylabel("Популярность, баллы")
ax.bar_label(bars)
ax.set_ylim(0, 100)

fig.savefig(charts / "02_popularity_by_artist.png", dpi=160, bbox_inches="tight")
plt.show()


popularity = np.array([float(rec["popularity"]) for rec in records])

fig, ax = plt.subplots()

ax.hist(popularity, bins=10, edgecolor="black")
ax.set_title("Распределение популярности треков")
ax.set_xlabel("Популярность, баллы")
ax.set_ylabel("Количество треков")
ax.set_xlim(0, 100)

fig.savefig(charts / "03_popularity_histogram.png", dpi=160, bbox_inches="tight")
plt.show()


duration = np.array([float(rec["duration_ms"]) for rec in records])
popularity = np.array([float(rec["popularity"]) for rec in records])

duration = duration / 60000

fig, ax = plt.subplots()

ax.scatter(duration, popularity, alpha=0.5)
ax.set_title("Связь длительности и популярности треков")
ax.set_xlabel("Длительность, мин")
ax.set_ylabel("Популярность, баллы")
ax.grid()

fig.savefig(charts / "04_duration_popularity.png", dpi=160, bbox_inches="tight")
plt.show()