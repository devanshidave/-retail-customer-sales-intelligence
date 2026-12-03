"""Export the fixed UCI workbook without filtering, deduplication or classification.

Run from the project root: python scripts/export_source_csv.py
Requires pandas and openpyxl from the root requirements.txt.
"""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT_ROOT / "data" / "raw" / "online_retail.xlsx"
DESTINATION = SOURCE.with_suffix(".csv")
EXPECTED_COLUMNS = [
    "InvoiceNo", "StockCode", "Description", "Quantity",
    "InvoiceDate", "UnitPrice", "CustomerID", "Country",
]


def main():
    if not SOURCE.is_file():
        raise FileNotFoundError(
            f"Place the UCI workbook at {SOURCE}. See DATA_SOURCES.md."
        )
    source = pd.read_excel(
        SOURCE,
        dtype={"InvoiceNo": "string", "StockCode": "string", "CustomerID": "string"},
    )
    if list(source.columns) != EXPECTED_COLUMNS or len(source) != 541909:
        raise ValueError(
            "Source does not match this fixed snapshot: expected 541,909 rows "
            "and the eight documented columns. Investigate before exporting."
        )
    source.to_csv(
        DESTINATION,
        index=False,
        encoding="utf-8",
        date_format="%Y-%m-%d %H:%M:%S",
    )
    print(f"Exported rows: {len(source)}")
    print(f"Saved to: {DESTINATION}")


if __name__ == "__main__":
    main()
