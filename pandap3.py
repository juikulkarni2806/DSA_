import pandas as pd
df=pd.read_csv("sales.csv")
#print(df)
#Exploring and understanding dataset
print(df.head())#First 5 records
print(df.tail())#Last 5 records
print(df.shape)#No. of rows and columns
print(df.info())#column datatypes and not null values
#Statistical summery of dataset
print(df.describe())#Statistical Summery
#unique Categories
print(df["Category"].unique())
#occurance of each unique category
print(df["Category"].value_counts())