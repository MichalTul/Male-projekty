# To-Do List w pamięci

def sprawdz():
    while True:
        try:
            a = int(input("Co chcesz zrobić (wybierz liczbę): 1 - dodaj zadanie, 2 - wyświetl zadanie, 3 - usuń zadanie, 4 - zakończ "))
            return a
        except ValueError:
            print("Miała być liczba")

def dodaj(lista):
    lista.append(input("Wpisz zadanie: "))
    print("Poprawnie dodano")
def wyswietl(lista):
    if lista:
        i = 1
        for element in lista:
            print(i, element)
            i += 1
    else:
        print("Lista jest pusta")
def usun(lista):
    if lista:
        while True:
            try:
                pomocnicza = int(input("Wpisz numer zadania, które ma być usunięte: "))
                if pomocnicza > len(lista) or pomocnicza < 1:
                    print("Liczba musi być z zakresu od 1 do",len(lista))
                    continue
                else:
                    break
            except ValueError:
                print("Miał być numer / liczba")
        lista.pop(pomocnicza-1)
        print("Poprawnie usunięto")
    else:
        print("Lista jest pusta")

zadania = []

while True:
    opcja = sprawdz()

    match opcja:
        case 1:
            dodaj(zadania)
        case 2:
            wyswietl(zadania)
        case 3:
            usun(zadania)
        case 4:
            break