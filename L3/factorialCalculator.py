def factorial(n):
    rezultat = 1

    for i in range(1, n + 1):
        rezultat *= i

    return rezultat


while True:
    intrare = input("Introdu un numar intreg (sau exit): ")

    if intrare.lower() == "exit":
        break

    try:
        n = int(intrare)

        if n < 0:
            print("Eroare: Numarul trebuie sa fie pozitiv sau zero!")
            continue

        print("Factorialul este:", factorial(n))

    except ValueError:
        print("Eroare: Introdu un numar intreg!")