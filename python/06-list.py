# Creación e inspección básica de la lista
my_fruit_list = ["apple", "banana", "cherry", "orange", "grapes"]
print(f"Lista de frutas: {my_fruit_list}")
print(f"Tipo de dato: {type(my_fruit_list)}")
print("-" * 40)

# Acceso directo por índice y slicing (sublistas)
print(f"Primer elemento: {my_fruit_list[0]}")
print(f"Último elemento:  {my_fruit_list[-1]}")
print(f"Sublista (primeras 3): {my_fruit_list[:3]}")
print("-" * 40)

# Recorrido con un bucle usando orden ordinal
ordinals = ["First", "Second", "Third", "Fourth", "Fifth"]
for ordinal, fruit in zip(ordinals, my_fruit_list):
    print(f"{ordinal} item of the list is {fruit}")
print("-" * 40)

# Modificación de la lista (mutabilidad)
my_fruit_list[1] = "blueberry"  # Reemplazar "banana"
my_fruit_list.append("kiwi")  # Agregar al final
print(f"Lista modificada: {my_fruit_list}")
