# ******************************************************
#  nazwa klasy: Film
#  pola: _tytul - przechowuje wartośc pustą
#  _liczba - przechowuje liczbe 0
#  metody: __init__, brak – podstawowa metoda konstruktor
#  set_tutyl, brak - setter tytuła 
#  get_tytul, self._tytul - metoda getter tytuła
#  get_liczba, self._liczba - metoda getter liczba
#  inkrementuj_liczbe, brak - metoda inkrementująca liczbę o 1
#  informacje: klasa film która reprezentuje jeden film
#  autor: 22222222222
# *****************************************************

class Film:
    def __init__(self):
        self._tytul = ""
        self._liczba = 0
    
    def set_tutyl(self,tytul):
        self._tytul = tytul
    
    def get_tytul(self):
        return self._tytul
    
    def get_liczba(self):
        return self._liczba
    
    def inkrementuj_liczbe(self):
        self._liczba = self._liczba + 1

def main():
    film = Film()

    print("Tytuł:",film.get_tytul())
    print("Liczba:",film.get_liczba())

    film.set_tutyl("Matrix")

    print(film.get_tytul())

    print("Przed inkrementacją:",film.get_liczba())

    film.inkrementuj_liczbe()

    print("Po inkrementacji:",film.get_liczba())
    

if __name__ == "__main__":
    main()
    
