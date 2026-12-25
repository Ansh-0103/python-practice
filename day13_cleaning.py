import pandas as pd
df = pd.read_csv("expenses.csv")
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["date"] = pd.to_datetime(df["date"], errors="coerce") 
 #datatype info
#print(df.info())

#to check missing value
#print(df[df.isna().any(axis=1)])

# Q4: total amount after dropping rows with a missing amount
no_missing = df.dropna(subset=["amount"])
print(no_missing["amount"].sum())

# Q5: total amount per month
df["month"] = df["date"].dt.month
print(df.groupby("month")["amount"].sum())

# Q6: save a cleaned copy (new file, never expenses.csv)
clean = df.dropna()
print(len(clean))
clean.to_csv("expenses_clean.csv", index=False)
