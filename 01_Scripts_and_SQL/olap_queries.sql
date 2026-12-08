
-- 1. SLICE: Sales and Profit for the year 2014 across Product Categories
SELECT 
    p.Category,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Profit
FROM Fact_Sales f
JOIN Dim_Product p ON f.Product_Key = p.Product_Key
JOIN Dim_Date d ON f.Date_Key = d.Date_Key
WHERE d.Year = 2014
GROUP BY p.Category
ORDER BY Total_Sales DESC;

-- 2. DICE: Consumer segment in APAC market during 2014 by Category and Region
SELECT 
    p.Category,
    l.Region,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Profit,
    SUM(f.Quantity) AS Total_Quantity
FROM Fact_Sales f
JOIN Dim_Product p ON f.Product_Key = p.Product_Key
JOIN Dim_Location l ON f.Location_Key = l.Location_Key
JOIN Dim_Date d ON f.Date_Key = d.Date_Key
JOIN Dim_Customer c ON f.Customer_Key = c.Customer_Key
WHERE d.Year = 2014
  AND l.Market = 'APAC'
  AND c.Segment = 'Consumer'
GROUP BY p.Category, l.Region
ORDER BY Total_Sales DESC;

-- 3. ROLL-UP: Aggregating Sales and Profit up the Date hierarchy (Year -> Quarter)
SELECT 
    d.Year,
    d.Quarter,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Profit
FROM Fact_Sales f
JOIN Dim_Date d ON f.Date_Key = d.Date_Key
GROUP BY d.Year, d.Quarter
ORDER BY d.Year ASC, d.Quarter ASC;

-- 4. DRILL-DOWN: Moving down Location hierarchy (Market -> Region -> Country)
SELECT 
    l.Market,
    l.Region,
    l.Country,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Profit
FROM Fact_Sales f
JOIN Dim_Location l ON f.Location_Key = l.Location_Key
GROUP BY l.Market, l.Region, l.Country
ORDER BY Total_Sales DESC;

-- 5. PIVOT: Cross-tabulating Total Sales by Category (Rows) and Customer Segment (Columns)
SELECT 
    p.Category,
    ROUND(SUM(CASE WHEN c.Segment = 'Consumer' THEN f.Sales ELSE 0 END), 2) AS Consumer,
    ROUND(SUM(CASE WHEN c.Segment = 'Corporate' THEN f.Sales ELSE 0 END), 2) AS Corporate,
    ROUND(SUM(CASE WHEN c.Segment = 'Home Office' THEN f.Sales ELSE 0 END), 2) AS Home_Office
FROM Fact_Sales f
JOIN Dim_Product p ON f.Product_Key = p.Product_Key
JOIN Dim_Customer c ON f.Customer_Key = c.Customer_Key
GROUP BY p.Category
ORDER BY p.Category;