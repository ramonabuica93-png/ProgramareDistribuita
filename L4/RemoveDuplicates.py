def elimina_duplicate(numere):
    unice = []

    for numar in numere:
        if numar not in unice:
            unice.append(numar)

    return unice


while True:
    intrare = input("Introdu numere separate prin virgula (sau exit): ")

    if intrare.lower() == "exit":
        break

    try:
        numere = list(map(int, intrare.split(",")))

        rezultat = elimina_duplicate(numere)

        print("Rezultat:", ", ".join(map(str, rezultat)))

    except ValueError:
        print("Eroare: Introdu doar numere intregi!")