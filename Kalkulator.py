# Prosty kalkulator

from cmath import sqrt

def plus(a,b):
    print("Wynik to: ",a+b)

def minus(a,b):
    print("Wynik to: ",a-b)

def razy(a,b):
    print("Wynik to: ",a*b)

def podziel(a,b):
    print("Wynik to: ",a/b)

def potega(a):
    print("Wynik to: ",a*a)

def pierwiastek(a):
    print("Wynik to: ",sqrt(a))

while True:
    wynik = int(input("Wybierz jakie działanie chcesz wykonać:\n\t1 - Dodawanie\n\t2 - Odejmowanie\n\t3 - "
                     "Mnożenie\n\t4 - Dzielenie\n\t5 - Potęgowanie\n\t6 - Pierwiastkowanie\n\t0 - Koniec: "))
    match wynik:
        case 1:
            a = int(input("Podaj pierwszą liczbę: "))
            b = int(input("Podaj drugą liczbę: "))
            plus(a, b)
        case 2:
            a = int(input("Podaj pierwszą liczbę: "))
            b = int(input("Podaj drugą liczbę: "))
            minus(a, b)
        case 3:
            a = int(input("Podaj pierwszą liczbę: "))
            b = int(input("Podaj drugą liczbę: "))
            razy(a, b)
        case 4:
            a = int(input("Podaj pierwszą liczbę: "))
            b = int(input("Podaj drugą liczbę: "))
            podziel(a, b)
        case 5:
            a = int(input("Podaj liczbę: "))
            potega(a)
        case 6:
            a = int(input("Podaj liczbę: "))
            pierwiastek(a)
        case 0:
            break