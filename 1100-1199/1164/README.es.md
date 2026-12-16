# 1164. ¿Qué letras quedan tras encontrar todas las palabras de una sopa de letras?

[Timus 1164](https://acm.timus.ru/problem.aspx?space=1&num=1164) · dificultad 207 · strings

Problema original de Alex Selivanov, de la subregión norte del concurso regional ACM ICPC del noreste de Europa 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cuadrícula de `N×M` letras mayúsculas (`2 ≤ N, M ≤ 10`) esconde
`P ≤ 100` palabras. Cada palabra ocupa un camino de casillas vecinas por
un lado, y ninguna casilla pertenece a dos palabras ni dos veces a la
misma. Siempre existe una colocación válida. Hay que imprimir, en orden
alfabético, las letras de las casillas que no usa ninguna palabra.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N, M y P. Siguen N líneas de M letras mayúsculas del alfabeto inglés cada una. Cada una de las P líneas finales contiene una palabra en mayúsculas del mismo alfabeto.

## Salida

Las letras sobrantes, ordenadas, en una línea.

## Evaluación

El verificador local compara tokens separados por espacios en blanco. La respuesta no vacía es una sola cadena ordenada de mayúsculas. Si no quedan celdas, una línea vacía produce los cero tokens requeridos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3 2
CAT
BAA
DOG
CAT
DOG
```

Salida:

```
AAB
```

## Solución

No hace falta buscar caminos. Para cada letra `c`, sea `G[c]`
su número de celdas en la cuadrícula y `U[c]` sus apariciones en las
palabras. Cualquier colocación válida usa exactamente `U[c]` celdas
distintas con `c`: un camino no repite celdas y dos palabras no se
superponen. Por tanto, siempre quedan `G[c] − U[c]` copias, con
independencia de la geometría. La existencia garantizada de colocación
asegura diferencias no negativas.

Contamos las letras de la cuadrícula, restamos las palabras con sus
multiplicidades y emitimos cada letra de `A` a `Z` tantas veces como
quede. Así obtenemos exactamente el multiconjunto sobrante ordenado.
Las palabras repetidas consumen sus letras por separado. Si se usan
todas las celdas, imprimimos una línea vacía. La garantía implica además
longitud total `W ≤ N M ≤ 100`, y cada palabra tiene como máximo 100 letras.

Tiempo `O(N M + W + 26)`. Las bases nativas guardan 26 contadores;
la base Python legible usa `Counter`. Incluyendo entrada y salida
almacenadas, `O(N M + W)` acota el espacio de todas las versiones;
las versiones en flujo retienen menos entrada. Se conservan sin cambios
las cinco fuentes Accepted originales.

## Soluciones optimizadas

C++ lee cada fila o palabra en un búfer para 100 letras y un terminador. Java actualiza los contadores desde un búfer de bytes recargable. Rust lee caracteres mediante funciones de C. Go analiza toda la entrada en una sección de bytes, por lo que requiere O(I) espacio adicional para I bytes de entrada. Los mismos 26 contadores determinan la respuesta en todos los casos.

En la tabla, A = N M − W es el número de letras de la salida, sin contar el salto de línea. Java construye una cadena de longitud A. Rust escribe las letras restantes directamente a partir de los 26 contadores.

## Notas por lenguaje

Python emplea Counter para restar multiconjuntos. C++, Go y Rust usaron menos memoria a igual tiempo. Java redujo tanto el tiempo como la memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1164_strings.cpp](1164_strings.cpp) | G++ 13.2 x64 | strings | O(N M + W) | AC | 0.015 s | 380 KB | 11283052 |
| [1164_strings.go](1164_strings.go) | Go 1.14 x64 | strings | O(N M + W) | AC | 0.031 s | 1184 KB | 11283056 |
| [1164_strings.java](1164_strings.java) | Java 1.8 | strings | O(N M + W) | AC | 0.109 s | 1640 KB | 11283063 |
| [1164_strings.py](1164_strings.py) | Python 3.12 x64 | strings | O(N M + W) | AC | 0.078 s | 436 KB | 11283059 |
| [1164_strings.rs](1164_strings.rs) | Rust 1.75 x64 | strings | O(N M + W) | AC | 0.015 s | 220 KB | 11283064 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1164_strings_optimized.cpp](1164_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(N M + W) | AC | 0.015 s | 104 KB | 11308330 |
| [1164_strings_optimized.java](1164_strings_optimized.java) | Java 1.8 | strings | O(N M + W + A) time; O(A + 26) space + fixed buffer | AC | 0.093 s | 456 KB | 11327328 |
| [1164_strings_optimized.rs](1164_strings_optimized.rs) | Rust 1.75 x64 | strings | O(I+A) time; O(26) space | AC | 0.015 s | 60 KB | 11325544 |
| [1164_strings_optimized.go](1164_strings_optimized.go) | Go 1.14 x64 | strings | O(N M + W) | AC | 0.031 s | 972 KB | 11331014 |
