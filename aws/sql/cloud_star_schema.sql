CREATE TABLE fact_sales_final AS
SELECT category, region,
       DATE_TRUNC('month', order_date) AS month,
       SUM(quantity) AS total_qty, SUM(revenue) AS total_revenue
FROM fact_sales_cloud
GROUP BY 1,2,3;