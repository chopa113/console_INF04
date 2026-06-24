class Pesel:
# **********************************************
# nazwa funkcji: __init__
# opis funkcji: konstruktor w python
# parametry: self: podstawowy parametr instancji klasy
# pesel: string który przedstawia pesel
# zwracany typ i opis: brak
# autor: 0000000000000
# ***********************************************

    def __init__(self,pesel):
        self.pesel = pesel

# **********************************************
# nazwa funkcji: plec
# opis funkcji: metoda która sprawdza płeć peselu
# parametry: self: podstawowy parametr instancji klasy
# zwracany typ i opis: string K jak jest to kobieta M jak jest to męszczyzna
# autor: 0000000000000
# ***********************************************

    def plec(self):
        if int(self.pesel[10-1]) % 2 != 0:
            return("M")
        else:
            return("K")

# **********************************************
# nazwa funkcji: sprawdz
# opis funkcji: metoda sprawdzająca zgodność peselu
# parametry: self: podstawowy parametr instancji klasy
# zwracany typ i opis: Boolean True jak pesel jest zgodny False jak nie jest zgodny
# autor: 0000000000000
# ***********************************************

    def sprawdz(self):
        waga = "1379137913"
        S = 0
        for i in range(0,10):
            S += int(self.pesel[i]) * int(waga[i])
        M = S % 10
        if M == 0:
            R = 0
        else:
            R = 10-M
        if int(self.pesel[10]) == R:
            return(True)
        else:
            return(False)

# **********************************************
# nazwa funkcji: main
# opis funkcji: funkcja główna
# parametry: brak
# zwracany typ i opis: brak
# autor: 0000000000000
# ***********************************************

def main():
    a = input("podaj pesel: ")
    pesel = Pesel(a) #55030101193
    if pesel.plec() == "K":
        print("Kobieta")
    else:
        print("Mężczyzna")
    
    if pesel.sprawdz() == True:
        print("Pesel jest zgodny!")
    else:
        print("Pesel nie jest zgodny!")


if __name__ == "__main__":
    main()
    
    
