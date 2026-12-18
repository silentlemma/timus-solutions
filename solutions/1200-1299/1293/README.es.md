# 1293. Cubrir ambas caras

[Timus 1293](https://acm.timus.ru/problem.aspx?space=1&num=1293) · dificultad 14 · math

Problema original de Den Raskovalov, de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que tratar por ambas caras N paneles rectangulares de A por B
metros, y cada metro cuadrado necesita un nanogramo de producto
(1 ≤ N, A, B ≤ 100). ¿Cuántos nanogramos hacen falta?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres enteros N, A y B en una línea, cada uno en `[1, 100]`.

## Salida

El número de nanogramos.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4 7
```

Salida:

```
168
```

## Solución

Cada panel tiene dos caras de A · B metros cuadrados, así que la
respuesta es 2 · N · A · B. `O(1)`.

Detalles a tener en cuenta:

- cuentan ambas caras: olvidar el factor 2 da 84 en vez de 168 en
  nuestro ejemplo (prueba 01);
- la mayor respuesta es 2 000 000, que cabe de sobra en 32 bits
  (prueba 03).

## Soluciones optimizadas

Todas las versiones calculan el área entera exacta `2*N*A*B`, a lo sumo 2000000. Se conservan las fórmulas sencillas; se optimizan E/S y sobrecostes.

Go usa `syscall.Read/Write` y búferes fijos de 64 bytes en lugar de `fmt`. Reintenta lecturas con EINTR y trata progreso parcial/EINTR al escribir.

Python llama realmente a `open(0, "rb", buffering=0).read().split()`, lee toda la entrada y reserva una lista de tokens de bytes. `map(int, ...)` desempaqueta después exactamente tres enteros: no es un analizador numérico por flujo. Con longitud I, lectura/división usan `O(I)` tiempo y espacio auxiliar; la aritmética es `O(1)`. Para tres números acotados en el formato especificado es `O(1)`, pero relleno blanco arbitrario aumentaría I. Imprime, vacía stdout y llama a `os._exit(0)`; salir así no cambia el algoritmo ni garantiza una mejora temporal.

Rust usa `getchar`/`putchar` del entorno C, conversión entera directa y un array fijo de 20 bytes, sin String de entrada/vector de la base. Java lee `System.in` byte a byte en lugar de `Scanner`. Go, Java y Rust rápidos por flujo usan almacenamiento auxiliar de E/S acotado.

En la pareja de Python de las tablas, la entrega optimizada registra menos tiempo, pero más memoria que la básica. Son observaciones de dos ejecuciones reales: no demuestran que los cambios de entrada/salida o terminación causaran esas diferencias ni garantizan una aceleración reproducible.

## Notas por lenguaje

Todas las implementaciones calculan el mismo producto entero acotado. Los enteros de Python son exactos y los tipos nativos utilizados también admiten el área máxima. Las optimizaciones cambian la entrada, la salida y la representación, no el algoritmo matemático.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1293_math.cpp](1293_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303289 |
| [1293_math.go](1293_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1152 KB | 11284602 |
| [1293_math.java](1293_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1596 KB | 11284606 |
| [1293_math.py](1293_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 344 KB | 11284604 |
| [1293_math.rs](1293_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 224 KB | 11284608 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1293_math_optimized.java](1293_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 312 KB | 11303733 |
| [1293_math_optimized.go](1293_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 260 KB | 11334924 |
| [1293_math_optimized.py](1293_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 596 KB | 11327023 |
| [1293_math_optimized.rs](1293_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 52 KB | 11334937 |
