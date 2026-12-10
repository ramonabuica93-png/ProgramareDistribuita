def calculeaza_nota(scor):
    if scor >= 90:
        return "A"
    elif scor >= 80:
        return "B"
    elif scor >= 70:
        return "C"
    elif scor >= 60:
        return "D"
    else:
        return "F"


while True:
    print("\n--- SISTEM DE NOTARE ---")

    try:
        scor = float(input("Introdu scorul procentual (0-100): "))

        if not 0 <= scor <= 100:
            print("Eroare: Scor invalid!")
            continue

        nota = calculeaza_nota(scor)

        print("Nota:", nota)

    except ValueError:
        print("Eroare: Introdu o valoare numerica!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break