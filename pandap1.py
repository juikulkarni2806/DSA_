import numpy as np 
import pandas as pd 
#marks=np.array([[78,82,72,75],[65,70,72,75],[88,92,85,74],[35,55,42,63]])
#print(marks)

data={
    "Name":["Neha","Rohit","Swara","Reva"],
    "Python":[78,82,72,75],
    "DSA":[65,70,72,75],
    "DBMS":[88,92,85,74],
    "NT":[35,55,42,63]
}
df=pd.DataFrame(data)
# print(df)
# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.size)
# print(df.dtypes)
print(df[["Name","Python","DSA"]])
print(df.loc[3])
print(df.loc[1:3])