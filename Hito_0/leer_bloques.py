from pathlib import Path

ruta = Path("E:/BP_COLLECTION/MUSIC/VARIAS 312224/NUEVAS PA AGREGAR RKBX/Fuerza Regida - Suzuki (Intro - Dirty).mp3")
bytes_totales = 0
bloques = 0
with open(ruta, "rb") as archivo:
    while True:
        pedazo  = archivo.read(1024 * 1024)
        if len(pedazo) == 0:
            break
        bytes_totales += len(pedazo)
        bloques += 1
        print(f"Bytes leídos: {bytes_totales}")
        print(f"Bloques leídos: {bloques}")

print("---------------------------------------------------------")
print("---------------------------------------------------------")
print(f"Bytes totales: {bytes_totales}")
print(f"Bloques totales {bloques}")
