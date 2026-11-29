# Trayecto 2026 · Python

Ruta de aprendizaje de Python orientada a backend y AI.

## Semana 1 — Fundamentos y sistema de archivos

**Proyecto:** Escáner de librería de archivos.

Recorre una carpeta y todas sus subcarpetas, agrupa los archivos por
extensión y reporta cuántos hay de cada tipo y cuánto pesan. Incluye
selector gráfico de carpeta y ordenamiento configurable.

### Cómo correrlo

python semana_01/proyecto_final_semanal.py

### Lo que aprendí
- `pathlib` para recorrer el sistema de archivos (`iterdir`, `rglob`, `suffix`, `stat`)
- Diccionarios anidados para acumular varios datos por categoría
- `sorted()` con `key` para ordenar por un campo dinámico
- Manejo de errores con `try/except` y sus límites: `rglob()` salta
  carpetas sin permisos en silencio, sin lanzar excepción
- Validado contra Windows sobre 421,846 archivos: coincidencia exacta

## Hito 0 - Programa para detectar archivos duplicados

**Archivos:** El proyecto contiene los siguientes archivos:

### Archivos del programa:
- detector_duplicados.py: Modulo principal del programa.
- hash_archivo.py: Modulo para calcular el hash de un archivo.

### Ejercicios previos:
- leer_binario.py: Ejercicio para leer archivos en código binario.
- leer_bloques.py: Ejercicio para leer un archivo en código binario en bloques de un tamaño establecido.

**Qué hace:** Detecta archivos duplicados por contenido en un directorio dado y sus subcarpetas, sin importar su nombre y donde se encuentre.

**Cómo ejecutarlo:** Abrir el archivo detector_duplicados.py y ejecutarlo. 

**Cómo funciona:** Primero, genera un diccionario con los archivos agrupados por tamaño, esto con el propósito de optimizar recursos y calcular el hash de aquellos archivos que comparten tamaño y no  de todos los que se encuentran en el directorio. Un hash es un texto de longitud fija que se calcula a partir del contenido de un archivo, a manera de clave única y que nos servirá para compararlo y así detectar duplicados con facilidad. Posteriormente, calcula los hashes, agrupa los datos de los archivos que tienen el mismo hash en otro diccionario (detección de duplicados) y los muestra en pantalla. Por último, imprime un informe de diversos datos referentes a los archivos (totales, duplicados, vacíos, etc.).

**Resultado de una prueba real:** El archivo detectó lo siguiente en un directorio dado:
- Total de archivos únicos: 2547
- Total duplicados: 457
- Total de grupos de archivos duplicados: 430
- Total de archivos en carpeta: 3008
- Archivos vacíos: 4
- Hashes calculados: 1040
- Total de espacio duplicados: 851.27 MB
- Total de espacio recuperable: 447.6 MB

**Limitaciones:** El detector solo encuentra copias idénticas que compartan el mismo tamaño y hash. No detecta archivos que podrían considerarse idénticos por otros criterios.

**Mejoras futuras:** El detector podría ser mejorado para detectar archivos con el mismo contenido visible o audible pero de bytes distintos. De igual forma, que detecte archivos dañados o corruptos.

**Lo que aprendí:** Algunos temas que aprendí durante la realización del programa:
  - Lectura de archivos: open() con modo "rb": lectura binaria, with para abrir y cerrar el archivo automáticamente, .read() y .read(cantidad), El tipo de dato bytes, Lectura por bloques para no cargar archivos grandes en memoria, La señal de fin de archivo: un bloque vacío

- Hashes: Qué es un hash y sus propiedades, hashlib.sha256(), .update() y .hexdigest(), Verificación del resultado contra certutil de Windows.

- Diseño y buenas prácticas: Filtrar por tamaño antes de calcular hashes, para evitar trabajo innecesario, Leer, revisar y después procesar, en ese orden, Acumular en la unidad exacta y redondear solo al mostrar, Tratar aparte los casos especiales, como los archivos vacíos, Nombres de variables que describen su contenido, Probar con casos preparados, como las copias, y después con datos reales, Verificar un resultado contra una fuente independiente