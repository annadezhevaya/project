from load_data import load_data

def count_tracks(records: list[dict]) -> int:
    return len(records)

def average_popularity(records: list[dict]) -> float:
    total = 0.0
    count = 0
    for rec in records:
        total += float(rec["popularity"])
        count += 1
    return round(total / count, 2)

def average_by_artist(records: list[dict]) -> dict:
    total = {}
    count = {}
    for rec in records:
        artist = rec["selected_artist"]
        total[artist] = total.get(artist, 0.0) + float(rec["popularity"])
        count[artist] = count.get(artist, 0) + 1
    return {a: round(total[a] / count[a], 2) for a in total}

def best_artist(records: list[dict]) -> str:
    averages = average_by_artist(records)
    return max(averages, key=averages.get)

def average_by_year(records: list[dict]) -> dict:
    total = {}
    count = {}
    for rec in records:
        year = int(rec["year"])
        total[year] = total.get(year, 0.0) + float(rec["popularity"])
        count[year] = count.get(year, 0) + 1
    return {y: round(total[y] / count[y], 2) for y in total}

def track_type(rec: dict) -> str:
    artists = rec["artist_name"].split(", ")
    if len(artists) == 1:
        return "Соло"
    else:
        return "Коллаборация"
    
def average_by_type(records: list[dict]) -> dict:
    total = {}
    count = {}
    for rec in records:
        kind = track_type(rec)
        total[kind] = total.get(kind, 0.0) + float(rec["popularity"])
        count[kind] = count.get(kind, 0) + 1
    return {k: round(total[k] / count[k], 2) for k in total}

def average_artist_count(records: list[dict]) -> float:
    total = 0
    count = 0
    for rec in records:
        artists = rec["artist_name"].split(", ")
        total += len(artists)
        count += 1
    return round(total / count, 2)

def format_report(records):
    text = "Анализ музыкальных треков\n\n"
    text += f"Количество треков: {count_tracks(records)}\n"
    text += f"Средняя популярность: {average_popularity(records)}\n"
    text += "\nПопулярность по артистам:\n"
    averages = average_by_artist(records)
    for artist in averages:
        text += f"{artist}: {averages[artist]}\n"
    text += f"\nЛидер по популярности: {best_artist(records)}\n"
    text += "\nПопулярность по годам:\n"
    years = average_by_year(records)
    for year in sorted(years):
        text += f"{year}: {years[year]}\n"
    text += "\nПопулярность по типам треков:\n"
    types = average_by_type(records)
    for kind in types:
        text += f"{kind}: {types[kind]}\n"
    text += f"\nСреднее количество исполнителей: {average_artist_count(records)}\n"
    return text

records = load_data()
report = format_report(records)
print(report)

with open("results/answers.txt", "w", encoding="utf-8") as out:
    out.write(report)