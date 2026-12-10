def gaseste_impare(n):
    return list(range(1, n + 1, 2))


while True:
    print("\n--- NUMERE IMPARE ---")

    try:
        n = int(input("Introdu numarul n: "))

        if n < 1:
            print("Eroare: Introdu un numar pozitiv!")
            continue

        impare = gaseste_impare(n)

        print("Rezultat:", ", ".join(map(str, impare)))

    except ValueError:
        print("Eroare: Introdu un numar intreg!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break