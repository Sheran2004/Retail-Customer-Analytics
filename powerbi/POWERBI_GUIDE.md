# Power BI Dashboard — Build Guide (Retail / Customer Analytics)

## Step 1: Import Data
1. Open **Power BI Desktop**
2. **Get Data → Text/CSV** → import:
   - `data/customers.csv`
   - `data/transactions.csv`
3. Click **Transform Data**

## Step 2: Data Cleaning (Power Query)
- Set data types:
  - `Transaction_Date`, `Join_Date` → Date
  - `Total_Amount`, `Unit_Price` → Decimal Number
  - `Quantity`, `Discount_Pct` → Whole Number
- Close & Apply

## Step 3: Build Relationships (Model View)
- `transactions[Customer_ID]` → `customers[Customer_ID]` (Many-to-One)

## Step 4: Create Date Table & Key DAX Measures
```dax
DateTable = CALENDAR(MIN(transactions[Transaction_Date]), MAX(transactions[Transaction_Date]))
Year = YEAR(DateTable[Date])
Month = FORMAT(DateTable[Date], "MMM YYYY")
```
Mark `DateTable` as a Date Table.

```dax
Total Revenue = SUM(transactions[Total_Amount])

Total Transactions = COUNT(transactions[Transaction_ID])

Unique Customers = DISTINCTCOUNT(transactions[Customer_ID])

Avg Order Value = DIVIDE([Total Revenue], [Total Transactions], 0)

Customer Order Count =
CALCULATE(COUNT(transactions[Transaction_ID]))

-- Calculated column on transactions (or a separate customer summary table)
Customer Segment =
VAR OrderCount = CALCULATE(COUNT(transactions[Transaction_ID]), ALLEXCEPT(transactions, transactions[Customer_ID]))
RETURN
    SWITCH(
        TRUE(),
        OrderCount >= 16, "VIP",
        OrderCount >= 6,  "Frequent",
        OrderCount >= 2,  "Occasional",
        "One-Time"
    )

Repeat Customer Rate =
VAR RepeatCustomers =
    CALCULATE(
        DISTINCTCOUNT(transactions[Customer_ID]),
        FILTER(
            VALUES(transactions[Customer_ID]),
            CALCULATE(COUNT(transactions[Transaction_ID])) > 1
        )
    )
RETURN DIVIDE(RepeatCustomers, [Unique Customers])

MoM Revenue Growth % =
VAR CurrMonth = [Total Revenue]
VAR PrevMonth = CALCULATE([Total Revenue], DATEADD(DateTable[Date], -1, MONTH))
RETURN DIVIDE(CurrMonth - PrevMonth, PrevMonth)
```

## Step 5: Dashboard Pages

### Page 1 — Executive Summary
- KPI Cards: Total Revenue, Total Transactions, Unique Customers, Avg Order Value, Repeat Customer Rate
- Line chart: Monthly Revenue Growth
- Donut: Repeat vs One-Time Customers
- Bar: Revenue by Category

### Page 2 — Customer Segmentation
- Pie/Bar: Revenue by Customer Segment (VIP/Frequent/Occasional/One-Time)
- Table: Top 10 Customers by Lifetime Value
- Bar: Revenue by Age Group
- Bar: Loyalty Member vs Non-Member Revenue

### Page 3 — Channel & Geography
- Bar: Revenue by Channel (Online vs In-Store)
- Map/Bar: Revenue by City
- Bar: Store-wise Performance
- Pie: Payment Method distribution

### Page 4 — Growth & Trends
- Line: Monthly New vs Returning Customer Purchases
- Bar: Discount % vs Avg Order Value
- Card: MoM Revenue Growth %
- Scatter: Order Count vs Total Spent (Customer-level)

## Step 6: Add Interactivity
- Slicers: Date range, City, Category, Channel, Customer Segment
- Cross-filter all visuals
- Drill-through: City → Customer detail

## Step 7: Export Screenshots
Save dashboard screenshots to `screenshots/` for GitHub README.
