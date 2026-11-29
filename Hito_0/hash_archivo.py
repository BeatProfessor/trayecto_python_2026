import hashlib
from pathlib import Path


def calcular_hash(ruta_archivo):
    ruta = Path(ruta_archivo)
    hash_archivo = hashlib.sha256()
    with open(ruta, "rb") as archivo:
        while True:
            pedazo = archivo.read(1024 * 1024)
            if len(pedazo) == 0:
                break
            hash_archivo.update(pedazo)
    return hash_archivo.hexdigest()

if __name__ == "__main__":

    hash_original = calcular_hash(
        "E:/BP_COLLECTION/MUSIC/VARIAS 312224/NUEVAS PA AGREGAR RKBX/Fuerza Regida - Suzuki (Intro - Dirty).mp3")
    hash_copia_uno = calcular_hash(
        "E:/BP_COLLECTION/MUSIC/VARIAS 312224/NUEVAS PA AGREGAR RKBX/Fuerza Regida - Suzuki (Intro - Dirty) - Copy.mp3")
    hash_otra_cancion = calcular_hash(
        "E:/BP_COLLECTION/MUSIC/VARIAS 312224/NUEVAS PA AGREGAR RKBX/50 Cent - Just a Lil Bit - DJ Bizzon Club Edit (Dirty).mp3")

    print(hash_original)
    print(hash_copia_uno)
    print(hash_otra_cancion)

    if hash_original == hash_copia_uno:
        print("Original y Copia uno son iguales")
    else:
        print("Original y Copia uno son diferentes")


    if hash_original == hash_otra_cancion:
        print("Original y Copia son iguales")
    else:
        print("Original y la otra cancion son diferentes")