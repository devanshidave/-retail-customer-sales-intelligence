-- Fixed case study: November versus October 2011.
-- Uses deduplicated sale-candidate records; amounts are GBP.
-- Missing country-month sales in this snapshot contribute zero.

WITH country_comparison AS (
    SELECT
        country,
        SUM(CASE
            WHEN month_start = '2011-10-01'
            THEN sales_value_gbp ELSE 0
        END) AS october_sales_gbp,
        SUM(CASE
            WHEN month_start = '2011-11-01'
            THEN sales_value_gbp ELSE 0
        END) AS november_sales_gbp
    FROM RETAIL_ANALYTICS.DBT_DEV.MONTHLY_COUNTRY_SALES
    WHERE month_start IN ('2011-10-01', '2011-11-01')
    GROUP BY country
),
changes AS (
    SELECT
        *,
        november_sales_gbp - october_sales_gbp AS sales_change_gbp
    FROM country_comparison
)

SELECT
    country,
    ROUND(october_sales_gbp, 2) AS october_sales_gbp,
    ROUND(november_sales_gbp, 2) AS november_sales_gbp,
    ROUND(sales_change_gbp, 2) AS sales_change_gbp,
    ROUND(
        100.0 * sales_change_gbp
        / NULLIF(SUM(sales_change_gbp) OVER (), 0),
        2
    ) AS contribution_to_net_growth_pct
FROM changes
ORDER BY sales_change_gbp DESC;
