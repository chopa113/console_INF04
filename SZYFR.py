import unittest

def szyfrowanie(tekst_jawny,klucz):
    alfabet = "abcdefghijklmnopqrstuvwxyz"
    koniec = ""
    for litera in tekst_jawny:
        if litera in alfabet:
            if alfabet.find(litera) + klucz >= 25:
                koniec += str(alfabet[alfabet.find(litera)-26+klucz])
            else:
                koniec += str(alfabet[alfabet.find(litera)+klucz])
        else:
            koniec +=litera
            continue
    return(koniec)
    
class TestSzyfrowanie(unittest.TestCase):
    def testSzyfrowanie1(self):
        self.assertEqual(szyfrowanie("abc",3),"def")

    def testSzyfrowanie2(self):
        self.assertEqual(szyfrowanie("xyz",3),"abc")

    def testSzyfrowanie3(self):
        self.assertEqual(szyfrowanie("def",-3),"abc")

    def testSzyfrowanie4(self):
        self.assertEqual(szyfrowanie("abc",29),"def")

    def testSzyfrowanie5(self):
        self.assertEqual(szyfrowanie("ab cd",2),"cd ef")

def main():
    tekst = str(input("podaj tekst jawny: "))
    try:
        klucz = int(input("podaj klucz: "))
    except:
        print("wartość klucz powinna byc liczbą!")
        exit()
    print(szyfrowanie(tekst,klucz))

if __name__ == "__main__":
    # main()
    unittest.main()
