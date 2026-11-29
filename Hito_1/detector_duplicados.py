from pathlib import Path
from hash_archivo import calcular_hash
from collections import defaultdict

carpeta = Path.home() / "Downloads"
archivos_por_tamano = defaultdict(list)
archivos_por_hash = defaultdict(list)
contador = 0
contador_hashes = 0
contador_duplicados = 0
contador_grupos = 0
contador_vacios = 0
espacio_total = 0
espacio_a_liberar = 0
lista_vacios = []
lista_no_legibles = []
linea_separador = "_" * 100

# 1. Agrupar por tamaño
for elemento in carpeta.rglob("*"):
    if elemento.is_file():
        contador += 1
        try:
            tamano = elemento.stat().st_size
            if tamano > 0:
                archivos_por_tamano[tamano].append(elemento)
            else:
                contador_vacios += 1
                lista_vacios.append(elemento)
        except OSError as error:
            print("Error: No se pudo calcular el tamaño de un archivo:")
            print(error)
            lista_no_legibles.append(elemento)

# 2. Calcular hash de archivos que comparten tamaño
for tamano, lista in archivos_por_tamano.items():
    if len(lista) > 1:
        for archivo in lista:
            try:
                hash_calculado = calcular_hash(archivo)
                archivos_por_hash[hash_calculado].append(archivo)
                contador_hashes += 1
            except OSError as error:
                print("Error: No se pudo calcular el hash de un archivo:")
                print(error)
                lista_no_legibles.append(archivo)

# 3. Reportar los grupos de archivos duplicados
for hash_cancion, lista in archivos_por_hash.items():
    if len(lista) > 1:
        elementos_lista = len(lista)
        print(f"Hash:\n{hash_cancion}")
        print("Archivos en carpeta:")
        for cancion in lista:
            print(cancion)
        print(f"Numero de veces que aparece:\n{elementos_lista}")
        peso = lista[0].stat().st_size
        print(f"Tamaño de cada archivo: {round(peso / 1024 / 1024, 2)} MB")
        print(linea_separador)
        print(linea_separador)
        contador_duplicados += len(lista) -1
        contador_grupos += 1
        espacio_total += peso * elementos_lista
        espacio_a_liberar += peso * (elementos_lista - 1)

if contador_duplicados > 0:
    print(f"Total de archivos únicos: {contador - contador_duplicados - contador_vacios - len(lista_no_legibles)}")
    print(linea_separador)
    print(f"Total duplicados: {contador_duplicados}")
    print(linea_separador)
    print(f"Total de grupos de archivos duplicados: {contador_grupos}")
    print(linea_separador)

else:
    print(linea_separador)
    print(linea_separador)
    print("No se encontraron duplicados")
    print(f"Total de grupos de archivos duplicados: {contador_grupos}")

print(f"Total de archivos en carpeta: {contador}")
print(linea_separador)
print(f"Archivos vacíos: {contador_vacios}")
for archivo in lista_vacios:
    print(archivo)
print(linea_separador)
print(f"Archivos no legibles: {len(lista_no_legibles)}")
for archivo in lista_no_legibles:
    print(archivo)
print(linea_separador)
print(f"Hashes calculados: {contador_hashes}")
print(linea_separador)
print(f"Total de espacio duplicados: {round(espacio_total / 1024 / 1024, 2)} MB")
print(linea_separador)
print(f"Total de espacio recuperable: {round(espacio_a_liberar / 1024 / 1024, 2)} MB")