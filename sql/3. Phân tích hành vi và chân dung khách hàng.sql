-- 3. Phân tích hành vi và chân dung khách hàng
-- 3.1 Customer Segmentation
SELECT
CustomerID,
COUNT(DISTINCT TransactionNumber) TotalOrders,
SUM(TotalPrice) TotalSpent
FROM vw_SalesDetail
GROUP BY CustomerID
ORDER BY TotalSpent DESC

-- 3.2 Repeat vs One-time
WITH CustomerOrders AS
(
SELECT
CustomerID,
COUNT(DISTINCT TransactionNumber) Orders
FROM vw_SalesDetail
GROUP BY CustomerID
)

SELECT
	CASE 
		WHEN Orders=1 THEN 'One-time Buyer'
		ELSE 'Repeat Customer'
	END CustomerType,
COUNT(*) Customers,
ROUND(
COUNT(*)*100.0/
SUM(COUNT(*)) OVER()
,2) Percentage
FROM CustomerOrders
GROUP BY
	CASE
		WHEN Orders=1 THEN 'One-time Buyer'
		ELSE 'Repeat Customer'
	END
	
-- 3.3 AOV & Basket Size
WITH Basket AS
(
SELECT
TransactionNumber,
SUM(TotalPrice) OrderValue,
SUM(Quantity) BasketSize
FROM vw_SalesDetail
GROUP BY TransactionNumber
)

SELECT
AVG(OrderValue) AverageOrderValue,
AVG(BasketSize) AverageBasketSize
FROM Basket
