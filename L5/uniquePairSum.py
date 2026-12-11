def unique_pair_sum(numbers, target):
    perechi = set()

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            a = numbers[i]
            b = numbers[j]

            if a + b == target:
                perechi.add((min(a, b), max(a, b)))

    return perechi


while True:
    print("\n--- PERECHI CU SUMA DATA ---")

    try:
        numbers = list(map(int, input("Introdu numere separate prin virgula: ").split(",")))
        target = int(input("Introdu valoarea tinta: "))

        rezultat = unique_pair_sum(numbers, target)

        if rezultat:
            print("Rezultat:", rezultat)
        else:
            print("Nu exista perechi cu suma data.")

    except ValueError:
        print("Eroare: Introdu doar numere intregi!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break