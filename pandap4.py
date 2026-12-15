import pandas as pd
df=pd.read_csv("sales.csv")
# print(df)
df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)
df["Price_Category"]=df["Price"].apply(
    lambda x:"Premium" if x>100
    else "Medium" if x>30
    else "Budget"
)
# print(df[["Product","Price","Price_Category"]])
df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[["Product","Price","Discount","Disc_Price"]])