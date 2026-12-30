SELECT category, band, sum(sales) AS sales, sum(profit) AS profit,
 round(100.0*sum(profit)/nullif(sum(sales),0),2) AS margin_pct
FROM facts GROUP BY category,band ORDER BY margin_pct;

WITH regional AS (
 SELECT area, category, sum(sales) AS sales, sum(profit) AS profit
 FROM facts GROUP BY area,category
)
SELECT *, dense_rank() OVER (PARTITION BY area ORDER BY 1.0*profit/nullif(sales,0) DESC) AS margin_rank
FROM regional ORDER BY area,margin_rank;
