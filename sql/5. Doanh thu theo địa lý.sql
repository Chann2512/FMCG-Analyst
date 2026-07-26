-- 5.Doanh thu theo địa lý
-- 5.1 Revenue theo Country & City
SELECT
CountryName,
CityName,
SUM(TotalPrice) Revenue
FROM vw_SalesDetail s
JOIN vw_CustomerLocation c
ON s.CustomerID=c.CustomerID
GROUP BY
CountryName,
CityName
ORDER BY Revenue DESC

-- 5.2 Quantity theo vùng
SELECT
CountryName,
SUM(Quantity) QuantitySold
FROM vw_SalesDetail s
JOIN vw_CustomerLocation c
ON s.CustomerID=c.CustomerID
GROUP BY CountryName
ORDER BY QuantitySold DESC

-- 5.3 KPI theo vùng
SELECT
CountryName,
COUNT(DISTINCT s.CustomerID) Customers,
COUNT(DISTINCT TransactionNumber) Orders,
SUM(TotalPrice) Revenue,
AVG(TotalPrice) AverageOrderValue
FROM vw_SalesDetail s
JOIN vw_CustomerLocation c
ON s.CustomerID=c.CustomerID
GROUP BY CountryName
ORDER BY Revenue DESC

