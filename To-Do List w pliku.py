# To-Do List w pliku

def sprawdz():
    while True:
        try:
            a = int(input("Co chcesz zrobić (wybierz liczbę): 1 - dodaj zadanie, 2 - wyświetl zadanie, 3 - usuń zadanie, 4 - zakończ "))
            return a
        except ValueError:
            print("Miała być liczba")

def dodaj(lista):
    with open(lista, 'a') as plik:
        plik.write(input("Wpisz zadanie: ") + "\n")
    print("Poprawnie dodano")

def wyswietl(lista):
    with open(lista, 'r') as plik:
        linie = plik.readlines()

        if not linie:
            print("Lista jest pusta")
            return

        for i,linia in enumerate(linie, start=1):
            print(i, linia.strip())

def usun(lista):
    with open(lista, 'r') as plik:
        linie = plik.readlines()

        if not linie:
            print("Lista jest pusta")
            return

        while True:
            try:
                pomocnicza = int(input("Wpisz numer zadania, które ma być usunięte: "))
                if 1 <= pomocnicza <= len(linie):
                    break
                else:
                    print("Liczba musi być z zakresu od 1 do",len(linie))
            except ValueError:
                print("Miał być numer / liczba")

        del linie[pomocnicza-1]

        with open(lista, 'w', encoding="utf-8") as plik:
            plik.writelines(linie)
        print("Poprawnie usunięto")


with open("ToDo.txt", 'a') as f:
    while True:
        opcja = sprawdz()

        match opcja:
            case 1:
                dodaj("ToDo.txt")
            case 2:
                wyswietl("ToDo.txt")
            case 3:
                usun("ToDo.txt")
            case 4:
                break