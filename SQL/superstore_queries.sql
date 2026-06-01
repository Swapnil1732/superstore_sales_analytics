
-- 1. Total Sales and Profit

SELECT 
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales;




-- 2. Sales and Profit by Region

SELECT 
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;



-- 3. Top 10 Products by Sales

SELECT 
    Product_Name,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;



-- 4. Loss Making Products (Profit < 0)

SELECT 
    Product_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Product_Name
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC;



-- 5. Monthly Sales Trend

SELECT 
    Year,
    Month,
    SUM(Sales) AS Monthly_Sales
FROM sales
GROUP BY Year, Month
ORDER BY Year, Month;



-- 6. Sales by Category and Sub-Category

SELECT 
    Category,
    Sub_Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Category, Sub_Category
ORDER BY Total_Sales DESC;



-- 7. Profit Margin by Category

SELECT 
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin_Pct
FROM sales
GROUP BY Category
ORDER BY Profit_Margin_Pct DESC;



-- 8. Top 5 States by Sales

SELECT 
    State,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY State
ORDER BY Total_Sales DESC
LIMIT 5;



-- 9. Average Discount by Category

SELECT 
    Category,
    ROUND(AVG(Discount) * 100, 2) AS Avg_Discount_Pct
FROM sales
GROUP BY Category
ORDER BY Avg_Discount_Pct DESC;



-- 10. Customer Segment Analysis

SELECT 
    Segment,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    SUM(Sales) AS Total_Sales,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin_Pct
FROM sales
GROUP BY Segment
ORDER BY Total_Sales DESC;