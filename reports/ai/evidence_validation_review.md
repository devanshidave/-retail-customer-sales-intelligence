# Evidence validation results

## Original evidence
All 8 checks passed.

## Deliberately incorrect evidence
A temporary copy changed sales_change_pct from 30.63 to 99.99.

Expected:
Sales-growth reconciliation fails.

Observed:
7/8 checks passed.
Sales-growth reconciliation failed.
The original evidence file was not modified.

## Scope
These checks verify selected arithmetic relationships and value ranges
within the fixed evidence snapshot.

They do not independently verify Snowflake results, refresh the data,
evaluate generated prose, or establish general LLM reliability.
