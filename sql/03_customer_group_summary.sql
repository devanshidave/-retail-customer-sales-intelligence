-- Groups use each customer's full observed purchase history.
-- Excludes sales without customer IDs.
-- Sales share refers to identified sales, not all sales.
-- Percentage columns are expressed on a 0–100 scale.

WITH customer_groups AS (
    SELECT
        CASE
            WHEN is_repeat_customer THEN 'Repeat customers'
            ELSE 'One-invoice customers'
        END AS customer_group,
        COUNT(*) AS customer_count,
        SUM(invoice_count) AS invoice_count,
        SUM(sales_value_gbp) AS sales_value_gbp
    FROM RETAIL_ANALYTICS.DBT_DEV.CUSTOMER_PURCHASE_SUMMARY
    GROUP BY 1
)

SELECT
    customer_group,
    customer_count,
    invoice_count,
    ROUND(sales_value_gbp, 2) AS sales_value_gbp,
    ROUND(
        100.0 * customer_count
        / NULLIF(SUM(customer_count) OVER (), 0), 2
    ) AS customer_share_pct,
    ROUND(
        100.0 * sales_value_gbp
        / NULLIF(SUM(sales_value_gbp) OVER (), 0), 2
    ) AS identified_sales_share_pct,
    ROUND(
        sales_value_gbp / NULLIF(customer_count, 0), 2
    ) AS sales_per_customer_gbp
FROM customer_groups
ORDER BY sales_value_gbp DESC;
