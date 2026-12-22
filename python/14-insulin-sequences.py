# 1. Leer la secuencia limpia de 110 caracteres
with open("preproinsulin-seq-clean.txt", "r") as file:
    seq = file.read().strip()

# Confirmar que el archivo base cumple con los 110 caracteres y está en minúsculas
assert len(seq) == 110 and seq.islower(), (
    "Error: el archivo base debe tener 110 letras minúsculas"
)

# 2. Definir los archivos y sus rangos (en Python el índice empieza en 0 y el final es exclusivo)
chains = {
    "lsinsulin-seq-clean.txt": (seq[0:24], 24),  # Aminoácidos 1–24
    "binsulin-seq-clean.txt": (seq[24:54], 30),  # Aminoácidos 25–54
    "cinsulin-seq-clean.txt": (seq[54:89], 35),  # Aminoácidos 55–89
    "ainsulin-seq-clean.txt": (seq[89:110], 21),  # Aminoácidos 90–110
}

# 3. Guardar cada secuencia en su archivo y verificar su longitud
for filename, (subseq, expected_len) in chains.items():
    with open(filename, "w") as out_file:
        out_file.write(subseq)

    assert len(subseq) == expected_len, (
        f"Error en {filename}: se esperaban {expected_len}, hay {len(subseq)}"
    )
    print(f"{filename}: {subseq} ({len(subseq)} caracteres) -> OK")
