import random

# ************************
# nazwa: rzuc_koscmi
# opis: funkcja losująca oraz wypisywająca rzuty kostek
# parametry: a - liczba rzutów 
# zwracany typ i opis: [] tablica  lista wszsytkich wylosowanych oczek
# autor: 4444444444444
# ************************

def rzuc_koscmi(a):
    lista = []
    for i in range(a):
        liczba_losowa = random.randint(1,6)
        lista.append(liczba_losowa)
        print(f"Kostka {i+1}: ",liczba_losowa)
    return lista

# ************************
# nazwa: licz_sume
# opis: funkcja licząca sumę
# parametry: lista - [] tablica wszsytkich wylosowanych oczek
# zwracany typ i opis: int suma wszystkich oczek 
# autor: 4444444444444
# ************************

def licz_sume(lista):
    return int(sum(lista))

# ************************
# nazwa: main
# opis: funkcja główna która komunikuje się z użytkownikiem oraz wypisuje treść
# parametry: brak
# zwracany typ i opis: brak
# autor: 4444444444
# ************************

def main():
    while(True):
        a = int(input("Ile kostek chcesz rzucić?(3 - 10)\n"))
        if a >= 3 and a<=10:
            lista = rzuc_koscmi(a)
            print("Liczba uzyskanych punktów:",licz_sume(lista))
            while(True):
                jeszcze_raz = input("Jeszcze raz? (t/n)\n")
                if jeszcze_raz == "n":
                    exit()
                elif jeszcze_raz == "t":
                    break
                else:
                    print("Proszę wpisać n albo t!")
                    continue

if __name__ == "__main__":
    main()