def gaseste_multipli(x, y):
    return list(range(x, y, x))


while True:
    print("\n--- CAUTATOR DE MULTIPLI ---")

    try:
        x = int(input("Introdu numarul x: "))
        y = int(input("Introdu numarul y: "))

        if x <= 0 or y <= 0:
            print("Eroare: Introdu numere strict pozitive!")
            continue

        multipli = gaseste_multipli(x, y)

        if multipli:
            print("Multiplii:", ", ".join(map(str, multipli)))
        else:
            print("Nu exista multipli pozitivi in interval.")

    except ValueError:
        print("Eroare: Introdu numere intregi!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break