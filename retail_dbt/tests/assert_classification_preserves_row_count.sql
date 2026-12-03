WITH input_count AS (
    SELECT COUNT(*) AS row_count
    FROM {{ ref('stg_online_retail') }}
),

output_count AS (
    SELECT COUNT(*) AS row_count
    FROM {{ ref('stg_online_retail_classified') }}
)

SELECT
    i.row_count AS input_rows,
    o.row_count AS output_rows

FROM input_count AS i
CROSS JOIN output_count AS o

WHERE i.row_count <> o.row_count
