import json
from contextlib import closing
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from snowflake_connection import get_connection

ROOT = Path(__file__).resolve().parents[1]


def rounded(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def change_pct(current, previous):
    if previous == 0:
        return None
    return float(rounded(100 * (current / previous - 1)))


def main():
    query = """
        SELECT month_start, sales_value_gbp, invoice_count
        FROM RETAIL_ANALYTICS.DBT_DEV.MONTHLY_SALES
        WHERE month_start IN ('2011-10-01', '2011-11-01')
        ORDER BY month_start
    """

    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()
            query_id = cursor.sfqid

    expected_months = ["2011-10-01", "2011-11-01"]
    if [row[0].isoformat() for row in rows] != expected_months:
        raise ValueError("Expected exactly October and November 2011.")

    october_sales = Decimal(str(rows[0][1]))
    november_sales = Decimal(str(rows[1][1]))
    october_invoices = Decimal(str(rows[0][2]))
    november_invoices = Decimal(str(rows[1][2]))

    if min(october_sales, october_invoices, november_invoices) <= 0:
        raise ValueError("Expected positive baseline sales and invoice counts.")

    october_average = october_sales / october_invoices
    november_average = november_sales / november_invoices

    evidence = {
        "extracted_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_relation": "RETAIL_ANALYTICS.DBT_DEV.MONTHLY_SALES",
        "snowflake_query_id": query_id,
        "currency": "GBP",
        "monthly_comparison": {
            "baseline_month": "2011-10",
            "comparison_month": "2011-11",
            "october_sales_gbp": str(rounded(october_sales)),
            "november_sales_gbp": str(rounded(november_sales)),
            "sales_change_gbp": str(rounded(november_sales - october_sales)),
            "sales_change_pct": change_pct(november_sales, october_sales),
            "invoice_count_change_pct": change_pct(
                november_invoices, october_invoices
            ),
            "average_invoice_value_change_pct": change_pct(
                november_average, october_average
            )
        }
    }

    output = ROOT / "reports" / "ai" / "monthly_metrics_from_snowflake.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(evidence["monthly_comparison"], indent=2))
    print(f"\nSaved: {output}")


if __name__ == "__main__":
    main()
