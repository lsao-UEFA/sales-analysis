-- Monthly revenue by region
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(amount)                     AS revenue
FROM sales
WHERE order_date >= '2024-01-01'
GROUP BY 1
ORDER BY 1;
erwfergmaerokfnwkj