AFFIRMATIVE_RESPONSES = {"yes", "y", "sí", "si", "s"}


def ask_to_ship() -> None:
    """Solicita confirmación al usuario aceptando múltiples variantes afirmativas."""
    user_reply = (
        input("Do you need to ship a package? (Enter yes/no or sí/no): ")
        .strip()
        .lower()
    )

    if user_reply in AFFIRMATIVE_RESPONSES:
        print("We can help you ship that package!")
    else:
        print("Please come back when you need to ship a package. Thank you.")


if __name__ == "__main__":
    ask_to_ship()
