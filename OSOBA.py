class Osoba:

    liczba_instancji = 0

    def __init__(self,id=0,imie_osoby=""):
        self.__id = id
        self.__imie_osoby = imie_osoby
        Osoba.liczba_instancji +=1
    
    def __copy__(self):
        Osoba.liczba_instancji +=1
        return Osoba(self.__id,self.__imie_osoby)
    
    def przedstaw_sie(self,argument):
        if self.__imie_osoby:
            print(f"Cześć {argument}, mam na imię {self.__imie_osoby}")
        else:
            print("Brak danych")

  
if __name__ == "__main__":
    print(f"Liczba zarejestrowanych osób to {Osoba.liczba_instancji}")
    osoba1 = Osoba()
    osoba1.przedstaw_sie("Jan")

    id_input = int(input("Podaj id: \n"))
    imie_input = str(input("Podaj imię: \n"))
    osoba2 = Osoba(id=id_input,imie_osoby=imie_input)
    osoba2.przedstaw_sie("Jan")

    osoba3 = Osoba()
    osoba3 = osoba3.__copy__()
    osoba3.przedstaw_sie("Jan")
    print(f"Liczba zarejestrowanych osób to {Osoba.liczba_instancji}")


