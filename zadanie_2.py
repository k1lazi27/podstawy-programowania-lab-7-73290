import pandas as pd

df = pd.read_csv("demografia.csv",decimal=",",na_values=["NA", "n/a", "NaN", "."])

df["2022"] = pd.to_numeric(df["2022"], errors="coerce")

idx = df["2022"].idxmax()   # pomija NaN (skipna=True domyślnie)

print("Kraj:", df.loc[idx, "KRAJE"])
print("Największy przyrost w 2022:", df.loc[idx, "2022"])