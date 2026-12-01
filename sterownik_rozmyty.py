from biblioteki import instaluj_biblioteki
instaluj_biblioteki()
import numpy as np
import matplotlib.pyplot as plt


class SterownikRozmyty:

    def __init__(self, masa, temperatura):

        self.masa = masa
        self.temperatura = temperatura

        # Zakres czasu reakcji
        self.czas = np.arange(0, 24.1, 0.1)

        # Parametry funkcji przynależności masy
        self.masa_parametry = {
            "N": (0, 0, 0.2, 0.3),
            "Śr": (0.2, 0.3, 0.7, 0.8),
            "W": (0.7, 0.8, 1, 1)
        }

        # Parametry funkcji przynależności temperatury
        self.temperatura_parametry = {
            "N": (20, 20, 36, 44),
            "Śr": (36, 44, 76, 84),
            "W": (76, 84, 100, 100)
        }

        # Parametry funkcji przynależności czasu
        self.czas_parametry = {
            "N": (0, 0, 6, 9),
            "Śr": (6, 9, 15, 18),
            "W": (15, 18, 24, 24)
        }

    def trapez(self, x, a, b, c, d):

        if x < a or x > d:
            return 0.0

        if a == b and x <= b:
            return 1.0

        if x < b:
            return (x - a) / (b - a)

        if x <= c:
            return 1.0

        if c == d and x <= d:
            return 1.0

        if x < d:
            return (d - x) / (d - c)

        return 0.0

    def fuzyfikacja(self):

        self.mu_masa = {}

        for nazwa, parametry in self.masa_parametry.items():

            self.mu_masa[nazwa] = self.trapez(
                self.masa, *parametry
            )

        self.mu_temperatura = {}

        for nazwa, parametry in self.temperatura_parametry.items():

            self.mu_temperatura[nazwa] = self.trapez(
                self.temperatura, *parametry
            )

        print("\nFUZYFIKACJA")

        print("Masa:", self.mu_masa)

        print("Temperatura:", self.mu_temperatura)

    def aktywacja_regul(self):

        self.reguly = [
            ("N", "N", "Śr"),
            ("N", "Śr", "N"),
            ("N", "W", "N"),
            ("Śr", "N", "W"),
            ("Śr", "Śr", "Śr"),
            ("Śr", "W", "N"),
            ("W", "N", "W"),
            ("W", "Śr", "W"),
            ("W", "W", "Śr")
        ]

        self.aktywacje = []

        for masa_zbior, temp_zbior, wynik in self.reguly:

            stopien = min(
                self.mu_masa[masa_zbior],
                self.mu_temperatura[temp_zbior]
            )

            self.aktywacje.append((wynik, stopien))

        print("\nAKTYWACJA REGUL MIN")

        for i, (wynik, stopien) in enumerate(self.aktywacje):
            print(f"R{i+1}: {stopien:.2f} -> {wynik}")

    def agregacja(self):

        self.aktywacja_max = {}

        for zbior in ["N", "Śr", "W"]:

            wartosci = [
                stopien
                for wynik, stopien in self.aktywacje
                if wynik == zbior
            ]

            self.aktywacja_max[zbior] = max(wartosci)

        print("\nAGREGACJA MAX")

        for zbior, wartosc in self.aktywacja_max.items():
            print(f"{zbior}: {wartosc:.2f}")

    def wyostrzanie(self):

        self.zagregowana = np.zeros(len(self.czas))

        for zbior, parametry in self.czas_parametry.items():

            alfa = self.aktywacja_max[zbior]

            funkcja = np.array([
                self.trapez(x, *parametry)
                for x in self.czas
            ])

            obcieta = np.minimum(funkcja, alfa)

            self.zagregowana = np.maximum(
                self.zagregowana,
                obcieta
            )

        licznik = np.sum(self.czas * self.zagregowana)

        mianownik = np.sum(self.zagregowana)

        if mianownik == 0:
            raise ValueError("Brak aktywnych reguł sterownika.")

        self.wynik = licznik / mianownik

        print("\nWYNIK KOŃCOWY")

        print(f"Czas reakcji: {self.wynik:.2f} godzin")

        return self.wynik

    def wykres(self):

        plt.figure(figsize=(10, 5))

        plt.plot(
            self.czas,
            self.zagregowana,
            label="Agregacja MAX"
        )

        plt.axvline(
            self.wynik,
            linestyle="--",
            label=f"Czas reakcji: {self.wynik:.2f} h"
        )

        plt.title("Sterownik rozmyty - czas reakcji")

        plt.xlabel("Czas reakcji [h]")

        plt.ylabel("Stopień przynależności")

        plt.xlim(0, 24)

        plt.ylim(0, 1)

        plt.grid()

        plt.legend()

        plt.show()

# UTWORZENIE OBIEKTU

sterownik = SterownikRozmyty(
    masa=0.75,
    temperatura=78
)

# URUCHOMIENIE METOD

sterownik.fuzyfikacja()

sterownik.aktywacja_regul()

sterownik.agregacja()

sterownik.wyostrzanie()

sterownik.wykres()