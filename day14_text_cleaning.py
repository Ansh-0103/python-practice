import pandas as pd
df=pd.read_csv("messy_data.csv")
df["amount"]=pd.to_numeric(df["amount"],errors="coerce")

#shape and nunique
print(df.shape)
print(df["category"].nunique())

#count duplicate rows
duplicate=df.duplicated().sum()
print(duplicate)
df = df.drop_duplicates()
duplicate=df.duplicated().sum()
print(duplicate)


#cleaning of category column
df["category"]=df["category"].str.strip().str.lower()
print(df["category"].nunique())

#save clean data to new file
df.to_csv("messy_clean.csv", index=False)