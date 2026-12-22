import csv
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


def load_inventory(file_path: Path) -> list[Vehicle]:
    """Lee el archivo CSV y devuelve una lista de objetos Vehicle."""
    inventory: list[Vehicle] = []

    if not file_path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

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

    # Calcula el ancho máximo necesario para cada columna
    col_widths = [max(len(str(item)) for item in col) for col in zip(headers, *rows)]

    # Crea el formato dinámico para cada fila
    row_format = " | ".join(f"{{:<{width}}}" for width in col_widths)
    separator = "-+-".join("-" * width for width in col_widths)

    print("\n" + row_format.format(*headers))
    print(separator)
    for row in rows:
        print(row_format.format(*row))
    print(f"\nTotal de vehículos procesados: {len(inventory)}\n")


def main() -> None:
    csv_path = Path("car_fleet.csv")
    try:
        inventory = load_inventory(csv_path)
        print_inventory_table(inventory)
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except (KeyError, ValueError) as e:
        print(f"Error al procesar el formato de los datos del CSV: {e}")


if __name__ == "__main__":
    main()
