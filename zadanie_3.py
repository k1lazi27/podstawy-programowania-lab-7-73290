import pandas as pd

df = pd.read_csv("demografia.csv",decimal=",",na_values=["NA", "n/a", "NaN", "."])

lata = df.drop(columns=["KRAJE"])

lata = lata.apply(pd.to_numeric, errors="coerce")

max_przyrost = lata.max().max()

rok = lata.max().idxmax()

idx = lata[rok].idxmax()

kraj = df.loc[idx, "KRAJE"]

print("Największy przyrost:", max_przyrost)
print("Rok:", rok)
print("Kraj:", kraj)