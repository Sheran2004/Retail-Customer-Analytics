import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(21)
random.seed(21)

N_CUSTOMERS = 1000
START_DATE = datetime(2023, 1, 1)
END_DATE   = datetime(2024, 12, 31)

CATEGORIES = {
    'Groceries':   (100, 2000),
    'Electronics': (1000, 50000),
    'Apparel':     (300, 5000),
    'Home Decor':  (200, 8000),
    'Beauty':      (150, 3000),
    'Toys':        (200, 4000),
}

STORES = ['Store_Delhi','Store_Mumbai','Store_Bengaluru','Store_Pune','Store_Chennai','Online']

CHANNELS = ['Online','In-Store']
CHANNEL_W = [0.55, 0.45]

# ─── CUSTOMER MASTER ────────────────────────────────────────
customer_profiles = []
for i in range(1, N_CUSTOMERS + 1):
    cid = f'CUST{str(i).zfill(4)}'
    join_date = START_DATE + timedelta(days=random.randint(0, 500))
    # Customer "type" determines purchase frequency
    cust_type = random.choices(
        ['one_time','occasional','frequent','vip'],
        weights=[0.30, 0.40, 0.22, 0.08]
    )[0]
    customer_profiles.append({
        'Customer_ID': cid,
        'Join_Date': join_date,
        'Customer_Type': cust_type,
        'Age_Group': random.choice(['18-25','26-35','36-45','46-55','55+']),
        'Gender': random.choice(['Male','Female','Other']),
        'City': random.choice(['Delhi','Mumbai','Bengaluru','Pune','Chennai','Hyderabad','Kolkata','Jaipur']),
        'Loyalty_Member': random.choices(['Yes','No'], weights=[0.35,0.65])[0],
    })

cust_df = pd.DataFrame(customer_profiles)

# Frequency mapping (avg orders over the period)
FREQ_MAP = {
    'one_time':   (1, 1),
    'occasional': (2, 5),
    'frequent':   (6, 15),
    'vip':        (16, 35),
}

# ─── TRANSACTIONS ───────────────────────────────────────────
rows = []
txn_counter = 1

for _, cust in cust_df.iterrows():
    n_orders = random.randint(*FREQ_MAP[cust['Customer_Type']])
    join_date = cust['Join_Date']

    for _ in range(n_orders):
        # order date must be after join date and before END_DATE
        max_days = (END_DATE - join_date).days
        if max_days <= 0:
            continue
        order_date = join_date + timedelta(days=random.randint(0, max_days))

        category = random.choice(list(CATEGORIES.keys()))
        price_range = CATEGORIES[category]
        unit_price = round(random.uniform(*price_range), 2)
        quantity = random.choices([1,2,3,4], weights=[55,25,12,8])[0]
        amount = round(unit_price * quantity, 2)

        discount_pct = random.choice([0,0,0,5,10,15,20])
        final_amount = round(amount * (1 - discount_pct/100), 2)

        channel = random.choices(CHANNELS, weights=CHANNEL_W)[0]
        store = 'Online' if channel == 'Online' else random.choice(STORES[:-1])

        rows.append({
            'Transaction_ID': f'TXN{str(txn_counter).zfill(6)}',
            'Customer_ID': cust['Customer_ID'],
            'Transaction_Date': order_date.strftime('%Y-%m-%d'),
            'Category': category,
            'Quantity': quantity,
            'Unit_Price': unit_price,
            'Discount_Pct': discount_pct,
            'Total_Amount': final_amount,
            'Channel': channel,
            'Store': store,
            'Payment_Method': random.choice(['UPI','Credit Card','Debit Card','Cash','Wallet']),
        })
        txn_counter += 1

txn_df = pd.DataFrame(rows)
txn_df = txn_df.sort_values('Transaction_Date').reset_index(drop=True)

cust_df['Join_Date'] = cust_df['Join_Date'].dt.strftime('%Y-%m-%d')

# Save
cust_df.to_csv('data/customers.csv', index=False)
txn_df.to_csv('data/transactions.csv', index=False)

print(f"customers.csv    → {len(cust_df)} rows")
print(f"transactions.csv → {len(txn_df)} rows")

order_counts = txn_df.groupby('Customer_ID').size()
repeat_customers = (order_counts > 1).sum()
print(f"\nRepeat customers : {repeat_customers} ({repeat_customers/len(cust_df)*100:.1f}%)")
print(f"One-time buyers  : {(order_counts==1).sum()}")
print(f"Total Revenue    : ₹{txn_df['Total_Amount'].sum():,.2f}")
print("\n✅ Datasets generated successfully!")
