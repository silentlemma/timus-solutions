# 1264. Contar líneas de una función de frecuencias

[Timus 1264](https://acm.timus.ru/problem.aspx?space=1&num=1264) · dificultad 21 · math

Problema original de Den Raskovalov, de la Competición Abierta por Equipos de Programación para Escolares de la Región de Sverdlovsk, 11 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una función cuenta cuántas veces aparece cada valor de 0 a M en un
arreglo de N elementos, escrita con una línea `if` por cada elemento y
cada valor (0 ≤ N, M ≤ 40 000). Escribir una línea lleva un segundo.
¿Cuántos segundos lleva toda la función?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea contiene N y M.

## Salida

El número de segundos.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 3
```

Salida:

```
28
```

## Solución

Hay N elementos y M + 1 valores, así que la respuesta es N · (M + 1).
`O(1)`.

Detalles a tener en cuenta:

- los valores van de 0 a M, así que son M + 1, no M;
- la respuesta llega a 40 000 · 40 001 = 1 600 040 000, cerca del
  límite de 32 bits con signo; C++, Go, Java y Rust usan 64 bits (prueba 05);
- con N = 0 la respuesta es 0 sea cual sea M (pruebas 02, 03).

## Soluciones optimizadas

**Java.** Conserva N*(M+1), incluidos ambos límites cero. Con N, M<=40000 el resultado máximo es 1600040000 y cabe exactamente en int. Entrada fija de 256 bytes, salida de 128 y dígitos reutilizados reducen costes de lectura/formato. Aritmética y espacio auxiliar O(1), sin simulación ni cambio del conteo; conserva el fuente simple.

**Go.** Conserva N*(M+1), incluidos cero elementos y el valor cero entre las M+1 opciones. No simula un arreglo. N, M<=40000 acotan el producto a 1600040000; Go mantiene int64 y Python enteros exactos. Entrada numérica por bytes y salida directa reducen sobrecarga, con O(1) tiempo y estado auxiliar. os.Stdin.Read/os.Stdout.Write portables y conversión entera directa usan búferes fijos de entrada y salida de 4096 bytes. Se atienden escrituras parciales antes de reutilizar el búfer de salida.

La versión optimizada en Python mantiene `N*(M+1)`, sin simular un array. Usa `open(0, "rb", buffering=0).read().split()`, convierte los dos tokens de bytes con `int` e imprime con `print` a nivel de módulo; vacía stdout antes de `os._exit(0)`. No hay búfer decimal propio ni otro algoritmo aritmético. La aritmética es O(1) para entradas acotadas; la lectura y división en tokens requieren O(I) de memoria máxima y trabajo lineal en bytes, no espacio total constante para blancos arbitrarios. La salida inmediata solo cambia la finalización; las medidas no aíslan su efecto causal ni garantizan una mejora portable. Se conserva la base Python.

En la pareja de Python de las tablas, la entrega optimizada registra menos tiempo, pero más memoria que la básica. Son observaciones de dos ejecuciones reales: no demuestran que los cambios de entrada/salida o terminación causaran esas diferencias ni garantizan una aceleración reproducible.

## Notas por lenguaje

Con N, M ≤ 40000, el producto N*(M+1) no supera 1600040000, por lo que Java int basta. Go conserva int64 y Python usa enteros exactos. Las versiones legibles de C++ y Rust ya sirven como rápidas. Todas conservan la misma fórmula de conteo. Las variantes de Go, Java y Python cambian el análisis de entrada y la salida; Java también usa int dentro del límite demostrado, y Python vacía stdout antes de terminar el proceso de inmediato.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1264_math.cpp](1264_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11284168 |
| [1264_math.go](1264_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11284172 |
| [1264_math.java](1264_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1552 KB | 11284181 |
| [1264_math.py](1264_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 320 KB | 11284180 |
| [1264_math.rs](1264_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 232 KB | 11284182 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1264_math_optimized.java](1264_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 360 KB | 11334941 |
| [1264_math_optimized.go](1264_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 804 KB | 11334923 |
| [1264_math_optimized.py](1264_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.046 s | 596 KB | 11327022 |
