SELECT
    DATE_TRUNC('month', "date") AS mes,
    product,
    COUNT(*) AS amount_sales,
    SUM(amount) AS total_sales,
    AVG(amount) AS ticket_avg
FROM
    {{ ref('stg_sales') }}
GROUP BY
    1,
    2
ORDER BY
    1 DESC