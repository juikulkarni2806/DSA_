import pandas as pd
marks=pd.Series([78,82,72,86],
index=["Neha","Rohit","Swara","Reva"])
#print(marks)
#print(marks["Neha"])
#print(marks["Swara"])
print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.sum())