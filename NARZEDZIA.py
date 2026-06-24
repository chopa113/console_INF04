class Narzedzia:
    @staticmethod
    def licz_samogloski(ciag):
        samogloski = "aąeęiouóyAĄEĘIOUÓY"
        liczba_koncowa = 0
        if ciag == None or ciag == "":
            return 0
        for char in ciag:
            for samogloska in samogloski:
                if char == samogloska:
                    liczba_koncowa+=1
                    break
                else:
                    continue
        return liczba_koncowa
    @staticmethod
    def usun_powtorzenia(lancuch):
        finalne = ""
        for index,char in enumerate(lancuch):
            if char != lancuch[index-1]:
                finalne+=char
            else:
                pass
        return finalne

def main():
    lancuh_input = str(input("podaj lancuch: "))
    print(Narzedzia.licz_samogloski(lancuh_input))
    print(Narzedzia.usun_powtorzenia(lancuh_input))

if __name__ == "__main__":
    main()