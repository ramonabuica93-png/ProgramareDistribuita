import random

numar_secret = random.randint(1, 20)

print("Ghiceste numarul intre 1 si 20!")
print("Ai 5 incercari.")

for i in range(1, 6):
    numar = int(input(f"Incercarea {i}: "))

    if numar == numar_secret:
        print("Corect!")
        break
    elif numar < numar_secret:
        print("Prea mic!")
    else:
        print("Prea mare!")
else:
    print(f"Ai pierdut! Numarul era {numar_secret}.")