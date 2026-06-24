import csv
import os
from datetime import datetime


class CSVLogger:

    def __init__(self):

        os.makedirs(
            "logs",
            exist_ok=True
        )

        self.filename = (
            f"logs/"
            f"log_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        self.create()

    def create(self):

        with open(
            self.filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "timestamp",
                "cpu_total",
                "clock",
                "memory_percent"
            ])

    def write(
        self,
        cpu,
        clock,
        memory
    ):

        with open(
            self.filename,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                datetime.now().strftime(
                    "%H:%M:%S"
                ),
                cpu,
                clock,
                memory
            ])