-- ============================================================
-- RETAIL / CUSTOMER ANALYTICS — SQL QUERIES
-- Tables: customers, transactions
-- ============================================================

-- 1. OVERALL BUSINESS SUMMARY
SELECT
    COUNT(DISTINCT Transaction_ID) AS Total_Transactions,
    COUNT(DISTINCT Customer_ID)    AS Unique_Customers,
    SUM(Total_Amount)              AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2)    AS Avg_Transaction_Value
FROM transactions;


-- 2. MONTHLY REVENUE GROWTH
SELECT
    strftime('%Y-%m', Transaction_Date) AS Month,
    COUNT(Transaction_ID) AS Transactions,
    SUM(Total_Amount)     AS Revenue,
    COUNT(DISTINCT Customer_ID) AS Active_Customers
FROM transactions
GROUP BY Month
ORDER BY Month;


-- 3. REPEAT vs ONE-TIME CUSTOMERS
SELECT
    CASE WHEN Order_Count > 1 THEN 'Repeat Customer' ELSE 'One-Time Customer' END AS Customer_Type,
    COUNT(*) AS Customer_Count,
    SUM(Total_Spent) AS Total_Revenue,
    ROUND(AVG(Total_Spent), 2) AS Avg_Spent_Per_Customer
FROM (
    SELECT Customer_ID, COUNT(Transaction_ID) AS Order_Count, SUM(Total_Amount) AS Total_Spent
    FROM transactions
    GROUP BY Customer_ID
)
GROUP BY Customer_Type;


-- 4. CUSTOMER SEGMENTATION (RFM-style: by order count)
SELECT
    Customer_ID,
    COUNT(Transaction_ID) AS Total_Orders,
    SUM(Total_Amount)     AS Total_Spent,
    MAX(Transaction_Date) AS Last_Purchase_Date,
    CASE
        WHEN COUNT(Transaction_ID) >= 16 THEN 'VIP'
        WHEN COUNT(Transaction_ID) >= 6  THEN 'Frequent'
        WHEN COUNT(Transaction_ID) >= 2  THEN 'Occasional'
        ELSE 'One-Time'
    END AS Segment
FROM transactions
GROUP BY Customer_ID
ORDER BY Total_Spent DESC
LIMIT 20;


-- 5. SEGMENT-WISE REVENUE CONTRIBUTION
SELECT
    Segment,
    COUNT(*) AS Customers,
    SUM(Total_Spent) AS Total_Revenue,
    ROUND(SUM(Total_Spent) * 100.0 / (SELECT SUM(Total_Amount) FROM transactions), 2) AS Pct_of_Revenue
FROM (
    SELECT
        Customer_ID,
        SUM(Total_Amount) AS Total_Spent,
        CASE
            WHEN COUNT(Transaction_ID) >= 16 THEN 'VIP'
            WHEN COUNT(Transaction_ID) >= 6  THEN 'Frequent'
            WHEN COUNT(Transaction_ID) >= 2  THEN 'Occasional'
            ELSE 'One-Time'
        END AS Segment
    FROM transactions
    GROUP BY Customer_ID
)
GROUP BY Segment
ORDER BY Total_Revenue DESC;


-- 6. CATEGORY-WISE REVENUE
SELECT
    Category,
    COUNT(Transaction_ID) AS Transactions,
    SUM(Quantity)         AS Units_Sold,
    SUM(Total_Amount)     AS Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM transactions
GROUP BY Category
ORDER BY Revenue DESC;


-- 7. CHANNEL PERFORMANCE (Online vs In-Store)
SELECT
    Channel,
    COUNT(Transaction_ID) AS Transactions,
    SUM(Total_Amount)     AS Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM transactions
GROUP BY Channel;


-- 8. STORE-WISE PERFORMANCE
SELECT
    Store,
    COUNT(Transaction_ID) AS Transactions,
    SUM(Total_Amount)     AS Revenue
FROM transactions
GROUP BY Store
ORDER BY Revenue DESC;


-- 9. PAYMENT METHOD ANALYSIS
SELECT
    Payment_Method,
    COUNT(Transaction_ID) AS Transactions,
    SUM(Total_Amount)     AS Revenue,
    ROUND(COUNT(Transaction_ID) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS Pct_of_Transactions
FROM transactions
GROUP BY Payment_Method
ORDER BY Transactions DESC;


-- 10. CITY-WISE CUSTOMER & REVENUE
SELECT
    c.City,
    COUNT(DISTINCT c.Customer_ID) AS Total_Customers,
    SUM(t.Total_Amount) AS Total_Revenue,
    ROUND(SUM(t.Total_Amount) / COUNT(DISTINCT c.Customer_ID), 2) AS Revenue_Per_Customer
FROM customers c
JOIN transactions t ON c.Customer_ID = t.Customer_ID
GROUP BY c.City
ORDER BY Total_Revenue DESC;


-- 11. AGE GROUP PURCHASE BEHAVIOR
SELECT
    c.Age_Group,
    COUNT(t.Transaction_ID) AS Transactions,
    SUM(t.Total_Amount) AS Revenue,
    ROUND(AVG(t.Total_Amount), 2) AS Avg_Order_Value
FROM customers c
JOIN transactions t ON c.Customer_ID = t.Customer_ID
GROUP BY c.Age_Group
ORDER BY Revenue DESC;


-- 12. LOYALTY MEMBER vs NON-MEMBER REVENUE
SELECT
    c.Loyalty_Member,
    COUNT(DISTINCT c.Customer_ID) AS Customers,
    COUNT(t.Transaction_ID) AS Transactions,
    SUM(t.Total_Amount) AS Revenue,
    ROUND(AVG(t.Total_Amount), 2) AS Avg_Order_Value
FROM customers c
JOIN transactions t ON c.Customer_ID = t.Customer_ID
GROUP BY c.Loyalty_Member;


-- 13. TOP 10 CUSTOMERS BY LIFETIME VALUE
SELECT
    t.Customer_ID,
    c.City,
    c.Loyalty_Member,
    COUNT(t.Transaction_ID) AS Total_Orders,
    SUM(t.Total_Amount) AS Lifetime_Value
FROM transactions t
JOIN customers c ON t.Customer_ID = c.Customer_ID
GROUP BY t.Customer_ID, c.City, c.Loyalty_Member
ORDER BY Lifetime_Value DESC
LIMIT 10;


-- 14. MONTHLY NEW vs RETURNING CUSTOMERS
WITH first_purchase AS (
    SELECT Customer_ID, MIN(Transaction_Date) AS First_Purchase_Date
    FROM transactions
    GROUP BY Customer_ID
)
SELECT
    strftime('%Y-%m', t.Transaction_Date) AS Month,
    SUM(CASE WHEN t.Transaction_Date = fp.First_Purchase_Date THEN 1 ELSE 0 END) AS New_Customers,
    SUM(CASE WHEN t.Transaction_Date != fp.First_Purchase_Date THEN 1 ELSE 0 END) AS Returning_Purchases
FROM transactions t
JOIN first_purchase fp ON t.Customer_ID = fp.Customer_ID
GROUP BY Month
ORDER BY Month;


-- 15. DISCOUNT IMPACT ON ORDER VALUE
SELECT
    Discount_Pct,
    COUNT(Transaction_ID) AS Transactions,
    SUM(Total_Amount) AS Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM transactions
GROUP BY Discount_Pct
ORDER BY Discount_Pct;
