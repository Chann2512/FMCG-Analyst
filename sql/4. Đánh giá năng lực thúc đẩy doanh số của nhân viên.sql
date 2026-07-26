-- 4. Đánh giá năng lực thúc đẩy doanh số của nhân viên
-- 4.1 Doanh số từng nhân viên
SELECT
EmployeeID,
FirstName,
LastName,
COUNT(TransactionNumber) TotalInvoices,
SUM(TotalPrice) Revenue
FROM vw_EmployeeSales
GROUP BY
EmployeeID,
FirstName,
LastName
ORDER BY Revenue DESC

-- 4.2 Top Performer
SELECT*,
RANK() OVER(ORDER BY Revenue DESC) EmployeeRank
FROM
(
SELECT
EmployeeID,
FirstName,
LastName,
SUM(TotalPrice) Revenue
FROM vw_EmployeeSales
GROUP BY
EmployeeID,
FirstName,
LastName
)t

-- 4.3 Xu hướng theo tháng
SELECT
EmployeeID,
FirstName,
LastName,
FORMAT(SalesDate,'yyyy-MM') SalesMonth,
SUM(TotalPrice) Revenue
FROM vw_EmployeeSales
GROUP BY
EmployeeID,
FirstName,
LastName,
FORMAT(SalesDate,'yyyy-MM')
ORDER BY EmployeeID,SalesMonth