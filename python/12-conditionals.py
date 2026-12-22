import argparse
import json
import sys
from pathlib import Path

SUPPORTED_LANGUAGES = ("en", "es", "fr")
LOCALES_DIR = Path(__file__).parent / "locales"


def parse_arguments() -> argparse.Namespace:
    """Procesa el argumento de idioma desde la línea de comandos."""
    parser = argparse.ArgumentParser(
        description="Asistente de envío de paquetes multiidioma."
    )
    parser.add_argument(
        "lang",
        nargs="?",
        choices=SUPPORTED_LANGUAGES,
        default="es",
        help="Idioma de la interfaz: en, es, fr (por defecto: es)",
    )
    return parser.parse_args()


def load_translations(lang: str) -> dict:
    """Carga el diccionario de textos desde el archivo JSON correspondiente."""
    file_path = LOCALES_DIR / f"{lang}.json"

    if not file_path.is_file():
        raise FileNotFoundError(f"No se encontró el archivo de traducción: {file_path}")

    with file_path.open(mode="r", encoding="utf-8") as file:
        return json.load(file)


def ask_to_ship(messages: dict) -> None:
    """Ejecuta la lógica principal usando los textos del idioma cargado."""
    # Convertimos la lista del JSON en un set para búsqueda rápida
    affirmatives = {word.lower() for word in messages["affirmatives"]}

    user_reply = input(messages["prompt"]).strip().lower()

    if user_reply in affirmatives:
        print(messages["yes_msg"])
    else:
        print(messages["no_msg"])


def main() -> None:
    args = parse_arguments()

    try:
        translations = load_translations(args.lang)
        ask_to_ship(translations)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Error en el formato del archivo de idioma: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
