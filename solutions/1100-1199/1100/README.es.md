# 1100. Una tabla de resultados ordenada como lo haría el método de la burbuja

[Timus 1100](https://acm.timus.ru/problem.aspx?space=1&num=1100) · dificultad 44 · sorting

Problema original de Pavel Atnashev, del Tetrahedron Team Contest, mayo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan `N` equipos (`1 < N ≤ 150 000`) como pares de un identificador
único (`1 ≤ ID ≤ 10^7`) y un número de problemas resueltos `M`
(`0 ≤ M ≤ 100`). El programa antiguo los ordenaba con el método de la
burbuja, intercambiando vecinos mientras `A[i] < A[i+1]` por `M`. Imprime
la misma tabla, pero rápido.

Límite de tiempo: 1 segundo. Límite de memoria: 16 MB.

## Entrada

`N` y luego `N` líneas con `ID` y `M`.

## Salida

`N` líneas con `ID` y `M` en el orden que da el método de la burbuja.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
42 3
17 5
91 3
8 0
66 5
23 1
54 3
```

Salida:

```
17 5
66 5
42 3
91 3
54 3
23 1
8 0
```

## Solución

El método de la burbuja solo intercambia vecinos con distinta
puntuación, así que dos equipos con igual `M` nunca se adelantan: el
resultado es una ordenación estable por `M` de mayor a menor. Como `M`
solo toma 101 valores, una ordenación por conteo lo hace en una pasada:
cada equipo va al cubo de su puntuación en el orden de entrada, y luego
se imprimen los cubos de 100 a 0. `O(N)`.

Cubetas estables/colocación por prefijos guardan O(N+101) IDs, notas
y conteos. Java puede retener entrada y arreglo reordenado, aún O(N)
palabras. Texto completo de entrada y salida acumulada añaden O(I+P)
bytes cuando se conservan, sobre todo en Rust simple. Escritores
optimizados usan búfer fijo sin toda la salida. Los IDs Python usan
O(N) y su lote de salida es acotado.

Detalles a tener en cuenta:

- una ordenación no estable mezcla los equipos con igual puntuación, y
  la respuesta cambia;
- el límite de memoria es de 16 MB, así que los equipos se guardan de
  forma compacta y, en Python, la entrada se lee línea a línea y la salida
  se escribe por partes;
- 150 000 líneas de salida necesitan escritura con búfer.

Las respuestas se comprobaron con el propio método de la burbuja para
hasta 300 equipos y con una ordenación estable de biblioteca para tablas
mayores.

## Soluciones optimizadas

C++, Java y Rust optimizados analizan y formatean números directamente mediante búferes fijos de 8 KB, sustituyendo scanf/printf, StreamTokenizer/PrintWriter o el análisis de String y writeln!. Esto limita el almacenamiento de entrada/salida sin atribuir el tiempo total a una sola fase. El conteo y el orden estable no cambian. Java guarda las puntuaciones como bytes porque no superan 100; los arreglos de equipos y cubetas se contabilizan aparte de los búferes de E/S acotados.

## Notas por lenguaje

- Go lee las palabras con `bufio.Scanner` en lugar de `fmt.Scan`: la
  entrada tiene hasta 150 000 equipos, o 150 001 líneas con la cabecera.
- Python guarda los identificadores en cubos `array("i")`, de cuatro
  bytes cada uno.
- Java hace una ordenación estable por conteo con sumas de prefijos sobre
  las puntuaciones en lugar de listas.

Comparaciones actuales de pares con el mínimo de tiempo compartido: C++: menores tiempo y memoria registrados; Java: menores tiempo y memoria registrados; Rust: menores tiempo y memoria registrados. Son observaciones del proceso completo, distintas de las cotas asintóticas anteriores; no demuestran aceleraciones causales ni generales reproducibles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1100_sorting.cpp](1100_sorting.cpp) | G++ 13.2 x64 | sorting | O(N) | AC | 0.265 s | 1404 KB | 11279152 |
| [1100_sorting.go](1100_sorting.go) | Go 1.14 x64 | sorting | O(N) | AC | 0.062 s | 6852 KB | 11303071 |
| [1100_sorting.java](1100_sorting.java) | Java 1.8 | sorting | O(N) | AC | 0.218 s | 6844 KB | 11279155 |
| [1100_sorting.py](1100_sorting.py) | Python 3.12 x64 | sorting | O(N) | AC | 0.234 s | 3308 KB | 11279154 |
| [1100_sorting.rs](1100_sorting.rs) | Rust 1.75 x64 | sorting | O(N) | AC | 0.062 s | 6528 KB | 11279156 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1100_sorting_optimized.cpp](1100_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(N) | AC | 0.031 s | 1376 KB | 11340820 |
| [1100_sorting_optimized.java](1100_sorting_optimized.java) | Java 1.8 | sorting | O(N) | AC | 0.109 s | 1772 KB | 11340824 |
| [1100_sorting_optimized.rs](1100_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(N) | AC | 0.046 s | 1716 KB | 11337911 |
