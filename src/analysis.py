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

records = load_data()

print("Количество треков:", count_tracks(records))
print("Средняя популярность:", average_popularity(records))

print("Популярность по артистам:")

averages = average_by_artist(records)

for artist in averages:
    print(artist, averages[artist])

print("Самый популярный артист:", best_artist(records))
