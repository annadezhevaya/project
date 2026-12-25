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
records = load_data()

print(count_tracks(records))
print(average_popularity(records))