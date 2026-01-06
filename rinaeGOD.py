import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/raw_sales_data.csv")

# Data cleaning
df.drop_duplicates(inplace=True)
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Profit'] = df['Revenue'] - df['Cost']

# KPI calculations
total_revenue = df['Revenue'].sum()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_revenue) * 100

print(f"Total Revenue: R{total_revenue:,.2f}")
print(f"Total Profit: R{total_profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")

# Monthly trend
df['Month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Revenue'].sum()

monthly_sales.plot(title="Monthly Revenue Trend")
plt.show()
