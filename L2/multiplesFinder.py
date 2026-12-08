x = int(input("Introdu numarul x: "))
y = int(input("Introdu numarul y: "))

if x > 0 and y > 0:
    print("Multiplii:", *range(x, y, x))
else:
    print("Introdu numere strict pozitive!")