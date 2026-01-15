import pandas as pd

df_pracownicy = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000]
})

print("Dane pracowników:")
print(df_pracownicy)

# a) Wybierz pracowników, którzy mają pensję większą niż 5000 PLN.
print("\n a) Pracownicy z pensją > 5000:")
print(df_pracownicy[df_pracownicy["Pensja"] > 5000])

# b) Posortuj pracowników według wieku (od najmłodszych do najstarszych).
print("\n b) Posortowani według wieku (rosnąco):")
print(df_pracownicy.sort_values(by="Wiek"))

# c) Zgrupuj pracowników według stanowiska i oblicz średnią pensję w każdej grupie.
print("\n c) Średnia pensja wg stanowiska:")
print(df_pracownicy.groupby("Stanowisko")["Pensja"].mean())

# d) Utwórz ramkę danych o pracownikach, którzy zmienili stanowisko i połącz ją z pierwszą na podstawie ID.
df_awans = pd.DataFrame({
    "ID": [2, 4],
    "Nowe_stanowisko": ["Senior Programista", "Team Leader"]
})

print("\n d) Połączenie danych (merge) po ID:")
df_polaczone = df_pracownicy.merge(df_awans, on="ID", how="left")
print(df_polaczone)

# e) Zapisz przygotowany DataFrame do pliku CSV.
df_polaczone.to_csv("pracownicy.csv", index=False)
print("\n e) Zapisano do pliku: pracownicy.csv")

# f) Wczytaj dane z pliku CSV i sprawdź, czy wczytanie przebiegło poprawnie.
df_wczytane = pd.read_csv("pracownicy.csv")
print("\n f) Wczytane dane z CSV:")
print(df_wczytane)