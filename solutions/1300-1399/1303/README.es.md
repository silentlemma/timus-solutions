# 1303. Cubrir un segmento con el mínimo de intervalos

[Timus 1303](https://acm.timus.ru/problem.aspx?space=1&num=1303) · dificultad 174 · greedy

Problema original del Segundo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 3–4 de abril de 1998.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados entre 1 y 99 999 segmentos [Li, Ri] con extremos enteros
(−50 000 ≤ Li < Ri ≤ 50 000), hay que elegir el menor número de ellos
que juntos cubran [0, M], 1 ≤ M ≤ 5000. Se imprime cuántos son y los
segmentos elegidos en orden creciente de extremo izquierdo, o
`No solution`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero M. Cada línea siguiente contiene L y R separados por un espacio. El par 0 0 termina la lista de N segmentos.

## Salida

Imprime el mínimo en la primera línea y luego los pares originales en orden creciente de extremo izquierdo, uno por línea con un espacio entre extremos y sin terminador. Si es imposible, imprime solo No solution.

## Evaluación

Se acepta cualquier cobertura mínima. El verificador comprueba que la
cantidad es la mínima, que cada segmento impreso aparece en la entrada
(no más veces que allí), que los extremos izquierdos no decrecen y que
los segmentos no dejan ningún punto de [0, M] sin cubrir. Si no existe
cobertura, la salida debe ser `No solution`.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
-3 0
0 2
3 8
0 0
```

Salida:

```
No solution
```

### Ejemplo 2

Entrada:

```
9
-2 0
-1 4
0 3
3 9
4 7
0 0
```

Salida:

```
2
-1 4
3 9
```

## Solución

El voraz clásico. Se guarda el extremo derecho c de la parte [0, c] ya
cubierta, empezando con c = 0. Entre los segmentos con L ≤ c se toma el
de mayor R. Si ni ese R pasa de c, un punto justo a la derecha de c no
se puede cubrir nunca: `No solution`. Si no, se toma y c = R. Se para
cuando c ≥ M.

Sustituir el siguiente segmento de una cadena óptima por el que llega más lejos conserva al menos el prefijo anterior. Se pueden omitir segmentos redundantes. Los ya examinados no amplían la nueva frontera. El método con ordenación usa tiempo O(N log N) y espacio O(N) incluidos los pares elegidos.

## Soluciones optimizadas

Con extremos enteros se descartan R ≤ 0 o L ≥ M y se agrupa el resto por max(0,L). Los segmentos de cada grupo se habilitan juntos, así que basta guardar el mayor R y su L original. Se recorren una sola vez los grupos nuevos hasta la frontera. Cada elección avanza al menos una unidad y hay a lo sumo min(N,M) elecciones. Tiempo O(N + M) y espacio O(M) incluido el resultado. C++, Go y Java leen bytes con búfer, Python y la alternativa Rust leen líneas. Las cuatro versiones optimizadas mejoran ambas medidas.

## Notas por lenguaje

Las versiones con ordenación guardan N segmentos. Python y Rust conservan además la entrada completa y Python y Java acumulan la salida. En Rust los grupos ahorran memoria pero tardaron una unidad de reloj más. Ambos métodos figuran como básicos para ilustrar el intercambio entre tiempo y espacio.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy.cpp](1303_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.125 s | 1336 KB | 11341331 |
| [1303_greedy.go](1303_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.062 s | 8836 KB | 11341333 |
| [1303_greedy.java](1303_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.171 s | 8264 KB | 11341337 |
| [1303_greedy.py](1303_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.265 s | 24904 KB | 11341338 |
| [1303_greedy.rs](1303_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.031 s | 3692 KB | 11341341 |
| [1303_greedy_implementation.rs](1303_greedy_implementation.rs) | Rust 1.75 x64 | greedy, implementation | O(N + M) | AC | 0.046 s | 248 KB | 11341346 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy_optimized.cpp](1303_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N + M) | AC | 0.015 s | 176 KB | 11341350 |
| [1303_greedy_optimized.go](1303_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + M) | AC | 0.015 s | 1332 KB | 11341352 |
| [1303_greedy_optimized.java](1303_greedy_optimized.java) | Java 1.8 | greedy | O(N + M) | AC | 0.125 s | 904 KB | 11341355 |
| [1303_greedy_optimized.py](1303_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + M) | AC | 0.171 s | 1364 KB | 11341356 |
