SELECT
    product,
    COUNT(*) AS amount_sales,
    SUM(amount) AS total_sales,
    RANK() OVER (
        ORDER BY
            SUM(amount) DESC
    ) AS ranking
FROM
    {{ ref('stg_sales') }}
GROUP BY
    product