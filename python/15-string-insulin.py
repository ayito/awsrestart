prepro_insulin = (
    "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktr"
    "reaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
)

count = len(prepro_insulin)

# print(prepro_insulin)
print(f"Longitud de {prepro_insulin} es {count} caracteres")

# Store the remaining sequence elements of human insulin in variables:
ls_insulin = "malwmrllpllallalwgpdpaaa"
b_insulin = "fvnqhlcgshlvealylvcgergffytpkt"
a_insulin = "giveqcctsicslyqlenycn"
c_insulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"

insulin = b_insulin + a_insulin

# Printing "the sequence of human insulin" to console using successive print() commands:

# print("The sequence of human insulin, chain a: " + a_insulin)
print(f"The sequence of human insulin, chain a: {a_insulin}")

numero = 5
print(f"The sequence of human insulin, chain a: {numero}")
print("The sequence of human insulin, chain a: " + str(numero))
# ERROR: cannot concatenate print(string + int)
# print("The sequence of human insulin, chain a: " + numero)
