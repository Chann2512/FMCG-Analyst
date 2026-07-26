-- 2. Định biên và phân loại sản phẩm kinh doanh
-- 2.1. Top 5 & Bottom 5
WITH TOP5 AS
(
SELECT *,
RANK() OVER(ORDER BY TotalRevenue DESC) RevenueRank
FROM vw_ProductPerformance
)

SELECT *
FROM Ranking
WHERE RevenueRank<=5



WITH BOTTOM5 AS
(
SELECT *,
RANK() OVER(ORDER BY TotalRevenue ASC) RevenueRank
FROM vw_ProductPerformance
)

SELECT *
FROM Ranking
WHERE RevenueRank<=5

-- 2.2. Quantity vs Revenue
SELECT
ProductName,
TotalQuantitySold,
TotalRevenue,
AvgRevenuePerSale
FROM vw_ProductPerformance
ORDER BY TotalQuantitySold DESC;


-- 2.3 Class Performance
SELECT
Class,
SUM(TotalRevenue) Revenue,
SUM(TotalQuantitySold) QuantitySold,
AVG(AvgRevenuePerSale) AvgRevenue
FROM vw_ProductPerformance
GROUP BY Class
ORDER BY Revenue DESC
