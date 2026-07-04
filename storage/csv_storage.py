import csv


class CSVExporter:

    def save(
        self,
        filename,
        records
    ):
        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "country",
                    "state",
                    "city",
                    "population",
                    "literacy_rate",
                    "death_rate",
                    "growth_rate",
                    "source_url"
                ]
            )

            writer.writeheader()

            for record in records:
                writer.writerow(record)