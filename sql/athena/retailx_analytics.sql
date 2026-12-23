-- 1. Final data quality validation
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT transaction_id) AS unique_transactions,
    COUNT_IF(TRY(DATE_PARSE(transaction_ts, '%Y-%m-%d %H:%i:%s')) IS NULL) AS invalid_timestamps
FROM retailx_sales_final;

-- 2. Product category revenue
SELECT p.category, COUNT(*) AS transactions,
       ROUND(SUM(s.net_amount), 2) AS revenue
FROM retailx_sales_final s
JOIN retailx_ref_products_csv p
ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- 3. Channel performance
SELECT channel, COUNT(*) AS transactions,
       ROUND(SUM(net_amount), 2) AS revenue,
       ROUND(AVG(net_amount), 2) AS average_order_value
FROM retailx_sales_final
GROUP BY channel
ORDER BY revenue DESC;

-- 4. Monthly revenue
SELECT SUBSTR(transaction_ts, 1, 7) AS sales_month,
       COUNT(*) AS transactions,
       ROUND(SUM(net_amount), 2) AS revenue
FROM retailx_sales_final
GROUP BY 1
ORDER BY 1;