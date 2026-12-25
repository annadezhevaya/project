import os
from load_data import load_data


def count_artists(record: dict) -> int:
    parts = record["artist_name"].split(",")
    return len(parts)


def average_popularity(records: list[dict]) -> float:
    total = 0
    for rec in records:
        total += int(rec["popularity"])
    return total / len(records)


def average_by_column(records: list[dict], column: str) -> dict:
    total = {}
    count = {}
    for rec in records:
        key = rec[column]
        total[key] = total.get(key, 0) + int(rec["popularity"])
        count[key] = count.get(key, 0) + 1
    return {key: total[key] / count[key] for key in total}


def best_artist(records: list[dict]) -> str:
    averages = average_by_column(records, "main_artist")
    return max(averages, key=averages.get)


def split_solo_collab(records: list[dict]) -> tuple:
    solo = []
    collabs = []
    for rec in records:
        if count_artists(rec) == 1:
            solo.append(rec)
        else:
            collabs.append(rec)
    return solo, collabs


def average_artists(records: list[dict]) -> float:
    total = 0
    for rec in records:
        total += count_artists(rec)
    return total / len(records)


def format_report(records: list[dict]) -> str:
    artist = best_artist(records)
    artist_value = average_by_column(records, "main_artist")[artist]
    years = average_by_column(records, "year")
    solo, collabs = split_solo_collab(records)

    lines = []
    lines.append("Строк в файле: " + str(len(records)))
    lines.append("Средняя популярность: " + str(round(average_popularity(records), 1)))
    lines.append("Самый популярный артист: " + artist)
    lines.append("Его средняя популярность: " + str(round(artist_value, 1)))
    for year in sorted(years):
        lines.append("Популярность в " + year + " году: " + str(round(years[year], 1)))
    lines.append("Соло, треков: " + str(len(solo)))
    lines.append("Соло, популярность: " + str(round(average_popularity(solo), 1)))
    lines.append("Коллаборации, треков: " + str(len(collabs)))
    lines.append("Коллаборации, популярность: " + str(round(average_popularity(collabs), 1)))
    lines.append("Среднее число артистов в треке: " + str(round(average_artists(records), 2)))
    return "\n".join(lines) + "\n"


def main():
    records = load_data()
    report = format_report(records)
    print(report)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", "w", encoding="utf-8") as file:
        file.write(report)


if __name__ == "__main__":
    main()
