SELECT
    stock_code,
    description,
    SUM(quantity) AS units_sold,
    ROUND(SUM(line_total), 2) AS gross_revenue
FROM sales_lines
WHERE invoice_status = 'sale'
    AND quantity > 0
    AND unit_price > 0
GROUP BY stock_code, description
ORDER BY gross_revenue DESC
LIMIT 10;