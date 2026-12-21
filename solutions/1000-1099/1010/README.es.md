# 1010. La cuerda más empinada sobre una función discreta

[Timus 1010](https://acm.timus.ru/problem.aspx?space=1&num=1010) · dificultad 295 · math

Problema original del Third Open USTU Collegiate Programming Contest (PhysTech Cup), 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una función viene dada por sus valores `f(1), ..., f(N)`
(`2 ≤ N ≤ 100 000`, `-2^31 ≤ f(i) ≤ 2^31 - 1`). Un par de puntos
`A = (a, f(a))` y `B = (b, f(b))`, `a < b`, es **válido** si todo punto
`(i, f(i))` con `a < i < b` queda estrictamente por debajo de la recta `AB`.
Entre los pares válidos, encuentra uno con el mayor valor absoluto de la
pendiente de `AB`; si hay varios, el de menor `a`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego los `N` valores `f(1), ..., f(N)`, uno por línea.

## Salida

`a` y `b`.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1
5
2
-4
```

Salida:

```
3 4
```

### Ejemplo 2

Entrada:

```
2
7
7
```

Salida:

```
1 2
```

## Solución

La respuesta siempre es un par de vecinos `(a, a + 1)`: el primero con el
mayor `|f(a + 1) - f(a)|`.

Por qué: la pendiente de una cuerda de `a` a `b` es la media de las pendientes
de los `b - a` pasos unitarios bajo ella, así que su valor absoluto no supera
la mayor pendiente absoluta de un paso. Los pares vecinos siempre son válidos
(no hay nada entre ellos), de modo que el máximo se alcanza en un paso. Una
cuerda más larga solo puede empatar si todos sus pasos tienen la misma
pendiente, pero entonces los puntos intermedios están sobre la recta, no
estrictamente por debajo, y la cuerda no es válida. Así, los pasos con la
mayor `|diferencia|` son exactamente los pares óptimos, y el primero tiene el
menor `a`.

Todas las versiones tardan `O(N)`. C++, Go y Java leen los valores uno a uno con `O(1)` de espacio auxiliar. Rust y la versión de Python con listas usan `O(N)` de espacio. La versión de Python por bloques usa `O(√N)`.

Detalles a tener en cuenta:

- la diferencia de dos valores llega a `2^32 - 1`: usa enteros de 64 bits;
- empates: conserva el primer máximo (comparación estricta al recorrer de
  izquierda a derecha);
- la condición de validez parece pedir una envolvente convexa, pero nunca
  influye en la respuesta.

## Soluciones optimizadas

No cambian la prueba de puntos vecinos ni el desempate por mejora estricta.
C++ y Java sencillos ya conservan solo el valor anterior y la mejor diferencia;
sus versiones optimizadas no eliminan un arreglo. C++ cambia `scanf` por un
búfer propio de `fread` de 16 KiB. Java sencillo ya tiene `DataInputStream`
con búfer de 64 KiB; el optimizado lee `System.in` en 8 KiB, analiza valores
`int` con signo y amplía el tipo antes de restar.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Go compara cada valor con el anterior al leerlo. Rust guarda la cadena de entrada completa y un vector de valores antes de comparar los vecinos.

Los dos algoritmos básicos de Python ilustran el coste en memoria. El primero guarda los N valores y sus diferencias absolutas. El segundo resume bloques independientes de ⌊√N⌋ valores mediante la longitud, los extremos, la mayor diferencia y su primer índice local. Para unir dos resúmenes se comparan, en orden, el máximo izquierdo, el salto de unión y el máximo derecho. Al índice derecho se le suma la longitud izquierda. Solo una mejora estricta cambia la respuesta. Un bloque de un solo valor recibe −1 porque carece de pasos internos. Cada unión tarda tiempo constante. En total se usan O(N) de tiempo y O(√N) de espacio auxiliar. En el juez esta versión usó menos memoria, pero tardó más.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1010_math.cpp](1010_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.046 s | 136 KB | 11277744 |
| [1010_math.go](1010_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.031 s | 2668 KB | 11277751 |
| [1010_math.java](1010_math.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 580 KB | 11277761 |
| [1010_math.py](1010_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 14648 KB | 11277757 |
| [1010_sqrt_decomposition.py](1010_sqrt_decomposition.py) | Python 3.12 x64 | sqrt_decomposition | O(N) | AC | 0.093 s | 456 KB | 11344032 |
| [1010_math.rs](1010_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.046 s | 3696 KB | 11277762 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1010_math_optimized.cpp](1010_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 88 KB | 11309321 |
| [1010_math_optimized.java](1010_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.093 s | 388 KB | 11309322 |
