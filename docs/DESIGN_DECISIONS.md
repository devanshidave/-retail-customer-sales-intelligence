# Design decisions and fundamental concepts

## Start with the decision

Our implemented question is whether November 2011's higher sale-candidate value reflected invoice volume, average invoice value, or both. The broader retail case can support additional analyses, but those are not completed features. Source availability and measurable definitions determine the questions we can answer.

## Terms connected to this project

| Concept | Meaning here |
| --- | --- |
| Source | The original Excel workbook and its transaction-line worksheet |
| Raw data | Source records before our analytical filtering and duplicate policy |
| Database | RETAIL_ANALYTICS, a logical container for project objects |
| Schema | A namespace grouping tables and views; e.g., RAW or DBT_DEV |
| Table | Persistently stored rows; our imported ONLINE_RETAIL is a table |
| Regular view | A saved query definition accessed like a table; our dbt models currently produce views |
| Snowflake warehouse | Compute that executes queries and loads; RETAIL_WH does not hold the persistent source table |
| Pipeline | The connected ingestion, transformation and validation steps |
| Grain | What one row represents at a particular step |
| dbt model | A transformation definition, usually SQL SELECT in this project; not a machine-learning model |
| Data mart | Business-focused analytical datasets; the concept is not specific to Snowflake |
| Lineage | The declared dependencies between source and derived datasets |
| Git commit | A local versioned snapshot of chosen project files |
| GitHub | A remote host for the repository; local commits alone do not publish it |

## Why this stack?

Excel plus Tableau could answer the current single-file question. Snowflake and dbt are deliberate learning choices for extending the investigation into a shared, reproducible workflow. They become more useful as sources, transformations, users and recurring refreshes multiply. They are not mandatory for every small analysis.

Python helped inspect exceptions and prototype definitions before creating shared SQL transformations. Snowflake provides persistent source storage and query compute. dbt organizes SQL dependencies, tests and descriptions. Tableau reporting remains a planned extension. Git records implementation and documentation changes.

The sequence extends the author's prior Redshift, Tableau Prep and revenue analytics experience into foundational analytics engineering. It does not establish production operations, advanced ML or a live CRM integration.

## Compute and storage

X-Small specifies compute size, not storage capacity. Auto-suspend stops idle compute and auto-resume restarts it when needed; these settings do not automatically resize the warehouse. Suspending compute does not delete stored tables. This setup does not enable multi-cluster scaling.

Modern Redshift also has compute and storage separation options and serverless scaling. The comparison is about architectures and workflows, not a claim that only Snowflake can separate those resources.

## Layering and materialization

RAW preserves imported records by our policy, not because the name technically prevents updates. Staging standardizes types and names. Our classification is a separate transformation. The sales and monthly models serve business reporting.

All current dbt outputs are views in DBT_DEV so they can be compared with manually created views. `models/staging` and `models/marts` organize code; they do not automatically select Snowflake schemas. A table materialization would persist model results and need refreshes when source data changes; a regular view stores the query definition.

## Grain and sales eligibility

One raw row is a recorded invoice line, not an order or customer. Invoice numbers repeat legitimately across lines. Sales candidates require a non-C-prefixed invoice, positive quantity and positive price. Cancellations, zero-price records and the two bad-debt adjustments are kept in the upstream data but excluded from this sales model.

Missing customer IDs do not by themselves invalidate a line's value. They prevent attribution to an identified customer for repeat-purchase calculations. We therefore do not add a customer-ID not-null test to the sales workflow.

## Duplicate policy

Retain one copy of each identical sale-candidate row. This is an assumption: identical records may represent accidental duplication or genuine repeated activity, and no unique source line ID resolves that uncertainty. Removing repeated sale-candidate copies changes value by GBP 24,573.74. Preserve raw records and document that sensitivity.

## Numeric and date handling

The raw table uses text to avoid premature type inference. Typed staging uses TRY conversions; failed conversions become NULL and required-field tests expose them. Numeric conversions explicitly retain six decimal places. No timezone has been established for the source, so invoice timestamps are interpreted without assigning a timezone. December 2011 ends on December 9 and is excluded from full-month trend charts.

## Growth interpretation

October-to-November sale-candidate value rose 30.63%, invoice count rose 35.74%, and average invoice value fell 3.76%. This is an arithmetic volume/value explanation, not evidence of a causal promotion or seasonal effect, and does not prove the same customers spent less.

The growth formula is (current / previous - 1) * 100. LAG retrieves a previous row; conditional aggregation or date joins can provide comparison values instead. LAG's previous row equals the previous calendar month only when periods are complete and gap-free. Filter reporting periods after computing window comparisons so the needed previous rows remain available.

## Validation choices

Four not-null tests check required typed fields. A row-count test checks classification preserves volume. A fixed-snapshot regression test compares sales lines, invoices and value with independently checked Python totals. Two tests enforce a non-null, unique month key. Matching counts or totals do not prove every row-level transformation is correct. Snapshot expectations must be reconsidered if the source or business definition changes.

## Reasoning to reuse on another case

1. Identify the business decision and intended consumer.
2. Inspect sources, grain, coverage, units, time boundaries and identifiers.
3. Define metrics, inclusion rules, exceptions and uncertainties.
4. Choose the simplest workflow that fits sources, refresh needs and users.
5. Preserve source evidence and separate ingestion from transformations.
6. Validate intermediate outputs and material business measures.
7. Explain findings with limitations, then version the implementation and decisions.

Further analysis, a dashboard, forecasting and AI-assisted reporting are extensions to build and validate separately. Do not list them as implemented based on this checkpoint.
