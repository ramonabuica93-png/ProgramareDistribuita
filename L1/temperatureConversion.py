def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


while True:
    print("\n--- CONVERTOR TEMPERATURA ---")

    try:
        celsius = float(input("Introdu temperatura in Celsius: "))

        if celsius < -273.15:
            print("Eroare: Temperatura este sub zero absolut!")
            continue

        fahrenheit = celsius_to_fahrenheit(celsius)

        print(f"Temperatura in Fahrenheit: {fahrenheit:.2f}")

    except ValueError:
        print("Eroare: Introdu o valoare numerica!")
        continue

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break