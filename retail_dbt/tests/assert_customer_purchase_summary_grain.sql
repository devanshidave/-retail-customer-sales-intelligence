SELECT
    customer_id,
    COUNT(*) AS row_count
FROM {{ ref('customer_purchase_summary') }}
GROUP BY customer_id
HAVING COUNT(*) > 1
    OR customer_id IS NULL
