import pandas as pd
import csv
df =pd.read_csv("expenses.csv") #dataFrame created
df["amount"] = pd.to_numeric(df["amount"], errors="coerce") #due to bad value amount was assumed as str but to_numeric convert it back to numeral form
#print(df[df["amount"].isna()]) #shows which row do not have numeral value
#print(df["amount"].dtype)
#print(df.describe()) #count,unique elements,top value,highest frequency
#print(df.head()) #first five value,class,rangeindex,data columns
#print(df.info()) #column name,non_null constant, Dtype,memory usage
#(df.groupby("category")["amount"].sum())
#print(df["amount"].sum())                 
#print(df["amount"].max())                 
#print(df.loc[df["amount"].idxmax()])      
#totals = df.groupby("Row Labels", as_index=False)["amount"].sum()
#print(totals)
#totals.to_csv("summary_pandas.csv", index=False)
#print(df[df["category"] == "Food"])
#print(df[df["amount"] > 500])
#print(df[(df["category"] == "Food") &(df["amount"]>300)])
#print(df[(df["category"] == "Food") | (df["amount"] > 300)])
#print(df[df["category"].isin([ "Books", "Health"])])
#food=df[df["category"]=="Food"]
#print(food.sort_values("amount",ascending=False))
                                   #practise
#How many rows are in the data?
#print(len(df))
# Show only the category and amount columns.
#print(df['amount'],['category'])
# Show all expenses above 500.
#print(df[df["amount"]>500])
# Show all Transport expenses.
#print(df[(df["category"] == "Transport")])
# Show expenses from 100 to 300 inclusive
print(df[(df["amount"]>=100 )]&[(df['amount']<=300)])
# Show the Food or Groceries rows.
# Show the 5 biggest expenses.
# Show the row with the smallest amount.
# Add a column amount_with_tax equal to amount * 1.18, and print the first 5 rows.
# How many rows have a missing amount?                
