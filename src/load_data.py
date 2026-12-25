import csv

def load_data():
    rows = []
    with open("data/source.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)
    return rows

if __name__ == "__main__":
    data = load_data()
    print("Количество треков:", len(data))