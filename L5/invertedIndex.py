def inverted_index(documents):
    index = {}

    for i, document in enumerate(documents):
        cuvinte = document.lower().split()

        for cuvant in cuvinte:
            if cuvant not in index:
                index[cuvant] = set()

            index[cuvant].add(i)

    return index


while True:
    print("\n--- INDEX INVERSAT ---")

    try:
        n = int(input("Introdu numarul de documente: "))

        if n <= 0:
            print("Eroare: Introdu un numar pozitiv!")
            continue

        documents = []

        for i in range(n):
            document = input(f"Introdu documentul {i}: ").strip()

            if not document:
                raise ValueError

            documents.append(document)

        rezultat = inverted_index(documents)

        print("\nRezultat:")

        for cuvant, indici in rezultat.items():
            print(f"{cuvant}: {indici}")

    except ValueError:
        print("Eroare: Date introduse invalid!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break