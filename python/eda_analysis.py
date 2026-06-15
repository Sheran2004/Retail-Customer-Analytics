"""
Retail / Customer Analytics - EDA Script
Generates key insights and visualizations for the Power BI dashboard project.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

txn = pd.read_csv('data/transactions.csv', parse_dates=['Transaction_Date'])
cust = pd.read_csv('data/customers.csv', parse_dates=['Join_Date'])

print("="*60)
print("RETAIL / CUSTOMER ANALYTICS — EDA")
print("="*60)

# ─── 1. OVERVIEW ───────────────────────────────────────────
total_revenue = txn['Total_Amount'].sum()
total_txns = txn['Transaction_ID'].nunique()
unique_customers = txn['Customer_ID'].nunique()
avg_order_value = txn['Total_Amount'].mean()

print(f"\n📊 OVERVIEW")
print(f"Total Revenue       : ₹{total_revenue:,.2f}")
print(f"Total Transactions  : {total_txns:,}")
print(f"Unique Customers    : {unique_customers:,}")
print(f"Avg Order Value     : ₹{avg_order_value:,.2f}")

# ─── 2. MONTHLY REVENUE GROWTH ─────────────────────────────
txn['Month'] = txn['Transaction_Date'].dt.to_period('M')
monthly = txn.groupby('Month')['Total_Amount'].sum()

plt.figure()
monthly.plot(kind='line', marker='o', color='#2E86AB')
plt.title('Monthly Revenue Growth', fontsize=14, fontweight='bold')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('python/01_monthly_revenue_growth.png', dpi=120)
plt.close()
print("\n✅ Saved: 01_monthly_revenue_growth.png")

# ─── 3. REPEAT vs ONE-TIME CUSTOMERS ───────────────────────
order_counts = txn.groupby('Customer_ID')['Transaction_ID'].count()
cust_type = order_counts.apply(lambda x: 'Repeat Customer' if x > 1 else 'One-Time Customer')
type_counts = cust_type.value_counts()

plt.figure()
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%',
        colors=['#3B8686','#C73E1D'], startangle=90)
plt.title('Repeat vs One-Time Customers', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('python/02_repeat_vs_onetime.png', dpi=120)
plt.close()
print("✅ Saved: 02_repeat_vs_onetime.png")

# ─── 4. CATEGORY-WISE REVENUE ──────────────────────────────
cat_revenue = txn.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)

plt.figure()
cat_revenue.plot(kind='bar', color='#F18F01')
plt.title('Revenue by Category', fontsize=14, fontweight='bold')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('python/03_category_revenue.png', dpi=120)
plt.close()
print("✅ Saved: 03_category_revenue.png")

# ─── 5. CHANNEL PERFORMANCE ─────────────────────────────────
channel_revenue = txn.groupby('Channel')['Total_Amount'].sum()

plt.figure()
channel_revenue.plot(kind='bar', color=['#2E86AB','#A23B72'])
plt.title('Revenue by Channel (Online vs In-Store)', fontsize=14, fontweight='bold')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/04_channel_performance.png', dpi=120)
plt.close()
print("✅ Saved: 04_channel_performance.png")

# ─── 6. CUSTOMER SEGMENTATION (by order frequency) ─────────
def segment(n):
    if n >= 16: return 'VIP'
    elif n >= 6: return 'Frequent'
    elif n >= 2: return 'Occasional'
    else: return 'One-Time'

order_counts_df = order_counts.reset_index()
order_counts_df.columns = ['Customer_ID', 'Order_Count']
order_counts_df['Segment'] = order_counts_df['Order_Count'].apply(segment)

seg_revenue = txn.merge(order_counts_df[['Customer_ID','Segment']], on='Customer_ID')
seg_revenue = seg_revenue.groupby('Segment')['Total_Amount'].sum().sort_values(ascending=False)

plt.figure()
seg_revenue.plot(kind='bar', color='#8E44AD')
plt.title('Revenue by Customer Segment', fontsize=14, fontweight='bold')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/05_customer_segments.png', dpi=120)
plt.close()
print("✅ Saved: 05_customer_segments.png")

# ─── 7. CITY-WISE REVENUE ───────────────────────────────────
city_revenue = txn.merge(cust[['Customer_ID','City']], on='Customer_ID').groupby('City')['Total_Amount'].sum().sort_values(ascending=False)

plt.figure()
city_revenue.plot(kind='barh', color='#3B8686')
plt.title('Revenue by City', fontsize=14, fontweight='bold')
plt.xlabel('Revenue (₹)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('python/06_city_revenue.png', dpi=120)
plt.close()
print("✅ Saved: 06_city_revenue.png")

# ─── KEY INSIGHTS ──────────────────────────────────────────
print("\n" + "="*60)
print("📌 KEY BUSINESS INSIGHTS")
print("="*60)
print(f"1. Repeat customer rate     : {type_counts['Repeat Customer']/type_counts.sum()*100:.1f}%")
print(f"2. Top revenue category     : {cat_revenue.index[0]} (₹{cat_revenue.iloc[0]:,.0f})")
print(f"3. Top channel              : {channel_revenue.idxmax()} (₹{channel_revenue.max():,.0f})")
print(f"4. Top customer segment     : {seg_revenue.index[0]} (₹{seg_revenue.iloc[0]:,.0f})")
print(f"5. Top city by revenue      : {city_revenue.index[0]} (₹{city_revenue.iloc[0]:,.0f})")

first_month = monthly.iloc[0]
last_month = monthly.iloc[-1]
growth = ((last_month - first_month) / first_month) * 100
print(f"6. Revenue growth (first→last month): {growth:.1f}%")

print("\n✅ EDA Complete! All charts saved in python/ folder.")
