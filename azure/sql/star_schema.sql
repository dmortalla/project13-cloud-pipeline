SELECT category, region,
       DATEPART(month, order_date) AS month,
       SUM(quantity) AS total_qty, SUM(revenue) AS total_revenue
FROM fact_sales_synapse
GROUP BY category, region, DATEPART(month, order_date);