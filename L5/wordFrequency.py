import re


def word_frequency(text):
    cuvinte = re.findall(r"[^\W_]+", text.lower())
    frecvente = {}

    for cuvant in cuvinte:
        frecvente[cuvant] = frecvente.get(cuvant, 0) + 1

    return frecvente


while True:
    print("\n--- FRECVENTA CUVINTELOR ---")

    text = input("Introdu un text: ").strip()

    rezultat = word_frequency(text)

    if not rezultat:
        print("Eroare: Introdu un text valid!")
        continue

    print("Rezultat:", rezultat)

    continua = input("Vrei sa continui? (da/nu): ")

    if continua.lower() != "da":
        print("La revedere!")
        break