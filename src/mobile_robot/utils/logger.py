import csv
import os

class Logger:
    def __init__(self):
        self.records = []

    def log(self, **kwargs):
        self.records.append(kwargs)

    def save_csv(self, filepath):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        if not self.records:
            return

        fieldnames = self.records[0].keys()

        with open(filepath, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(self.records)

        