import random


def pedir_numero(mensaje):
    while True:
        entrada = input(mensaje).strip()

        # 1. Evita campos vacíos
        if not entrada:
            print("❌ Error: No puedes dejar este campo en blanco.")
            continue

        # 2. Valida que sea un número entero (evita errores con letras)
        try:
            numero = int(entrada)
        except ValueError:
            print("❌ Error: Por favor, introduce un número válido.")
            continue

        # 3. Valida que esté dentro del rango permitido
        if 0 <= numero <= 100:
            return numero
        else:
            print("⚠️ El número debe estar entre 0 y 100.")


def main():
    numero_secreto = random.randint(0, 100)
    intentos = 0

    print("🎲 ¡Bienvenido al juego de adivinar el número!")
    print("He pensado un número entre 0 y 100. ¿Cuál es?")

    while True:
        intento = pedir_numero("\nIntroduce tu número: ")
        intentos += 1

        if intento < numero_secreto:
            print("🔼 Más alto (el número secreto es MAYOR).")
        elif intento > numero_secreto:
            print("🔽 Más bajo (el número secreto es MENOR).")
        else:
            print(
                f"\n🎉 ¡Felicidades! Acertaste el {numero_secreto} en {intentos} intentos."
            )
            break


if __name__ == "__main__":
    main()
