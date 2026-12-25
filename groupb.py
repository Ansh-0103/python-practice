import pandas as pd
df = pd.read_csv("expenses.csv")
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

#sum of all amount category wise
#print(df.groupby("category")["amount"].sum().sort_values(ascending=False))

#command to display total amount
total_amount = pd.to_numeric(df['amount'], errors='coerce').sum()
#print(total_amount)

#average amount
avg=(df.groupby("category")["amount"].mean().sort_values())
#print(avg)

#count and size
#print(df.groupby("category").count())
#print(df.groupby("category").size())

# Q4: sum, mean, max and count per category in one table
agg = df.groupby("category")["amount"].agg(["sum", "mean", "max", "count"])
#print(agg)

#top 3 expenses category
exp=df.groupby("category")["amount"].sum().head(3)
#print(exp)

# Q6: each category's share of total spend, in percent
totals = df.groupby("category")["amount"].sum()
share = (totals / totals.sum() * 100).round(1)
print(share.sort_values(ascending=False))