import json
from dataclasses import asdict


class JSONStorage:

    @staticmethod
    def save(
        filename: str,
        records
    ):

        data = [
            asdict(record)
            for record in records
        ]

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )