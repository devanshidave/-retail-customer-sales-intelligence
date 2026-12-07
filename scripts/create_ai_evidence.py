import json
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]

evidence = {
    "source": "UCI Online Retail",
    "source_doi": "https://doi.org/10.24432/C5BW33",
    "evidence_type": "Fixed snapshot of manually verified SQL results",
    "currency": "GBP",
    "observed_period": {
        "start": "2010-12-01",
        "end": "2011-12-09"
    },
    "sales_definition": (
        "Deduplicated sale-candidate lines; "
        "excludes cancellations and adjustments. Not net revenue."
    ),
    "monthly_comparison": {
        "baseline_month": "2011-10",
        "comparison_month": "2011-11",
        "october_sales_gbp": "1151263.73",
        "november_sales_gbp": "1503866.78",
        "sales_change_gbp": "352603.05",
        "sales_change_pct": 30.63,
        "invoice_count_change_pct": 35.74,
        "average_invoice_value_change_pct": -3.76
    },
    "country_contributions": {
        "uk_sales_change_gbp": "384529.93",
        "other_countries_combined_change_gbp": "-31926.88"
    },
    "identified_customers": {
        "customer_count": 4338,
        "one_invoice_customer_count": 1493,
        "repeat_customer_count": 2845,
        "observed_repeat_customer_pct": 65.58,
        "repeat_customer_identified_sales_share_pct": 93.09,
        "repeat_definition": (
            "At least two distinct qualifying invoices "
            "during the full observed period."
        )
    },
    "limitations": [
        "December 2011 is incomplete.",
        "25.18% of qualifying sale lines lack customer IDs.",
        "Customer metrics exclude unidentified customers.",
        "Customers have unequal observation windows.",
        "Repeat purchasing is not retention.",
        "Observed customer sales are not lifetime value.",
        "Duplicate removal is an assumption.",
        "The analysis does not establish causes of growth.",
        "No campaign, acquisition-cost or profit data is available."
    ]
}

output = project_root / "reports" / "ai" / "validated_metrics.json"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    json.dumps(evidence, indent=2) + "\n",
    encoding="utf-8"
)

print(f"Saved: {output}")
print("Evidence snapshot created; no AI service was called.")
