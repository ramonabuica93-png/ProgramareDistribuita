principal = float(input("Introdu suma initiala: "))
rate = float(input("Introdu rata anuala a dobanzii: "))
time = float(input("Introdu timpul in ani: "))

interest = principal * rate * time / 100

print(f"Dobanda calculata este: {interest:.2f}")