def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


while True:
    word = input("Introdu un cuvant (sau exit): ").strip()

    if word.lower() == "exit":
        break

    if not word.isalpha():
        print("Eroare: Introdu un cuvant valid!")
        continue

    if is_palindrome(word):
        print("Cuvantul este palindrom.")
    else:
        print("Cuvantul nu este palindrom.")