"""
exporter.py

Exports results to CSV and JSON.
"""

import json
import pandas as pd

from src.config import (
    CSV_OUTPUT,
    JSON_OUTPUT
)


class ResultExporter:

    def export_csv(self, results):

        df = pd.DataFrame(results)

        df.to_csv(
            CSV_OUTPUT,
            index=False
        )

        return str(CSV_OUTPUT)

    def export_json(self, results):

        with open(
            JSON_OUTPUT,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                results,
                f,
                indent=4,
                ensure_ascii=False
            )

        return str(JSON_OUTPUT)