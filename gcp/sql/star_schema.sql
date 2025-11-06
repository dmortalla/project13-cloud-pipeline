SELECT category, region,
       EXTRACT(MONTH FROM order_date) AS month,
       SUM(quantity) AS total_qty, SUM(revenue) AS total_revenue
FROM `project.dataset.fact_sales_bigquery`
GROUP BY category, region, month;