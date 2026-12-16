# 1002. Escribir un número con la menor cantidad de palabras

[Timus 1002](https://acm.timus.ru/problem.aspx?space=1&num=1002) · dificultad 225 · dp, hashing, strings

Problema original de la Olimpiada Centroeuropea de Informática 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada letra latina minúscula representa una cifra según la tabla. Para una cadena de hasta 100 cifras y un diccionario de hasta 50000 palabras de 1–50 letras, concatena palabras reutilizables que formen la cadena con el mínimo número de palabras. Hay varios casos y como máximo 300 KB de entrada total. Conserva los ceros iniciales. Tiempo: 2 segundos. Memoria: 64 MB.

| Dígito | Letras |
|---|---|
| 0 | o q z |
| 1 | i j |
| 2 | a b c |
| 3 | d e f |
| 4 | g h |
| 5 | k l |
| 6 | m n |
| 7 | p r s |
| 8 | t u v |
| 9 | w x y |

## Entrada

La primera línea de cada caso contiene el número de teléfono como una cadena de cifras. La segunda indica el número de palabras del diccionario. A continuación se da una palabra por línea. Una línea que contiene solo `-1` marca el fin de la entrada.

## Salida

Para cada caso, una secuencia mínima separada por espacios simples, o exactamente `No solution.` si no existe.

## Evaluación

El comprobador compara cada línea con la referencia del caso. Si no hay solución exige el mismo mensaje. En otro caso las palabras deben pertenecer al diccionario, codificar exactamente el número y coincidir en cantidad con la referencia. Se admiten empates y la optimalidad depende de la referencia. Se rechazan las líneas adicionales no vacías.

Tras quitar los espacios en blanco de los extremos de cada línea, el verificador exige un único espacio ASCII entre palabras contiguas. La tabla de dígitos de las soluciones recoge el teclado del enunciado en orden alfabético de la a a la z.

## Ejemplos

### Ejemplo 1

Entrada:

```
8733
3
use
e
tree
12
2
ab
cd
-1
```

Salida:

```
tree
No solution.
```

### Ejemplo 2

Entrada:

```
22
4
ac
ba
b
c
-1
```

Salida:

```
ac
```

## Solución

Sea `best[i]` el mínimo de palabras que forman las primeras `i` cifras;
al inicio solo `best[0] = 0` es alcanzable. Desde cada posición alcanzable,
cualquier codificación de palabra que coincida con la subcadena siguiente
crea una arista de coste uno hasta su final. Las posiciones crecen:
recorrer prefijos calcula caminos mínimos en este DAG. Guardar la última
palabra permite reconstruir hacia atrás. Cualquier óptimo empatado sirve.

Las versiones sencillas guardan un mapa hash de codificación a una palabra
representativa; para codificaciones iguales basta cualquier representante.
Se consultan subcadenas de longitudes 1 a `W = 50`. Con longitud del número
`P` y total de letras del diccionario `T`, el tiempo esperado es
`O(T + P W²)` contando construcción y hashing de subcadenas. El espacio
auxiliar por caso es `O(T + P)` para palabras, claves y arreglos de DP y
reconstrucción. Python y Rust también conservan toda la entrada y la salida
acumulada: esos búferes añaden `O(I + O)`, donde `I` y `O` son las longitudes
totales de entrada y salida. Las cinco fuentes Accepted se conservan intactas.

## Soluciones optimizadas

C++, Go, Java y Python construyen antes de leer el diccionario un trie con todas las subcadenas del número de longitud hasta W. Tiene a lo sumo 1 + P·W nodos. Se recorren los dígitos de cada palabra y se guarda un representante en el nodo final solo si existe el camino. Toda palabra utilizable codifica una subcadena del número. Recorrer el trie desde cada prefijo alcanzable da así las mismas transiciones que el método hash. Con alfabeto fijo cuesta O(T + P·W) tiempo por caso y O(P·W + R) espacio de trabajo para R bytes de palabras retenidas, aparte de la E/S. Rust también presenta este algoritmo como segunda solución básica.

## Notas por lenguaje

El trie usó menos memoria que la tabla hash en los cinco lenguajes. En C++, Go, Java y Python los tiempos coincidieron con los de sus respectivas versiones básicas. C++ reutiliza un conjunto acotado de nodos y limpia los usados entre casos. Java acumula las líneas de salida. El trie de Rust procesa el diccionario en flujo y ahorra memoria a costa de tiempo. Se conserva como segundo algoritmo básico junto con la solución hash más rápida.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1002_dp_hashing.cpp](1002_dp_hashing.cpp) | G++ 13.2 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 2756 KB | 11341906 |
| [1002_dp_hashing.go](1002_dp_hashing.go) | Go 1.14 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 3008 KB | 11341911 |
| [1002_dp_hashing.java](1002_dp_hashing.java) | Java 1.8 | dp, hashing | O(T + P W^2) expected | AC | 0.109 s | 6992 KB | 11341913 |
| [1002_dp_hashing.py](1002_dp_hashing.py) | Python 3.12 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.078 s | 5780 KB | 11341914 |
| [1002_dp_hashing.rs](1002_dp_hashing.rs) | Rust 1.75 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 2528 KB | 11341915 |
| [1002_dp_strings.rs](1002_dp_strings.rs) | Rust 1.75 x64 | dp, strings | O(T + P W) | AC | 0.046 s | 596 KB | 11341916 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1002_dp_strings_optimized.cpp](1002_dp_strings_optimized.cpp) | G++ 13.2 x64 | dp, strings | O(T + P W) | AC | 0.015 s | 476 KB | 11341917 |
| [1002_dp_strings_optimized.go](1002_dp_strings_optimized.go) | Go 1.14 x64 | dp, strings | O(T + P W) | AC | 0.015 s | 1300 KB | 11341918 |
| [1002_dp_strings_optimized.java](1002_dp_strings_optimized.java) | Java 1.8 | dp, strings | O(T + P W) | AC | 0.109 s | 748 KB | 11341919 |
| [1002_dp_strings_optimized.py](1002_dp_strings_optimized.py) | Python 3.12 x64 | dp, strings | O(T + P W) | AC | 0.078 s | 836 KB | 11341923 |
