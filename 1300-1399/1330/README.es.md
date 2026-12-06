# 1330. Sumas de intervalos con prefijos

[Timus 1330](https://acm.timus.ru/problem.aspx?space=1&num=1330) · dificultad 95 · prefix_sums

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N ≤ 10 000 sensores dan lecturas enteras de −10 000 a 10 000. Hay que
responder hasta 100 000 preguntas: la suma de las lecturas de los
sensores i a j, con i ≤ j.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Entero N, 1 ≤ N ≤ 10000; después N lecturas enteras, una por línea,
entre −10000 y 10000 inclusive. Luego entero Q, 0 ≤ Q ≤ 100000,
seguido por Q pares enteros con 1 ≤ i ≤ j ≤ N.

## Salida

Una suma por línea.

## Evaluación

Comparación de tokens (`judging: tokens` en `tests/tests.json`):
exactamente Q sumas enteras en orden de consulta. Se imprime una por
línea; el espacio externo o entre tokens es irrelevante. Con Q=0
no hay tokens de respuesta.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
7
-2
5
0
9
-4
4
1 6
2 5
4 4
5 6
```

Salida:

```
15
12
0
5
```

## Solución

Se guarda before[i], la suma de las primeras i lecturas, con
before[0] = 0. La suma de i a j es before[j] − before[i − 1], una resta
por pregunta. `O(N + Q)`.

Detalles a tener en cuenta:

- las sumas están entre −10⁸ y 10⁸, lo que cabe en un entero de 32
  bits;
- puede no haber ninguna pregunta (prueba 03);
- con 100 000 preguntas, la entrada y la salida se leen y escriben en
  bloques grandes para no pasar de 0,5 segundos.

## Soluciones optimizadas

Python optimizado conserva prefijos y responde [i,j] con before[j]-before[i-1]. Analiza bloques de 65536 bytes mediante split/map y lleva números parciales entre bloques, en lugar de leer y dividir toda la entrada como la base. Guarda prefijos en una lista y escribe lotes de hasta 4096 respuestas sin retener todas las consultas ni toda la salida. Tiempo O(N+Q); estado O(N) más lotes acotados de E/S.

En el espacio del Python optimizado, B es el bloque fijo de entrada de 65536 bytes y S el lote fijo de 4096 respuestas. Ninguno crece con las consultas. Se usan los [criterios compartidos](../../RATING_CRITERIA.md) y las mediciones de código exacto en las tablas.

Las soluciones optimizadas en C++ y Java guardan las sumas de prefijos
como enteros de 32 bits, suficientes para sumas entre −10⁸ y 10⁸. C++
analiza los números y escribe las respuestas a mano mediante búferes de
4 KB y guarda las sumas en un arreglo estático.

La solución optimizada en Java lee la entrada en bloques de 4 KB y la analiza a mano en lugar de usar `StreamTokenizer`, y escribe las respuestas en un búfer de bytes de 4 KB en lugar de construir cadenas.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Rust. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

## Notas por lenguaje

- La solución sencilla en Java lee con `StreamTokenizer`, que admite las
  lecturas negativas, y reúne las respuestas en una sola cadena.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1330_prefix_sums.cpp](1330_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N + Q) | AC | 0.125 s | 2784 KB | 11284999 |
| [1330_prefix_sums.go](1330_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N + Q) | AC | 0.046 s | 2828 KB | 11285000 |
| [1330_prefix_sums.java](1330_prefix_sums.java) | Java 1.8 | prefix_sums | O(N + Q) | AC | 0.156 s | 7324 KB | 11303461 |
| [1330_prefix_sums.py](1330_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N + Q) | AC | 0.156 s | 27756 KB | 11338255 |
| [1330_prefix_sums.rs](1330_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N + Q) | AC | 0.046 s | 3736 KB | 11285004 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1330_prefix_sums_optimized.cpp](1330_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N + Q) | AC | 0.015 s | 132 KB | 11303598 |
| [1330_prefix_sums_optimized.java](1330_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N + Q) | AC | 0.125 s | 452 KB | 11303742 |
| [1330_prefix_sums_optimized.py](1330_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N+Q) time; O(N+B+S) space | AC | 0.156 s | 2648 KB | 11326660 |
| [1330_prefix_sums_optimized.rs](1330_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(N + Q) | AC | 0.015 s | 3676 KB | 11328541 |
