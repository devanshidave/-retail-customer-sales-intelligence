import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "reports" / "ai" / "validated_metrics.json"


def decimal(value):
    result = Decimal(str(value))
    if not result.is_finite():
        raise ValueError("Numeric values must be finite.")
    return result


def rounded(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main(path=PATH):
    data = json.loads(path.read_text(encoding="utf-8"))
    sales = data["monthly_comparison"]
    countries = data["country_contributions"]
    customers = data["identified_customers"]

    october = decimal(sales["october_sales_gbp"])
    november = decimal(sales["november_sales_gbp"])
    change = decimal(sales["sales_change_gbp"])

    total = decimal(customers["customer_count"])
    one_invoice = decimal(customers["one_invoice_customer_count"])
    repeat = decimal(customers["repeat_customer_count"])

    if october <= 0 or total <= 0:
        raise ValueError("Baseline sales and customer count must be positive.")

    counts = (total, one_invoice, repeat)
    checks = {
        "Currency is GBP":
            data["currency"] == "GBP",

        "Customer counts are nonnegative whole numbers":
            all(x >= 0 and x == x.to_integral_value() for x in counts),

        "Monthly sales difference reconciles":
            november - october == change,

        "Sales growth percentage reconciles":
            rounded(100 * (november - october) / october)
            == decimal(sales["sales_change_pct"]),

        "Country contributions reconcile":
            decimal(countries["uk_sales_change_gbp"])
            + decimal(countries["other_countries_combined_change_gbp"])
            == change,

        "Customer groups reconcile":
            one_invoice + repeat == total,

        "Repeat-customer percentage reconciles":
            rounded(100 * repeat / total)
            == decimal(customers["observed_repeat_customer_pct"]),

        "Repeat-customer sales share is within 0–100":
            0 <= decimal(
                customers["repeat_customer_identified_sales_share_pct"]
            ) <= 100,
    }

    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    failed = sum(not passed for passed in checks.values())
    print(f"\n{len(checks) - failed}/{len(checks)} checks passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        print(f"ERROR: {error}")
        raise SystemExit(1)
