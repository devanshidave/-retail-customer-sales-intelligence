import json
from contextlib import closing
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from snowflake_connection import get_connection

ROOT = Path(__file__).resolve().parents[1]


def rounded(value):
    return Decimal(str(value)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def percentage(numerator, denominator):
    if denominator == 0:
        return None
    return float(rounded(
        Decimal(str(numerator)) * 100 / Decimal(str(denominator))
    ))


def main():
    query_ids = {}

    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    country,
                    SUM(CASE WHEN month_start = '2011-11-01'
                        THEN sales_value_gbp ELSE 0 END)
                    - SUM(CASE WHEN month_start = '2011-10-01'
                        THEN sales_value_gbp ELSE 0 END) AS sales_change
                FROM RETAIL_ANALYTICS.DBT_DEV.MONTHLY_COUNTRY_SALES
                WHERE month_start IN ('2011-10-01', '2011-11-01')
                GROUP BY country
            """)
            country_rows = cursor.fetchall()
            query_ids["country"] = cursor.sfqid

            cursor.execute("""
                SELECT
                    COUNT(*),
                    COUNT_IF(NOT is_repeat_customer),
                    COUNT_IF(is_repeat_customer),
                    SUM(sales_value_gbp),
                    SUM(CASE WHEN is_repeat_customer
                        THEN sales_value_gbp ELSE 0 END)
                FROM RETAIL_ANALYTICS.DBT_DEV.CUSTOMER_PURCHASE_SUMMARY
            """)
            total, one_invoice, repeat, sales, repeat_sales = cursor.fetchone()
            query_ids["customer"] = cursor.sfqid

    if not country_rows or total == 0 or sales is None or sales <= 0:
        raise ValueError("Expected nonempty country and customer results.")

    changes = {
        country: Decimal(str(value))
        for country, value in country_rows
    }
    if "United Kingdom" not in changes:
        raise ValueError("United Kingdom is missing from the comparison.")

    uk_change = changes["United Kingdom"]
    other_change = sum(
        (value for country, value in changes.items()
         if country != "United Kingdom"),
        Decimal("0")
    )

    evidence = {
        "extracted_at_utc": datetime.now(timezone.utc).isoformat(),
        "snowflake_query_ids": query_ids,
        "currency": "GBP",
        "country_comparison_period": "November versus October 2011",
        "country_contributions": {
            "uk_sales_change_gbp": str(rounded(uk_change)),
            "other_countries_combined_change_gbp": str(rounded(other_change))
        },
        "identified_customers": {
            "customer_count": total,
            "one_invoice_customer_count": one_invoice,
            "repeat_customer_count": repeat,
            "observed_repeat_customer_pct": percentage(repeat, total),
            "repeat_customer_identified_sales_share_pct": percentage(
                repeat_sales, sales
            ),
            "repeat_definition": (
                "At least two distinct qualifying invoices "
                "during the full observed period."
            )
        }
    }

    output = ROOT / "reports" / "ai" / "customer_country_from_snowflake.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(evidence, indent=2))
    print(f"\nSaved: {output}")


if __name__ == "__main__":
    main()
