import random
class Losowanie:

# ***********************************
# nazwa metody: __init__
# opis metody: podstawowy konstruktor w python
# parametry: self - parametr reprezentujący instancje
# ile - parametr przechowywający informacje o ilości losów
# zwracany typ i opis: brak
# autor: 00000000000000000
# ***********************************

    def __init__(self,ile):
        self.ile = ile

# ***********************************
# nazwa metody: generuj
# opis metody: metoda generująca zbiór wyników losowania zawierająca wybranąilosc losowan skladających z 6 elementów
# parametry: self - parametr reprezentujący instancje
# zwracany typ i opis: lista [] zwraca zbior sześciu wyników loswania
# autor: 00000000000000000
# ***********************************

    def generuj(self):
        zbior = []
        for _ in range(int(self.ile)):
            wynik = []
            i = 0
            while(i != 6):
                liczba_losowa = random.randint(1,49)
                if liczba_losowa in wynik:
                    continue
                else:
                    wynik.append(liczba_losowa)
                    i+=1
            zbior.append(wynik)
        return zbior
    
# ***********************************
# nazwa metody: generuj
# opis metody: metoda wyswietlajaca zestawy i wystąpienia
# parametry: self - parametr reprezentujący instancje
# zbior - zbior sześciu wyników loswania
# zwracany typ i opis: brak
# autor: 00000000000000000
# ***********************************
    
    def wyswietl(self,zbior):
        lista_wystapien = {}
        print("Zestawy wylosowanych liczb:")
        for index,wynik in enumerate(zbior):
            print("Losowanie ",index+1,":",*wynik)
        for _ in range(1,50):
            lista_wystapien[_] = 0
        for indeks,los in enumerate(zbior):
            for liczba in los:
                if liczba not in lista_wystapien:
                    lista_wystapien[liczba] = 1
                else:
                    lista_wystapien[liczba] = lista_wystapien[liczba]+1
        for _ in sorted(lista_wystapien.keys()):
            print("Wystąpienie liczby",_,":",lista_wystapien[_])
            

if __name__ == "__main__":
    a = input("Ile wygenerować losowań?\n")
    losowanie1 = Losowanie(a)
    losowanie1.wyswietl(losowanie1.generuj())