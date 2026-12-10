def cauta_element(tupla, valoare):
    if valoare in tupla:
        return tupla.index(valoare)

    return -1


while True:
    intrare = input("Introdu numere separate prin virgula (sau exit): ")

    if intrare.lower() == "exit":
        break

    try:
        tupla = tuple(map(int, intrare.split(",")))
        valoare = int(input("Introdu valoarea cautata: "))

        index = cauta_element(tupla, valoare)

        print("Tupla:", tupla)

        if index != -1:
            print(f"{valoare} se regaseste in tupla la indexul {index}.")
        else:
            print("Valoarea nu se regaseste in tupla.")

    except ValueError:
        print("Eroare: Introdu doar numere intregi!")