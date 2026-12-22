## Bonus: Cleaning preproinsulin-seq.txt programmatically
# Cleaning source data files is a common task in computer programming. You could programmatically clean preproinsulin-seq.txt in several ways—for example, by using Bash, Python, or another programming language of choice. Try using regex to programmatically strip the file of ORIGIN, its numbers, the two slashes (//), spaces, and line breaks or return carriages. You could also confirm programmatically that the file has 110 characters.

import re

# 1. Leer tu fichero original
with open("preproinsulin-seq.txt", "r") as file:
    raw_data = file.read()

# 2. Eliminar 'ORIGIN', números (1 y 61), '//' y todos los espacios/saltos de línea
cleaned_data = re.sub(r"ORIGIN|\d+|//|\s+", "", raw_data)

# 3. Guardar la secuencia limpia en un nuevo archivo
with open("preproinsulin-seq-clean.txt", "w") as file:
    file.write(cleaned_data)

# 4. Confirmar que tiene 110 caracteres
print("Secuencia limpia:", cleaned_data)
print("Total de caracteres:", len(cleaned_data))
assert len(cleaned_data) == 110, (
    f"Error: se esperaban 110 caracteres, hay {len(cleaned_data)}"
)
