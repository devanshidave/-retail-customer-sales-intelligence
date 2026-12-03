{{ config(materialized='view') }}

SELECT
    s.*,

    quantity * unit_price AS line_amount_gbp,

    CASE
        WHEN UPPER(invoice_no) LIKE 'C%'
            THEN 'Cancellation'

        WHEN quantity > 0 AND unit_price > 0
            THEN 'Sale candidate'

        WHEN quantity < 0 AND unit_price = 0
            THEN 'Zero-price negative adjustment'

        WHEN quantity > 0 AND unit_price = 0
            THEN 'Zero-price positive quantity'

        WHEN unit_price < 0
             AND description = 'Adjust bad debt'
            THEN 'Bad-debt adjustment'

        WHEN unit_price < 0
            THEN 'Negative price — review'

        ELSE 'Other — review'
    END AS record_type

FROM {{ ref('stg_online_retail') }} AS s
