import pandas as pd

df = pd.read_csv("banking_sales_data.csv")

df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'])
df['Profit'] = df['Transaction_Amount'] - df['Cost']

df.drop_duplicates(inplace=True)


