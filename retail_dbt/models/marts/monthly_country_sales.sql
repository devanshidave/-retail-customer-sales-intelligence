{{ config(materialized='view') }}

SELECT
    DATE_TRUNC('MONTH', invoice_date)::DATE AS month_start,
    country,
    SUM(line_amount_gbp) AS sales_value_gbp,
    COUNT(DISTINCT invoice_no) AS invoice_count,
    SUM(line_amount_gbp)
        / NULLIF(COUNT(DISTINCT invoice_no), 0)
        AS avg_invoice_value_gbp
FROM {{ ref('sales_candidate_lines') }}
GROUP BY
    DATE_TRUNC('MONTH', invoice_date)::DATE,
    country
