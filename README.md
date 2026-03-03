# Proste programy konsolowe w Pythonie

Uwaga: angielska wersja README znajduje się **pod** wersją polską.  
Note: the English version of this README is **below** the Polish one.

## Wymagania

- Python 3.10 lub nowszy
- System operacyjny z terminalem/konsolą (np. Windows, Linux, macOS)

Wszystkie programy korzystają wyłącznie ze standardowej biblioteki Pythona, więc **nie jest potrzebny** plik `requirements.txt` ani instalacja dodatkowych pakietów.

## Uruchamianie programów

W folderze znajdują się cztery niezależne skrypty:

- `Kalkulator.py` – prosty kalkulator działający w terminalu
- `To-Do List w pamięci.py` – lista zadań przechowywana tylko w pamięci podczas działania programu
- `To-Do List w pliku.py` – lista zadań zapisywana w pliku tekstowym `ToDo.txt`
- `Zgadywanie liczb.py` – gra „Zgadnij liczbę” z losowaniem liczby przez komputer

Aby uruchomić wybrany program, użyj w terminalu (z katalogu tego projektu):

```bash
python "Kalkulator.py"
python "To-Do List w pamięci.py"
python "To-Do List w pliku.py"
python "Zgadywanie liczb.py"
```

Na Windows możesz też kliknąć dwukrotnie plik w eksploratorze, jeśli skojarzony jest z Pythonem, ale zalecane jest uruchamianie z konsoli, żeby widzieć wszystkie komunikaty.

## Opis programów (PL)

### 1. `Kalkulator.py`

Prosty kalkulator konsolowy, który umożliwia:

- dodawanie
- odejmowanie
- mnożenie
- dzielenie
- potęgowanie (liczba do kwadratu)
- pierwiastkowanie (pierwiastek kwadratowy)

Program działa w pętli `while True` i pozwala wielokrotnie wybierać działanie z menu. Zakończenie programu następuje po wybraniu opcji `0`.

### 2. `To-Do List w pamięci.py`

Prosta lista zadań przechowywana w pamięci (bez zapisu do pliku). Dostępne są operacje:

- dodawanie nowego zadania
- wyświetlanie wszystkich zadań z numeracją
- usuwanie zadania po numerze
- zakończenie działania programu

Program posiada podstawową walidację danych (sprawdza, czy wpisano liczbę oraz czy numer zadania mieści się w poprawnym zakresie).

### 3. `To-Do List w pliku.py`

Lista zadań, której zawartość jest zapisywana do pliku tekstowego `ToDo.txt`. Dostępne są operacje:

- dodawanie nowego zadania (dopisywanie do pliku)
- wyświetlanie wszystkich zadań z numeracją (odczyt z pliku)
- usuwanie zadania po numerze (nadpisanie pliku bez wybranej linii)
- zakończenie działania programu

Program sprawdza, czy lista nie jest pusta, oraz waliduje wprowadzane numery zadań (zakres i typ danych).

**Format pliku `ToDo.txt`**: każda linia w pliku to jedno zadanie (bez numeru – numeracja jest nadawana dopiero przy wyświetlaniu).

### 4. `Zgadywanie liczb.py`

Gra, w której komputer losuje liczbę całkowitą z zakresu od 1 do 100, a użytkownik próbuje ją odgadnąć. Po każdej próbie program informuje, czy:

- wylosowana liczba jest **mniejsza** od podanej
- wylosowana liczba jest **większa** od podanej

Po odgadnięciu liczby program wyświetla komunikat z liczbą oraz informacją, w ilu ruchach udało się ją zgadnąć. Program sprawdza również, czy użytkownik podał poprawną liczbę całkowitą.

---

# Simple console programs in Python

Note: the English version of this README is **below** the Polish one.  
Uwaga: polska wersja README znajduje się **powyżej** wersji angielskiej.

## Requirements

- Python 3.10 or newer
- Operating system with a terminal/console (e.g. Windows, Linux, macOS)

All programs use only the Python standard library, so **no** `requirements.txt` file or extra packages are needed.

## Running the programs

This folder contains four independent scripts:

- `Kalkulator.py` – a simple calculator running in the terminal
- `To-Do List w pamięci.py` – an in-memory to‑do list (data is not saved to disk)
- `To-Do List w pliku.py` – a to‑do list that stores tasks in the `ToDo.txt` text file
- `Zgadywanie liczb.py` – a “Guess the number” game where the computer chooses a number

From the project directory, run a chosen program in the terminal like this:

```bash
python "Kalkulator.py"
python "To-Do List w pamięci.py"
python "To-Do List w pliku.py"
python "Zgadywanie liczb.py"
```

On Windows you can also double‑click the file in Explorer if `.py` files are associated with Python, but using the terminal is recommended so that you can see all messages.

## Program descriptions (EN)

### 1. `Kalkulator.py`

A simple console calculator that supports:

- addition
- subtraction
- multiplication
- division
- exponentiation (number squared)
- square root

The program runs in a `while True` loop and lets you repeatedly choose operations from a numeric menu. It exits when you choose option `0`.

### 2. `To-Do List w pamięci.py`

A minimal to‑do list stored only in memory (no file or database). You can:

- add a new task
- display all tasks with numbering
- delete a task by its number
- exit the program

The script includes basic input validation (checks if a number was entered and if the task number is within the valid range).

### 3. `To-Do List w pliku.py`

A to‑do list whose contents are stored in a text file named `ToDo.txt`. You can:

- add a new task (append to the file)
- display all tasks with numbering (read from the file)
- delete a task by its number (rewrite the file without the selected line)
- exit the program

The script checks whether the list is empty and validates task numbers entered by the user (range and type).

**`ToDo.txt` file format**: each line in the file represents a single task (without a number – numbers are added only when displaying the list).

### 4. `Zgadywanie liczb.py`

A game where the computer randomly chooses an integer between 1 and 100, and the user tries to guess it. After each attempt, the program tells you whether:

- the secret number is **smaller** than the one you entered
- the secret number is **greater** than the one you entered

When you guess correctly, the script prints the number and how many attempts it took. It also validates that the user input is a valid integer.

