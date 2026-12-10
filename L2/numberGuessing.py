import random


def joaca_runda():
    numar_secret = random.randint(1, 20)
    incercari = 5

    print("\n--- GHICESTE NUMARUL ---")
    print("Ghiceste un numar intre 1 si 20!")
    print("Ai 5 incercari.")

    while incercari > 0:
        try:
            numar = int(input(f"Incercari ramase {incercari}: "))

            if not 1 <= numar <= 20:
                print("Eroare: Numarul trebuie sa fie intre 1 si 20!")
                continue

            incercari -= 1

            if numar == numar_secret:
                print("Corect!")
                return
            elif numar < numar_secret:
                print("Prea mic!")
            else:
                print("Prea mare!")

        except ValueError:
            print("Eroare: Introdu un numar intreg!")

    print(f"Ai pierdut! Numarul era {numar_secret}.")


while True:
    joaca_runda()

    continua = input("Vrei sa joci din nou? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break