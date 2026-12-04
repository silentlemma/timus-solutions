# 1409. Recuentos con un elemento común

[Timus 1409](https://acm.timus.ru/problem.aspx?space=1&num=1409) · dificultad 15 · math

Problema original de Den Raskovalov, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una fila contiene entre 1 y 10 elementos. Dos participantes la procesan desde
extremos opuestos: cada elemento cuenta para uno solo, salvo un elemento común
que ambos cuentan. Dados sus recuentos, halla cuántos elementos no procesó el
primer participante y después cuántos no procesó el segundo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea contiene dos enteros positivos H y L, los recuentos primero y segundo.
Se garantiza 1 ≤ H + L − 1 ≤ 10.

## Salida

Dos enteros: elementos no procesados por el primer participante y después por el segundo.

## Comprobación

Se comparan exactamente dos tokens en orden, ignorando separadores blancos:
L − 1 y después H − 1. Otros tokens o tokens extra se rechazan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 6
```

Salida:

```
5 2
```

## Solución

El elemento común está contado dos veces, así que la longitud es H + L − 1.
Al restar H quedan L − 1 elementos no procesados por el primero; al restar L,
quedan H − 1 para el segundo. Tiempo y estado aritméticos: `O(1)`.

La salida invierte el orden de los recuentos (prueba 03). Si solo existe el
elemento común, ambas respuestas son cero (prueba 02).

## Soluciones optimizadas

C++ sustituye iostream por scanf/printf. Java analiza los dos enteros byte a byte desde `System.in` en lugar de `Scanner`.

Go optimizado lee ambos valores con un búfer de 64 bytes y añade los resultados directamente a bytes de salida reutilizables, sin fmt.

Ambas versiones de Python realizan las mismas dos restas y usan input()/print(). La variante independiente se ejecuta a nivel de módulo en vez de main() y se mide con PyPy; la sencilla usa CPython. Esto no cambia el algoritmo matemático ni su complejidad asintótica.

## Notas por lenguaje

Trabajo y estado aritméticos O(1). Go optimizado usa un lector de 64 bytes y salida en bytes sin fmt; Java analiza bytes directamente en vez de Scanner. Lectores de líneas/flujos completos pueden guardar además I bytes de entrada, especialmente Python/Rust, sin cambiar la cota aritmética constante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1409_math.cpp](1409_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 400 KB | 11286064 |
| [1409_math.go](1409_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1080 KB | 11286066 |
| [1409_math.java](1409_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1560 KB | 11286070 |
| [1409_math.py](1409_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.046 s | 360 KB | 11286068 |
| [1409_math.rs](1409_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11286072 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1409_math_optimized.cpp](1409_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11303605 |
| [1409_math_optimized.java](1409_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 336 KB | 11303746 |
| [1409_math_optimized.go](1409_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 912 KB | 11303745 |
| [1409_math_optimized.py](1409_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.093 s | 248 KB | 11324298 |

\* Accepted; las versiones marcadas aún no cumplen el objetivo de rendimiento de [RATING_CRITERIA.md](../../RATING_CRITERIA.md) y pueden optimizarse más.
