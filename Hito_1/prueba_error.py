from hash_archivo import calcular_hash

print("Inicio de la prueba")
try:
    hash_calculado = calcular_hash("C:/Users/uhias/Downloads/NUEVAS PA AGREGAR RKBX/Fuerza Regida - Suzuki (Clean).mp3")
    print(hash_calculado)
except FileNotFoundError as error:
    print("Error: Archivo no encontrado")
    print(error)

print("Fin de la prueba")