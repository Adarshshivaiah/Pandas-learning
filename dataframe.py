import pandas as pd
df = pd.DataFrame({
    "name": ["anawar", "bob", "janna", "mare"],      # 4 names
    "marks": [99, 87, 55, 70],     # 4 marks out of 100
    "grade": ["A+", "B", "C", "B+"]      # 4 grades like A, B, C
})

print(df.shape)
print(df.columns)
print(df.dtypes)