def main() -> None:
    print("=== Mini Calculatrice ===")

    a_text = input("Entrez le premier nombre : ")
    b_text = input("Entrez le deuxième nombre : ")

    a = float(a_text)
    b = float(b_text)

    print(" --- Résultat --- ")
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")

    if b != 0:
        print(f"{a} / {b} = {a / b}")
    else:
        print("Division impossible(b = 0)")


if __name__ == "__main__":
    main() 