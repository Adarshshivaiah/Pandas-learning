import pandas as pd

cities = pd.Series(
    [21.0, 20.7, 13.0, 10.5, 9.7],
    index=["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai"]
)

print(cities)
print("\nBangalore population:", cities["Bangalore"])
