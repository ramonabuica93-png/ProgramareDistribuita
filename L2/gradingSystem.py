scor = float(input("Introdu scorul procentual (0-100): "))

if not 0 <= scor <= 100:
    print("Scor invalid!")
elif scor >= 90:
    print("Nota A")
elif scor >= 80:
    print("Nota B")
elif scor >= 70:
    print("Nota C")
elif scor >= 60:
    print("Nota D")
else:
    print("Nota F")
ffff