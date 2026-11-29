from pathlib import Path

ruta = Path("E:/BP_COLLECTION/MUSIC/VARIAS 312224/NUEVAS PA AGREGAR RKBX/Fuerza Regida - Suzuki (Intro - Dirty).mp3")

with open(ruta, "rb") as archivo:
    inicio = archivo.read()

print(len(inicio))
print(ruta.stat().st_size)
print(round(ruta.stat().st_size / 1024 / 1024, 3))
