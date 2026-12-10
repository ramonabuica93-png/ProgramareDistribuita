def is_even(numar):
    return numar % 2 == 0


while True:
    print("\n--- PAR SAU IMPAR ---")

    try:
        numar = int(input("Introdu un numar intreg: "))

        if is_even(numar):
            print("Numarul este par.")
        else:
            print("Numarul este impar.")

    except ValueError:
        print("Eroare: Introdu un numar intreg!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break