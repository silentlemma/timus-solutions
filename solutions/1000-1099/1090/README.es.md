# 1090. La fila de reclutas que más salta: contar inversiones

[Timus 1090](https://acm.timus.ru/problem.aspx?space=1&num=1090) · dificultad 366 · fenwick, binary_search

Problema original de Nikita Shamgunov, del USU Open Collegiate Programming Contest, marzo de 2001, Senior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `K` filas (`1 ≤ K ≤ 20`) de `N` reclutas cada una (`2 ≤ N ≤ 10000`),
numerados por altura de 1 (el más alto) a `N`; cada fila es una
permutación de `1 … N`. Cada recluta salta una vez por cada recluta que
está delante de él en la fila con un número mayor. Imprime la fila con
más saltos en total, la de menor número en caso de empate.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y `K`, y luego `K` líneas con `N` números cada una.

## Salida

El número de la fila.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 3
1 3 2 4
4 3 2 1
4 3 2 1
```

Salida:

```
2
```

## Solución

El total de saltos de una fila es el número de inversiones de la
permutación: pares de posiciones `i < j` con `a[i] > a[j]`. Con
`N = 10000` el doble bucle es demasiado lento, así que se cuentan
mientras se lee la fila. Delante del recluta `x` en la posición `i` hay
`i` reclutas, y cuántos de ellos tienen un número menor es una suma de
prefijo en un árbol de Fenwick sobre los números `1 … N`; los saltos de
`x` son `i` menos esa suma. Después se añade `x` al árbol.
`O(K · N log N)`.

Python didáctico mantiene ordenados los valores anteriores. bisect da
el índice de inserción: i-index valores anteriores son mayores y aportan
esas inversiones. list.insert desplaza el sufijo para mantener el orden;
los valores de la fila son distintos. Buscar cuesta O(log N), desplazar
O(N) por inserción: total O(K N^2). Lista/corte de la fila actual usa
O(N) palabras de trabajo; esta implementación además conserva O(KN)
enteros de toda la entrada, aparte de ese estado.

Detalles a tener en cuenta:

- el máximo N(N-1)/2=49 995 000 cabe en 32 bits con signo. Las bases
  C++/Go/Java/Rust suman en 64 bits; C++ optimizado usa int y Go
  optimizado int nativo, seguros con esta cota. Python usa enteros
  sin límite.
- en caso de empate gana la primera fila, así que solo un total
  estrictamente mayor sustituye al mejor;
- el árbol debe vaciarse para cada fila.

Las respuestas se comprobaron con recuentos de inversiones por ordenación
por mezcla, y para `N ≤ 300` también con el doble bucle.

## Soluciones optimizadas

C++ y Go conservan Fenwick y usan búferes de entrada de tamaño fijo. Cada celda almacena como máximo N y cabe en 16 bits. Python sustituye la inserción en una lista ordenada por consultas de prefijo y actualizaciones Fenwick, pasando de O(KN²) a O(KN log N) con O(N) espacio de trabajo. Rust optimizado usa un búfer nativo acotado. Los tokens de hasta 32 bytes quedan en almacenamiento interno; los más largos usan espacio adicional. La conversión respeta los límites con signo y el punto de entrada C llama al solucionador y vacía la salida antes de volver. La implementación Rust con entrada ordinaria se conserva como básica. Los envíos optimizados indicados mejoran el tiempo, o empatan en tiempo con menor memoria, frente a sus bases. Una ejecución no demuestra ganancias reproducibles.

## Notas por lenguaje

Python con lista ordenada ilustra el conteo directo de inversiones. C++ básico ofrece una referencia Fenwick legible y Java básico ya aporta el resultado admisible. La versión Python con Fenwick mejora el algoritmo, mientras que C++, Go y Rust optimizados reducen costes de entrada y almacenamiento. Las tablas contienen los pares Accepted correspondientes al código actual. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluidas muestras pequeñas, tick de tiempo y excepción de memoria estrictamente por debajo de 1024 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1090_binary_search.py](1090_binary_search.py) | PyPy 3.10 x64 | binary_search | O(K·N^2) | AC | 0.437 s | 20044 KB | 11279088 |
| [1090_fenwick.cpp](1090_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(K·N log N) | AC | 0.156 s | 236 KB | 11279084 |
| [1090_fenwick.go](1090_fenwick.go) | Go 1.14 x64 | fenwick | O(K·N log N) | AC | 0.046 s | 1916 KB | 11279085 |
| [1090_fenwick.java](1090_fenwick.java) | Java 1.8 | fenwick | O(K·N log N) | AC | 0.125 s | 512 KB | 11279089 |
| [1090_fenwick.rs](1090_fenwick.rs) | Rust 1.75 x64 | fenwick | O(K·N log N) | AC | 0.015 s | 2120 KB | 11279090 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1090_fenwick_optimized.cpp](1090_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(K·N log N) | AC | 0.015 s | 108 KB | 11345821 |
| [1090_fenwick_optimized.go](1090_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(K·N log N) | AC | 0.031 s | 828 KB | 11345824 |
| [1090_fenwick_optimized.py](1090_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(K·N log N) | AC | 0.156 s | 9076 KB | 11310319 |
| [1090_fenwick_implementation_optimized.rs](1090_fenwick_implementation_optimized.rs) | Rust 1.75 x64 | fenwick, implementation | O(K·N log N) | AC | 0.015 s | 232 KB | 11331115 |
