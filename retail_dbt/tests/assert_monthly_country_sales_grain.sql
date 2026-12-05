SELECT
    month_start,
    country,
    COUNT(*) AS row_count
FROM {{ ref('monthly_country_sales') }}
GROUP BY month_start, country
HAVING COUNT(*) > 1
    OR month_start IS NULL
    OR country IS NULL
