def pedir_texto(mensaje):
    while True:
        entrada = input(mensaje).strip()

        # 1. Evita que quede en blanco ("" es falso en Python)
        if not entrada:
            print("❌ Error: No puedes dejar este campo en blanco.")
            continue

        # 2. Comprueba que todos los caracteres sean letras (permitiendo espacios para nombres compuestos)
        if not entrada.replace(" ", "").isalpha():
            print("❌ Error: Por favor, usa solo letras (sin números ni símbolos).")
            continue

        return entrada


def main():
    # .title() capitaliza cada palabra (ideal para nombres compuestos como "Ana María")
    name = pedir_texto("What is your name? ").capitalize()
    print(f"Hello, {name}!")

    color = pedir_texto("What is your favorite color? ").lower()
    animal = pedir_texto("What is your favorite animal? ").lower()

    print(f"{name}, you like a {color} {animal}!")


if __name__ == "__main__":
    main()
