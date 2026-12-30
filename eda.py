import pandas as pd

df = pd.read_csv("ai4i2020.csv")  
print(df.shape)                   
print(df.head())                   
print(df["Machine failure"].value_counts())  