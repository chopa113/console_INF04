class Urzadzenia:   
# *************************
#   nazwa: wyswietlKomunikat
#   opis: metoda wyswietlająca komunikat
#   parametry: komunikat - komunikat urządzenia
#   zwracany typ i opis: brak
#   autor: 33333333333
# *************************
    def wyswietlKomunikat(self,komunikat):
        print(komunikat)

class Pralka(Urzadzenia):

# *************************
#   nazwa: __init__
#   opis: podstawowy konstruktor klasy Pralka
#   parametry: self - odpowiednik instancji klasy
#   zwracany typ i opis: brak
#   autor: 3333333333333
# *************************

    def __init__(self):
        self.__numer = 0

# *************************
#   nazwa: ustaw_program
#   opis: metoda ustawiająca program pralki
#   parametry: self - odpowiednik instancji klasy
#   numer - numer od 1 do 12 który odpowiada za numer programu
#   zwracany typ i opis: brak
#   autor: 3333333333333
# *************************

    def ustaw_program(self,numer):
        if(numer>=1 and numer<=12):
            self.__numer = numer
        else:
            self.__numer = 0
        return self.__numer
    
class Odkurzacz(Urzadzenia):

# *************************
#   nazwa: __init__
#   opis: podstawowy konstruktor klasy Pralka
#   parametry: self - odpowiednik instancji klasy
#   zwracany typ i opis: brak
#   autor: 3333333333333
# *************************

    def __init__(self):
        self.__stan = False

# *************************
#   nazwa: on
#   opis: metoda włączająca odkurzacz gdy jest on juz wyłączony
#   parametry: self - odpowiednik instancji klasy
#   zwracany typ i opis: brak
#   autor: 3333333333333
# *************************

    def on(self):
        if self.__stan == False:
            self.__stan = True
            self.wyswietlKomunikat("Odkurzacz włączono")

# *************************
#   nazwa: off
#   opis: metoda wyłączająca odkurzacz gdy jest on juz włączony
#   parametry: self - odpowiednik instancji klasy
#   zwracany typ i opis: brak
#   autor: 3333333333333
# *************************

    def off(self):
        if self.__stan == True:
            self.__stan = False
            self.wyswietlKomunikat("Odkurzacz wyłączono")

def main():
    pralka = Pralka()
    odkurzacz = Odkurzacz()
    try:
        numer_prania = int(input("Podaj numer prania 1..12\n"))
    except:
        print("numer programu powinien byc liczbą")
        exit()
    
    if(numer_prania>=1 and numer_prania<=12):
        pralka.ustaw_program(numer_prania)
        print("Program został ustawiony")
    else:
        print("Podano niepoprawny numer programu")

    odkurzacz.on()
    odkurzacz.on()
    odkurzacz.on()
    odkurzacz.wyswietlKomunikat("Odkurzacz wyładował się")
    odkurzacz.off()

        

if __name__ == "__main__":
    main()