def maximum_minimum(numere):
    return max(numere), min(numere)


while True:
    intrare = input("Introdu numere separate prin virgula (sau exit): ")

    if intrare.lower() == "exit":
        break

    try:
        numere = list(map(int, intrare.split(",")))

        maxim, minim = maximum_minimum(numere)

        print("Maximul este:", maxim)
        print("Minimul este:", minim)

    except ValueError:
        print("Eroare: Introdu doar numere intregi!")