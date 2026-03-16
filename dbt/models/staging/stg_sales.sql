SELECT
    id,
    UPPER(product) AS product,
    amount :: NUMERIC(10, 2) AS amount,
    date :: DATE AS "date"
FROM
    {{ source('public', 'ventas') }}
WHERE
    amount > 0