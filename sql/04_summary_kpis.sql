SELECT
    COUNT(DISTINCT invoice_no) AS order_count,
    COUNT(DISTINCT customer_id) AS identified_customers,
    ROUND(SUM(line_total), 2) AS gross_revenue,
    ROUND(
        SUM(line_total) / COUNT(DISTINCT invoice_no),
        2
    ) AS average_order_value
FROM sales_lines
WHERE invoice_status = 'sale'
    AND quantity > 0
    AND unit_price > 0;