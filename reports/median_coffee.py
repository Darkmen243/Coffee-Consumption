from collections import defaultdict
from statistics import median

from tabulate import tabulate

from reports.base_report import BaseReport


class MedianCoffeeReport(BaseReport):
    def build(self):
        grouped = defaultdict(list)

        for row in self.data:
            student = row["student"]
            coffee = int(row["coffee_spent"])
            grouped[student].append(coffee)

        result = []
        for student, values in grouped.items():
            result.append({
                "student": student,
                "median_coffee": int(median(values)),
            })

        result.sort(key=lambda x: x["median_coffee"], reverse=True)
        return result

    def print(self, data):
        table = [
            [row["student"], row["median_coffee"]]
            for row in data
        ]
        print(tabulate(table, headers=["student", "median_coffee"], tablefmt="grid"))