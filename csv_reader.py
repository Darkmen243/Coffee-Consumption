import csv

def read_csv_files(file_paths):
    rows = []

    for file_path in file_paths:
        with open(file_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                # пропуск пустых строк
                if not any(row.values()):
                    continue

                rows.append(row)

    return rows
