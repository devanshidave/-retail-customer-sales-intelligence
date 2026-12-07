import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from validate_ai_evidence import main as validate

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "reports" / "ai"


def read_json(name):
    return json.loads(
        (DIRECTORY / name).read_text(encoding="utf-8")
    )


def main():
    # Preserve the original snapshot's source definitions and limitations.
    evidence = read_json("validated_metrics.json")
    monthly = read_json("monthly_metrics_from_snowflake.json")
    detail = read_json("customer_country_from_snowflake.json")

    if monthly["currency"] != "GBP" or detail["currency"] != "GBP":
        raise ValueError("Expected GBP in both exports.")

    evidence["monthly_comparison"] = monthly["monthly_comparison"]
    evidence["country_contributions"] = detail["country_contributions"]
    evidence["identified_customers"] = detail["identified_customers"]
    evidence["evidence_type"] = (
        "Combined SQL exports from the fixed historical dataset; "
        "source definitions and limitations retained from v1."
    )
    evidence["assembled_at_utc"] = datetime.now(timezone.utc).isoformat()
    evidence["extraction_provenance"] = {
        "monthly_extracted_at_utc": monthly["extracted_at_utc"],
        "detail_extracted_at_utc": detail["extracted_at_utc"],
        "monthly_query_id": monthly["snowflake_query_id"],
        "detail_query_ids": detail["snowflake_query_ids"]
    }

    content = json.dumps(evidence, indent=2) + "\n"

    with tempfile.TemporaryDirectory() as directory:
        candidate = Path(directory) / "candidate.json"
        candidate.write_text(content, encoding="utf-8")
        if validate(candidate) != 0:
            raise ValueError("Validation failed; output was not saved.")

    output = DIRECTORY / "automated_metrics.json"
    output.write_text(content, encoding="utf-8")
    print(f"\nSaved validated evidence: {output}")


if __name__ == "__main__":
    main()
