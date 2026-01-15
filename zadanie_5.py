import pandas as pd

df_studenci = pd.DataFrame({
    "nr_albumu": [1, 2, 3, 4, 5],
    "imie": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "wiek": [22, 21, 24, 23, 25]
})

print("Dane studentów:")
print(df_studenci)

# a)
print("\n a) Studenci z oceną > 4:")
print(df_studenci[df_studenci["ocena"] > 4])

# b)
print("\n b) Posortowani według wieku:")
print(df_studenci.sort_values(by="wiek"))

# c)
print("\n c) Średni wiek wg ocen:")
print(df_studenci.groupby("ocena")["wiek"].mean())

# d)
df_poprawa = pd.DataFrame({
    "nr_albumu": [2, 5],
    "ocena_poprawa": [4.0, 3.5]
})

print("\n d) Połączenie wyników pierwszego terminu z poprawą:")
df_polaczone = df_studenci.merge(df_poprawa, on="nr_albumu", how="left")
print(df_polaczone)

# e)
df_polaczone.to_csv("studenci.csv", index=False)
print("\n e) Zapisano do pliku: studenci.csv")

# f)
df_wczytane = pd.read_csv("studenci.csv")
print("\n f) Wczytane dane z CSV:")
print(df_wczytane)

# g)
df_polaczone.loc[len(df_polaczone)] = {
    "nr_albumu": 6,
    "imie": "Grzegorz",
    "nazwisko": "Brzęczyszczykiewicz",
    "ocena": 4.5,
    "wiek": 22,
    "ocena_poprawa": float("nan")
}

print("\n g) Po dodaniu nowego studenta:")
print(df_polaczone)

# h)
print("\n h) Unikalne wartości ocen:")
print(df_polaczone["ocena"].unique())

# i)
print("\n i) Liczba studentów z oceną 5:")
print((df_polaczone["ocena"] == 5).sum())