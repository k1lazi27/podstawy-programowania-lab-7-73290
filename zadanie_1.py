import pandas as pd

df = pd.read_csv(
    "demografia.csv",decimal=",",na_values=["NA", "n/a", "NaN", "."],skipinitialspace=True)

df = df.replace(r"^\s*\.\s*$", pd.NA, regex=True)

print(df)