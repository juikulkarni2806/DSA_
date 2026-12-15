import pandas as pd
df=pd.read_csv("sales.csv")
#print(df)
#Exploring and understanding dataset
# print(df.head())#First 5 records
# print(df.tail())#Last 5 records
# print(df.shape)#No. of rows and columns
# print(df.info())#column datatypes and not null values
# #Statistical summery of dataset
# print(df.describe())#Statistical Summery
# #unique Categories
# print(df["Category"].unique())
# #occurance of each unique category
# print(df["Category"].value_counts())
# #Filtering and Sorting
# #the products based on price
# exp_product=df[df["Price"]>100]
# print(exp_product)
# #Filtering data based on multiple conditions
# result=df[(df["Category"]=="Electronics")&(df["Price"]>50)]
# print(result)
# #Sort products by price
# sorted_df=df.sort_values(by="Price",ascending=False)
# print(sorted_df)

# sort_df=df.sort_values(by=["Category","Price"],ascending=[True,False])
# print(sort_df)

data={
    "Name":["Rohan","Harshita","Chitra","Rohan","Amey","Chitra"],
    "Marks":[85,75,74,85,91,74],
    "Attendance":[72,56,None,85,72,None]
}
df=pd.DataFrame(data)
print(df)
print(df.isnull())
print(df.isnull().sum())

#remove records containing missing values
clean_df=df.dropna()
print(clean_df)
#fill missing values
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
print(df)
#Identify duplicate records
print(df.duplicated())
df=df.drop_duplicates()
print(df)