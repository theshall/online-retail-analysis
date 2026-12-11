SELECT
    country,
    ROUND(SUM(line_total), 2) AS gross_revenue
FROM sales_lines
WHERE invoice_status = 'sale'
    AND quantity > 0
    AND unit_price > 0
GROUP BY country
ORDER BY gross_revenue DESC
LIMIT 10;