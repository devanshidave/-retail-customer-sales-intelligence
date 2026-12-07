# Evidence-grounded AI briefing workflow

## Prerequisites

- Loaded Snowflake source data.
- Six dbt models built and eleven tests passed.
- An encrypted private key registered with Snowflake.
- Python 3.12 in the retail-analytics environment.

## Installation

From the repository root:

    conda activate retail-analytics
    python -m pip install -r requirements-snowflake.txt
    python -m pip check

## Connection

Set SNOWFLAKE_ACCOUNT to your organization-account identifier.
Set SNOWFLAKE_USER to your Snowflake LOGIN_NAME.

The default private-key path is ~/.dbt/keys/retail_dbt_key.p8.
Set DBT_PRIVATE_KEY_PATH to use a different file.

Scripts request the key passphrase interactively.
Credentials and private keys remain outside the repository.

Connection settings are defined in scripts/snowflake_connection.py.

## Extract and validate

Run these commands in order from the repository root:

    python scripts/export_monthly_evidence.py
    python scripts/export_customer_country_evidence.py
    python scripts/combine_ai_evidence.py

Stop if any command fails. Do not combine stale exports with a failed run.

The output is reports/ai/automated_metrics.json.
Query IDs and extraction timestamps are retained.
Separate queries do not constitute a transactional snapshot.

## Generate the brief

Attach automated_metrics.json in ChatGPT and submit
prompts/business_brief_v2.md. Clarify that automated_metrics.json
is the evidence attachment if the prompt uses the earlier filename.

Save the original response and its manual review separately.

## Automation boundaries

SQL extraction and selected arithmetic checks are scripted.
Execution, passphrase entry, ChatGPT submission and prose review
remain manual. No LLM API or scheduler is configured.

Eight checks verify selected arithmetic relationships and ranges.
They do not independently verify source accuracy or evaluate prose.

Source definitions, observation dates and limitations are retained
from the fixed historical snapshot. The missing-customer-ID
percentage is not refreshed by these scripts.

Review definitions, periods and validation expectations before
adapting this workflow to a different dataset.