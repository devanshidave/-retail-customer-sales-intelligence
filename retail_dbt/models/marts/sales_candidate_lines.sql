{{ config(materialized='view') }}

SELECT DISTINCT
    invoice_no,
    stock_code,
    description,
    quantity,
    invoice_date,
    unit_price,
    customer_id,
    country,
    line_amount_gbp

FROM {{ ref('stg_online_retail_classified') }}

WHERE record_type = 'Sale candidate'
