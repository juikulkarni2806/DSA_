import pandas as pd
import matplotlib.pyplot as plt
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
# print(df[["Product","Price","Discount","Disc_Price"]])
#Category Specific Discount
disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08

}
df["Discount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))
# print(df[["Product","Category","Price","Discount_Rate","Final_Price"]])

# Grouping
category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)

category_qty=df.groupby("Category")["Quantity"].sum()
# print(category_qty)
#Multiple Aggregate
category_report=df.groupby("Category").agg(
    Total_ord=("OrderID","count"),
    Total_qty=("Quantity","sum"),
    Total_rev=("Revenue","sum"),
    Avg_order_revenue=("Revenue","mean"),
    Avg_Unit_price=("Price","mean")
)
# print(category_report.round(2))
# print("Total Revenue:",df["Revenue"].sum())
# print("Total Quantity Sold:",df["Quantity"].sum())
# print("Average Revenue per Order:",df["Revenue"].mean())
# print("Highest Order revenue:",df["Revenue"].max())
# print("Lowest Order revenue:",df["Revenue"].min())
# print("TotalOrder:",df["OrderID"].count())
#Concatinating
group1=pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,67]
})
group2=pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[65,95]
})
combined=pd.concat(
    [group1,group2],
    ignore_index=True
)
print(combined)
#Date and Time Data
sensor_data=pd.DataFrame({
    "date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00"
    ],
    "Temperature":[25,30,31,29,31],
    "Humidity":[65,60,58,63,61]
})
sensor_data["date"]=pd.to_datetime(sensor_data["date"])
print(sensor_data)
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product wise Revenue"
)
# plt.show()
sensor_data["Temperature"].plot(
    kind="hist",
    title="Temperature Distribution",
    bins=5
)
# plt.show()
sensor_data["Temperature"].plot(
    kind="line",
    title="Temperature variation")
plt.show()