# 1542. Autocompletado

[Timus 1542](https://acm.timus.ru/problem.aspx?space=1&num=1542) · dificultad 624 · sorting

Problema original de Den Raskovalov, del XI Campeonato Universitario por Equipos de Programación de los Urales, Ekaterimburgo, 21 de abril de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un diccionario contiene N palabras distintas (N ≤ 10⁵, de hasta 15
letras minúsculas) con sus frecuencias (hasta 10⁶). Para cada uno de
M ≤ 15000 prefijos tecleados hay que listar como mucho diez palabras que
empiecen por él, primero las más frecuentes y, a igual frecuencia, por
orden alfabético.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Primero 1 ≤ N ≤ 100000. Cada una de las siguientes N líneas contiene una palabra distinta, no vacía, de letras latinas minúsculas y longitud máxima 15, y su frecuencia entera entre 1 y 1000000. Sigue 1 ≤ M ≤ 15000 y M prefijos no vacíos de letras latinas minúsculas, de longitud máxima 15, uno por línea. Las consultas pueden repetirse.

## Salida

Para cada prefijo, sus sugerencias, una por línea; las listas de
prefijos consecutivos se separan con una línea vacía.

## Evaluación

Las pruebas comparan todo el texto quitando solo blancos finales. Mantenga el orden y una línea vacía entre bloques consecutivos, incluso para un bloque vacío antes de otro no vacío. Solo se ignoran blancos al final total; líneas vacías iniciales o internas y palabras extra son significativas.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
maple 12
mango 12
marble 4
mask 7
meadow 3
melon 7
mint 2
zinnia 12
6
m
ma
mel
zz
ma
z
```

Salida:

```
mango
maple
mask
melon
marble
meadow
mint

mango
maple
mask
marble

melon


mango
maple
mask
marble

zinnia
```

## Solución

Se ordenan las palabras una vez por frecuencia decreciente y luego
alfabéticamente. Cada consulta distinta va a una tabla hash con una
lista vacía. Después se recorren las palabras ordenadas: para cada uno
de los a lo sumo 15 prefijos de una palabra que sea una consulta, se
añade la palabra a su lista si aún no tiene diez. Como las palabras
llegan en el orden pedido, cada lista termina siendo exactamente la
respuesta. El tiempo total es `O(I + N log N + 15N + M + Z)`; las consultas
repetidas reutilizan la misma lista.

Detalles a tener en cuenta:

- un prefijo sin palabras ocupa igualmente su sitio en la salida: un
  bloque vacío, también al principio o al final (prueba 02);
- las frecuencias iguales van por orden alfabético, así que a va antes
  que ab (prueba 03);
- una consulta puede coincidir con una palabra entera o ser más larga
  que todas (prueba 05).

La cota de las tablas hash es esperada, no una garantía determinista del peor caso. Sean U ≤ M las consultas distintas, I los bytes de entrada y Z los emitidos; las longitudes están acotadas por 15. El tiempo esperado total es O(I + N log N + 15N + M + Z), incluida la salida. Diccionario, consultas y hasta diez referencias o palabras cortas por consulta distinta ocupan O(15N + 15M + 150U). Añada O(I) si se retiene toda la entrada y O(Z) si se acumula toda la salida. Emitir en flujo evita ese búfer O(Z); las consultas repetidas aún generan bloques repetidos.

## Soluciones optimizadas

Python guarda la frecuencia invertida en tres bytes de mayor a menor peso antes de cada palabra. Ordena esas cadenas de bytes sin tuplas y comprueba solo las longitudes de prefijo que aparecen en las consultas. El envío 11317220 tardó 0,562 s y usó 17632 KB frente a 0,656 s y 33184 KB en la base.

Rust empaqueta la frecuencia y las letras en una clave de ordenación de 128 bits, examina solo las longitudes de prefijo consultadas y guarda las sugerencias como bytes. El envío 11317222 tardó 0,062 s y usó 9652 KB frente a 0,109 s y 15020 KB en la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321809 · Go 1.14 x64 №11321811 · Java 1.8 №11321814 · Python 3.12 x64 №11322065 · Rust 1.75 x64 №11322067.

C++ guarda las palabras en registros de tamaño fijo, consulta solo las longitudes pedidas mediante vistas de cadena y escribe las sugerencias directamente. G++ 13.2 x64, envío 11322388. Tiempo 0,171 → 0,093 s, memoria 11168 → 4104 KB.

Go guarda las palabras en registros de tamaño fijo, consulta solo las longitudes pedidas mediante vistas de cadena y escribe las sugerencias directamente. Go 1.14 x64, envío 11322389. Tiempo 0,187 → 0,109 s, memoria 11308 → 10108 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1542_sorting_optimized.java` conserva el algoritmo y la ordenación de índices Integer. El sencillo usa StreamTokenizer sobre BufferedReader, no Scanner. El distinto usa un búfer de entrada de 4096 bytes y BufferedWriter para palabras y separadores, sin acumular toda la salida en StringBuilder. No hay salida numérica. Sus 0.531 s / 23760 KB registrados reducen memoria pero aumentan tiempo frente a 0.484 s / 36648 KB del sencillo; ambos pares siguen iguales.

Accepted #11328642 (Java 1.8): **0.531 s / 23760 KB**. Comparación archivada: `1542_sorting.java` (Java 1.8) — 0.484 s / 36648 KB (#11321814).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Todos ordenan una vez por frecuencia y alfabeto en empates, y construyen listas de diez solo para prefijos consultados. Python y Rust distintos compactan claves; C++ y Go usan registros fijos y solo longitudes solicitadas. Java mantiene índices y mapas hash con el cambio de I/O anterior. Cada familia tiene cobertura exacta Accepted que cumple; los docentes separados se conservan aunque sus métricas no cumplan el objetivo rápido. La regla de clasificación no garantiza el peor tiempo de tablas hash.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1542_sorting.cpp](1542_sorting.cpp) | G++ 13.2 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.171 s | 11168 KB | 11321809 |
| [1542_sorting.go](1542_sorting.go) | Go 1.14 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.187 s | 11308 KB | 11321811 |
| [1542_sorting.java](1542_sorting.java) | Java 1.8 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.484 s | 36648 KB | 11321814 |
| [1542_sorting.py](1542_sorting.py) | Python 3.12 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.656 s | 33184 KB | 11322065 |
| [1542_sorting.rs](1542_sorting.rs) | Rust 1.75 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.109 s | 15020 KB | 11322067 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1542_sorting_optimized.py](1542_sorting_optimized.py) | Python 3.12 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.562 s | 17632 KB | 11317220 |
| [1542_sorting_optimized.rs](1542_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.062 s | 9652 KB | 11317222 |
| [1542_sorting_optimized.cpp](1542_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.093 s | 4104 KB | 11322388 |
| [1542_sorting_optimized.go](1542_sorting_optimized.go) | Go 1.14 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.109 s | 10108 KB | 11322389 |
| [1542_sorting_optimized.java](1542_sorting_optimized.java) | Java 1.8 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.531 s | 23760 KB | 11328642 |
