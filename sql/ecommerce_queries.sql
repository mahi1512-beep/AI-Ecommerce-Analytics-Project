-- Total Revenue
SELECT SUM(payment_value) AS total_revenue
FROM ecommerce_data;

-- Top 10 States by Revenue
SELECT customer_state,
       SUM(payment_value) AS revenue
FROM ecommerce_data
GROUP BY customer_state
ORDER BY revenue DESC
LIMIT 10;

-- Monthly Sales Trend
SELECT DATE_TRUNC('month', order_purchase_timestamp) AS month,
       SUM(payment_value) AS monthly_sales
FROM ecommerce_data
GROUP BY month
ORDER BY month;

-- Top Payment Methods
SELECT payment_type,
       SUM(payment_value) AS revenue
FROM ecommerce_data
GROUP BY payment_type
ORDER BY revenue DESC;

-- Top Sellers
SELECT seller_id,
       SUM(payment_value) AS revenue
FROM ecommerce_data
GROUP BY seller_id
ORDER BY revenue DESC
LIMIT 10;