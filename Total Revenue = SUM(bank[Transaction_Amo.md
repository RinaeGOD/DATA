Total Revenue = SUM(bank[Transaction_Amount])

Total Profit = SUM(bank[Profit])

Profit Margin % =
DIVIDE([Total Profit], [Total Revenue])

Total Customers =
DISTINCTCOUNT(bank[Account_ID])

Avg Revenue per Customer =
DIVIDE([Total Revenue], [Total Customers])
