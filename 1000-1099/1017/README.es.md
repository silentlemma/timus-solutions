# 1017. Contar escaleras: particiones en partes distintas

[Timus 1017](https://acm.timus.ru/problem.aspx?space=1&num=1017) · dificultad 158 · dp

Problema original del Ural State University Internal Contest '99 #2.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una escalera hecha con `N` cubos iguales (`5 ≤ N ≤ 500`) es una secuencia de
al menos dos columnas (escalones) de alturas estrictamente crecientes, cada
una de al menos 1, que usa los `N` cubos. Cuenta las escaleras distintas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero N.

## Salida

El número de escaleras.

## Evaluación

Las pruebas independientes de `tests/test_counts.py` comprueban resultados guardados mediante particiones en partes impares, enumeran escaleras pequeñas de partes distintas y verifican el límite entero de 32 bits con signo.

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
3
```

### Ejemplo 2

Entrada:

```
11
```

Salida:

```
11
```

## Solución

Una escalera queda determinada por el conjunto de alturas de sus escalones:
son distintas y su orden está fijado (creciente). Así que la respuesta es el
número de formas de escribir `N` como suma de enteros positivos
**distintos**, menos uno: la «escalera» de un solo escalón de `N` cubos no
vale.

**Conteo con mochila 0/1.** `ways[s]` es el número de conjuntos de tamaños
distintos con suma `s`. Se empieza con `ways[0] = 1` y se añaden los
tamaños `1, 2, ..., N` uno a uno: para un tamaño `k`, `ways[s] += ways[s - k]`
con `s` bajando de `N` a `k`, para que cada tamaño se use como mucho una vez
(subiendo se permitirían repeticiones). Tras todos los tamaños, la respuesta
es `ways[N] - 1`.

Tiempo `O(N^2)`, como máximo 125 250 actualizaciones. Los números crecen
deprisa: para `N = 500` la respuesta ronda `7.3 · 10^14`, así que hacen
falta enteros de 64 bits.

La DP unidimensional guarda `N + 1` contadores: espacio auxiliar `O(N)`
palabras para todas las bases y Java optimizado. Con `N <= 500`, los valores
caben en 64 bits, también los enteros de Python. C++ optimizado reserva
exactamente 501 entradas, independientemente de `N`. La memoización alternativa
de dos parámetros puede guardar `O(N^2)` estados y una pila `O(N)`.

Otra vía: `f(n, k)`, las particiones de `n` en partes distintas no menores
que `k`, cumple `f(n, k) = f(n, k + 1) + f(n - k, k + 1)`, lo que con
memoización da los mismos números.

Para la recurrencia alternativa usa f(0,k)=1 y f(n,k)=0 cuando n>0 y k>n, comprobando esos casos antes de ramificar. La respuesta es f(N,1)−1.

Detalles a tener en cuenta:

- recorrer `s` hacia arriba cuenta particiones con partes repetidas;
- olvidar restar la partición de una sola parte;
- los enteros de 32 bits con signo se desbordan desde `N = 226`.

## Soluciones optimizadas

La solución optimizada en C++ guarda la tabla en un arreglo fijo de 501
valores `long long` en la pila en lugar de un `vector`, ya que
`N ≤ 500`, y así no reserva memoria dinámica.

La solución optimizada en Java lee el único número con `StreamTokenizer`
sobre un `BufferedReader` en lugar de `Scanner`, cuya maquinaria de
expresiones regulares tarda en cargarse y ocupa memoria.

### Mejora medida

C++ con arreglo fijo tiene el mismo tiempo Accepted mostrado y menor memoria medida que la versión vector. Sustituir Scanner por el lector de tokens en Java da menores tiempo y memoria registrados. Ambos pares mantienen el mismo algoritmo O(N²), por lo que las mediciones no demuestran una aceleración asintótica. Se conservan las bases legibles.

## Notas por lenguaje

Los cinco lenguajes calculan la misma recurrencia en ejecución, sin secuencia de respuestas pregenerada. C++, Go, Python y Rust básicos cumplen los [criterios actuales](../../RATING_CRITERIA.md) con fuentes exactos y cubren sus familias sin copias. Java tiene además su lector de tokens apto. C++ de arreglo fijo conserva su propio Accepted y menor memoria emparejada con igual tiempo mostrado. Los contadores de 64 bits bastan en este dominio; Python usa enteros de precisión arbitraria. Compiladores y pares exactos figuran solo en las tablas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1017_dp.cpp](1017_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 196 KB | 11278180 |
| [1017_dp.go](1017_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 1088 KB | 11278186 |
| [1017_dp.java](1017_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.109 s | 1580 KB | 11278192 |
| [1017_dp.py](1017_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 420 KB | 11278189 |
| [1017_dp.rs](1017_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.015 s | 236 KB | 11278195 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1017_dp_optimized.cpp](1017_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 104 KB | 11305919 |
| [1017_dp_optimized.java](1017_dp_optimized.java) | Java 1.8 | dp | O(N^2) | AC | 0.093 s | 448 KB | 11305922 |
