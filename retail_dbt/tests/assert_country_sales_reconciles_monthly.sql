WITH country_totals AS (
    SELECT
        month_start,
        SUM(sales_value_gbp) AS sales_value_gbp
    FROM {{ ref('monthly_country_sales') }}
    GROUP BY month_start
)

SELECT
    COALESCE(c.month_start, m.month_start) AS month_start,
    c.sales_value_gbp AS country_total_gbp,
    m.sales_value_gbp AS monthly_total_gbp
FROM country_totals AS c
FULL OUTER JOIN {{ ref('monthly_sales') }} AS m
    ON c.month_start = m.month_start
WHERE c.month_start IS NULL
   OR m.month_start IS NULL
   OR c.sales_value_gbp IS NULL
   OR m.sales_value_gbp IS NULL
   OR ROUND(c.sales_value_gbp, 2)
      <> ROUND(m.sales_value_gbp, 2)
