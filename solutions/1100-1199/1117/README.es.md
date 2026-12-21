# 1117. Recorrer un árbol binario numerado en orden de un número a otro

[Timus 1117](https://acm.timus.ru/problem.aspx?space=1&num=1117) · dificultad 281 · math

Problema original de Alexander Somov, del USU Open Collegiate Programming Contest, octubre de 2001, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los nodos de un árbol binario perfecto están numerados `1, 2, 3, …` en
orden simétrico: cada nodo interno tiene un número entre los de sus dos
hijos, y todos los de un subárbol quedan del mismo lado. Un mensaje va del
número `i` al número `j` pasando por cada número intermedio, un paso cada
vez; un paso entre `k` y `k ± 1` cuesta tantos días como nodos del árbol
haya estrictamente entre ellos en el camino del árbol (0 para un padre y
su hijo). Halla el total de días para `1 ≤ i, j ≤ 2^31 − 1`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`i j` en una línea.

## Salida

El número de días.

## Evaluación

Se compara la respuesta entera como un único token. Se ignoran los espacios en blanco alrededor.

## Ejemplos

### Ejemplo 1

Entrada:

```
9 13
```

Salida:

```
2
```

## Solución

En un árbol perfecto numerado en orden simétrico, la altura del nodo `x`
sobre las hojas es el número de bits cero finales `tz(x)`: las hojas son
los impares, sus padres los `2 mod 4`, y así sucesivamente. De dos números
consecutivos uno es impar, una hoja, y el par `e` es su antepasado a
altura `tz(e)`, así que el paso cuesta `tz(e) − 1` días. Cada número par
estrictamente entre `i` y `j` se usa en dos pasos, y un extremo par en uno.

Con `c(e) = tz(e) − 1 = tz(e/2)`, la suma de `c` sobre los pares hasta `n`
es `Σ_{y ≤ n/2} tz(y) = m − popcount(m)` con `m = ⌊n/2⌋` (cada `y` aporta
sus ceros finales, y `Σ_{t≥1} ⌊m/2^t⌋ = m − popcount(m)`). Así, para
`i < j` la respuesta es `2·(G(j) − G(i − 1)) − c(i) − c(j)`, donde `G` es
esa suma y `c` de un impar vale 0. `O(1)`.

Detalles a tener en cuenta:

- la mayor respuesta, para `1` y `2^31 − 1`, es `2147483586`, solo 61 por
  debajo del límite de 32 bits con signo; las bases nativas usan 64 bits, Java optimizado usa int de 32 bits
  con seguridad y Python enteros ilimitados;
- el orden de `i` y `j` no importa;
- no se da el tamaño del árbol, pero no importa: los números en orden
  simétrico y las alturas son los mismos en cualquier árbol perfecto lo
  bastante grande para contener ambos números.

Las respuestas se comprobaron con un recorrido del árbol real (el padre
de `x` es `x ± 2^tz(x)`) que suma las longitudes de camino paso a paso,
para 300 pares aleatorios menores que 3000, y las pruebas grandes con un
bucle directo sobre cada paso.

## Soluciones optimizadas

Para el prefijo hasta x, sea h=⌊x/2⌋. El doble de la suma de ceros finales hasta h es 2(h−popcount(h)). Si x es par se resta tz(x)−1 porque solo se incluye su intervalo izquierdo. El valor absoluto de la diferencia cubre ambos órdenes y los extremos iguales.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Java** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

Java calcula dos prefijos con operaciones de 32 bits. Rust toma el mínimo y el máximo de dos valores, corrige ambos extremos y usa E/S por bytes. Ambos usan espacio constante y un número acotado de operaciones de palabra.

Java optimizado lee bytes directamente de System.in y acumula los dígitos decimales. Ahorra la inicialización de Scanner y su análisis general de tokens a cambio de un lector limitado a las dos etiquetas decimales positivas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1117_math.cpp](1117_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11279242 |
| [1117_math.go](1117_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1052 KB | 11279244 |
| [1117_math.java](1117_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1616 KB | 11279246 |
| [1117_math.py](1117_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 436 KB | 11279245 |
| [1117_math.rs](1117_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 224 KB | 11279248 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1117_math_optimized.java](1117_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 348 KB | 11343984 |
| [1117_math_optimized.rs](1117_math_optimized.rs) | Rust 1.75 x64 | math | O(1), fixed-width bit operations | AC | 0.015 s | 60 KB | 11325497 |
