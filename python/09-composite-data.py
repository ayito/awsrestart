import argparse
import csv
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Vehicle:
    """Representa un vehículo del inventario con sus especificaciones."""

    vin: str
    make: str
    model: str
    year: int
    range: int
    top_speed: int
    zero_sixty: float
    mileage: int


def parse_arguments() -> argparse.Namespace:
    """Configura y procesa los argumentos de la línea de comandos."""
    parser = argparse.ArgumentParser(
        description="Muestra el inventario de vehículos desde un archivo CSV en formato tabla."
    )
    parser.add_argument(
        "file",
        nargs="?",
        type=Path,
        default=Path("car_fleet.csv"),
        help="Ruta al archivo CSV de vehículos (por defecto: car_fleet.csv)",
    )
    return parser.parse_args()


def load_inventory(file_path: Path) -> list[Vehicle]:
    """Lee el archivo CSV y devuelve una lista de objetos Vehicle."""
    if not file_path.is_file():
        raise FileNotFoundError(f"No se encontró un archivo válido en: {file_path}")

    inventory: list[Vehicle] = []

    with file_path.open(mode="r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            vehicle = Vehicle(
                vin=row["vin"].strip(),
                make=row["make"].strip(),
                model=row["model"].strip(),
                year=int(row["year"]),
                range=int(row["range"]),
                top_speed=int(row["topSpeed"]),
                zero_sixty=float(row["zeroSixty"]),
                mileage=int(row["mileage"]),
            )
            inventory.append(vehicle)

    return inventory


def print_inventory_table(inventory: list[Vehicle]) -> None:
    """Imprime la lista de vehículos en una tabla alineada dinámicamente."""
    if not inventory:
        print("El inventario está vacío.")
        return

    headers = [
        "VIN",
        "Marca",
        "Modelo",
        "Año",
        "Autonomía",
        "Vel. Máx",
        "0-60 mph",
        "Kilometraje",
    ]
    rows = [list(asdict(car).values()) for car in inventory]

    col_widths = [max(len(str(item)) for item in col) for col in zip(headers, *rows)]

    row_format = " | ".join(f"{{:<{width}}}" for width in col_widths)
    separator = "-+-".join("-" * width for width in col_widths)

    print("\n" + row_format.format(*headers))
    print(separator)
    for row in rows:
        print(row_format.format(*row))
    print(f"\nTotal de vehículos procesados: {len(inventory)}\n")


def main() -> None:
    args = parse_arguments()

    try:
        inventory = load_inventory(args.file)
        print_inventory_table(inventory)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except (KeyError, ValueError) as e:
        print(
            f"Error al procesar el formato de los datos del CSV: {e}",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
