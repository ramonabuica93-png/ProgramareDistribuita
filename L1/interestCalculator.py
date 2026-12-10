def calculeaza_dobanda(principal, rate, time):
    return principal * rate * time / 100


while True:
    print("\n--- CALCULATOR DOBANDA ---")

    try:
        principal = float(input("Introdu suma initiala: "))
        rate = float(input("Introdu rata anuala (%): "))
        time = float(input("Introdu timpul in ani: "))

        if principal <= 0 or rate < 0 or time <= 0:
            print("Eroare: Valori invalide!")
            continue

        dobanda = calculeaza_dobanda(principal, rate, time)

        print(f"Dobanda calculata: {dobanda:.2f}")
        print(f"Suma totala: {principal + dobanda:.2f}")

    except ValueError:
        print("Eroare: Introdu doar valori numerice!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break