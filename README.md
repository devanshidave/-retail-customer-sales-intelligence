# Retail Customer & Sales Intelligence

A hands-on portfolio project by Devanshi Dave, combining Python
exploration with a tested Snowflake and dbt transformation workflow.

## Business case study

[Read the findings, recommendations and limitations](docs/CASE_STUDY.md)

## Interactive dashboard

[Explore the Tableau Public dashboard](https://public.tableau.com/app/profile/devanshi2453/viz/RetailSalesperformancedashboard/SalesperformanceOverview)

![Sales Performance Overview dashboard](reports/Sales%20performance%20Overview.png)

Compare monthly sales value, invoice count and average invoice value
by country. Includes calendar-aware month-over-month sales growth.
All monetary values are in GBP.

[Explore country growth contributions](https://public.tableau.com/app/profile/devanshi2453/viz/RetailSalesperformancedashboard/CountrygrowthContribution)

UK sales increased £384.5K from October to November 2011,
while other countries collectively declined £31.9K.
The overall sales increase was £352.6K.

[Explore customer purchase patterns](https://public.tableau.com/app/profile/devanshi2453/viz/RetailSalesperformancedashboard/CustomerPurchsaeOverview)

Among 4,338 identifiable customers, 65.58% placed at least two
qualifying invoices and accounted for 93.09% of identified sales.
Groups reflect the full observed period, not customer retention
or lifetime value.
## Business question

Did November 2011 sales growth reflect more invoices, higher average
invoice value, or both?

## Implemented

- Python investigation of missing values, cancellations and adjustments.
- Snowflake ingestion and reconciliation against the source records.
- Six connected dbt models, eleven data tests and generated documentation.
- Monthly analysis and Python trend charts.

- Published Tableau Public dashboard with country filtering.

Further business analysis is a planned extension.

## AI-assisted business briefing

Python extracts monthly sales, country contributions and customer
metrics from Snowflake, then validates selected arithmetic relationships
before assembling an evidence file.

- Encrypted key-pair authentication keeps credentials outside the repository.
- Eight Python checks assess arithmetic consistency and value ranges.
- Versioned prompts constrain the brief's facts, definitions and claims.
- Manual reviews evaluate generated briefs and insufficient-evidence handling.

Extraction and validation are scripted. ChatGPT submission and review
remain manual; no LLM API or scheduler is configured.
Some source definitions and limitations remain fixed snapshot metadata.

[Workflow and reproduction instructions](docs/AI_WORKFLOW.md)

[Evidence and evaluation records](reports/ai/)

## Data

UCI Online Retail: 541,909 transaction lines covering December 1, 2010
through December 9, 2011.

Source: https://doi.org/10.24432/C5BW33
License: CC BY 4.0. See DATA_SOURCES.md for attribution and download details.

## Transformation workflow

| Model | Responsibility |
|---|---|
| stg_online_retail | Types and consistent field names |
| stg_online_retail_classified | Record classification and line values |
| sales_candidate_lines | Sales eligibility and duplicate policy |
| monthly_sales | Monthly value, invoice count and average invoice value |
| monthly_country_sales | Monthly sales and invoice metrics by country |
| customer_purchase_summary | Purchase frequency and observed sales per identifiable customer |

The existing raw Snowflake table is declared as a dbt source.
Development models currently build as views in DBT_DEV.

## Reporting decisions

- Sale candidates have positive quantity and price and no C-prefixed invoice.
- Cancellations, zero-price records and bad-debt adjustments are excluded.
- Retain one copy per identical sale-candidate row. This assumes repeated
  copies are duplicates; the source lacks a unique line identifier.
- Missing customer IDs remain eligible for sales reporting.
- December 2011 is incomplete and excluded from full-month trend charts.
- Reported sale-candidate value is not accounting-recognized net revenue.

## Reconciled results

| Measure | Result |
|---|---:|
| Retained sale-candidate lines | 524,878 |
| Distinct sale-candidate invoices | 19,960 |
| Sale-candidate value | £10,642,110.80 |

From October to November 2011:
- Sale-candidate value increased 30.63%.
- Invoice count increased 35.74%.
- Average invoice value decreased 3.76%.

Higher invoice volume outweighed lower average invoice value.
The cause of the volume increase has not been established.

## Validation

Eleven dbt data tests cover required fields, classification row-count
preservation, the fixed Python baseline, monthly and customer key
integrity, and reconciliation of country sales to monthly totals.

## Running the configured dbt project

Requires the loaded Snowflake raw table and a local connection profile.

1. Activate the dbt-retail environment.
2. Enter the retail_dbt folder.
3. Run `dbt build` to build all six models and run all eleven tests.

Package versions are recorded in retail_dbt/requirements-dbt.txt.
Connection profiles and private keys remain outside this repository.

## Project guides

- [Reproduction instructions](docs/REPRODUCE.md)
- [Design decisions and fundamental concepts](docs/DESIGN_DECISIONS.md)
