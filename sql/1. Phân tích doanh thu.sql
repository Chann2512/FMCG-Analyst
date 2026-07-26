-- 1. Revenue Performance Over Time
-- 1.1 Monthly Revenue
SELECT
FORMAT(SalesDate,'yyyy-MM') AS SalesMonth,
SUM(TotalPrice) AS TotalRevenue
FROM vw_SalesDetail
GROUP BY FORMAT(SalesDate,'yyyy-MM')
ORDER BY SalesMonth

-- 1.2. Revenue Contribution by Category
WITH MonthlyRevenue AS
(
SELECT
FORMAT(SalesDate,'yyyy-MM') SalesMonth,
CategoryName,
SUM(TotalPrice) Revenue
FROM vw_SalesDetail
GROUP BY
FORMAT(SalesDate,'yyyy-MM'),
CategoryName
)

SELECT
SalesMonth,
CategoryName,
Revenue,
ROUND(
Revenue*100.0/
SUM(Revenue) OVER(PARTITION BY SalesMonth)
,2) RevenueShare
FROM MonthlyRevenue
ORDER BY SalesMonth,Revenue DESC