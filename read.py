import pandas as pd

df = pd.read_csv("students.csv")

# The 6-line exploration ritual
print(df.shape)
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df["Pclass"].value_counts())

