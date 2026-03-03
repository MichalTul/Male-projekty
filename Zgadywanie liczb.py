# Gra "Zgadnij liczbę"

import random

liczba = random.randint(1,100)
licznik = 0

while True:
    try:
        podana = int(input("Podaj liczbę całkowitą: "))
        licznik += 1
        if podana > liczba:
            print("Liczba jest mniejsza")
        elif podana < liczba:
            print("Liczba jest większa")
        else:
            print("Zgadłeś/aś, liczba to", liczba,", zajęło Ci to",licznik,"ruchów")
            break
    except ValueError:
        print("Miałeś/aś podać liczbę całkowitą")