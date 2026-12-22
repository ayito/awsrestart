# Lista con tipos mezclados:
myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

# Imprimir el tipo de datos de cada elemento
print(f"Lista con tipos mezclados: {myMixedTypeList}")
for item in myMixedTypeList:
    # print("{} is of the data type {}".format(item,type(item)))
    print(f"{item} is of the data type {type(item)}")
