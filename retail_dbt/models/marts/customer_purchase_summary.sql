{{ config(materialized='view') }}

SELECT
    customer_id,
    MIN(invoice_date) AS first_observed_purchase_at,
    MAX(invoice_date) AS last_observed_purchase_at,
    COUNT(DISTINCT invoice_no) AS invoice_count,
    SUM(line_amount_gbp) AS sales_value_gbp,
    SUM(line_amount_gbp)
        / NULLIF(COUNT(DISTINCT invoice_no), 0)
        AS avg_invoice_value_gbp,
    COUNT(DISTINCT invoice_no) >= 2 AS is_repeat_customer
FROM {{ ref('sales_candidate_lines') }}
WHERE customer_id IS NOT NULL
GROUP BY customer_id
