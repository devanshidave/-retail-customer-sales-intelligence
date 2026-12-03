-- Baseline applies to our fixed UCI Online Retail extract.
-- Counts and value were independently reconciled in Python.

WITH actual AS (
    SELECT
        COUNT(*) AS line_count,
        COUNT(DISTINCT invoice_no) AS invoice_count,
        ROUND(SUM(line_amount_gbp), 2) AS sales_value_gbp

    FROM {{ ref('sales_candidate_lines') }}
)

SELECT *
FROM actual

WHERE line_count <> 524878
   OR invoice_count <> 19960
   OR sales_value_gbp IS NULL
   OR sales_value_gbp <> 10642110.80
