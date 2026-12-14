# 1022. Ordenar una familia para que los antepasados vayan primero

[Timus 1022](https://acm.timus.ru/problem.aspx?space=1&num=1022) · dificultad 142 · graphs, bfs, dfs

Problema original de la Segunda Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 7 de octubre de 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` miembros (`1 ≤ N ≤ 100`), numerados `1..N`, están unidos por relaciones
padre-hijo: un miembro puede tener cualquier número de padres e hijos, y no
hay ciclos. Imprime un orden de todos los miembros en el que cada uno vaya
antes que todos sus descendientes. Se acepta cualquier orden así.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas: la `i`-ésima enumera los hijos del miembro `i` en
cualquier orden y termina en `0` (una línea con solo `0` significa que no
tiene hijos).

## Salida

Los `N` números en el orden elegido, separados por espacios.

## Evaluación

Se acepta cualquier orden válido. El verificador comprueba que la salida es
una permutación de `1..N` y que cada miembro va antes que cada uno de sus
hijos (lo que por inducción da «antes que todos sus descendientes»).

La salida candidata usa enteros decimales ASCII con signo opcional, separados por espacios en blanco; se rechazan los guiones bajos internos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0
1 0
1 4 0
1 0
```

Salida:

```
2 3 4 1
```

### Ejemplo 2

Entrada:

```
1
0
```

Salida:

```
1
```

## Solución

Los miembros y las relaciones forman un grafo dirigido acíclico, y el orden
pedido es un **orden topológico** suyo.

**Algoritmo de Kahn (BFS).** Se cuentan los padres de cada miembro. Los que
no tienen padres pueden hablar primero; van a una cola. Se sacan miembros de
la cola uno a uno; para cada hijo se reduce su contador de padres, y el hijo
cuyo contador llega a cero entra en la cola: todos sus padres ya hablaron.
La cola en orden de inserción es la respuesta.

**Búsqueda en profundidad.** Se lanza una DFS desde cada miembro no visitado
y se añade un miembro a una lista cuando su DFS termina, es decir, después de
todos sus descendientes. La lista invertida pone a cada miembro antes que
sus descendientes.

Ambos son `O(N + E)`, donde `E` es el número de relaciones, aquí como mucho
unas 5 000.

Las listas de adyacencia usan `O(N + E)`; grados de entrada, cola/respuesta,
marcas y pila DFS recursiva o explícita añaden `O(N)`. Las bases requieren
`O(N + E)` palabras auxiliares. Guardar la entrada completa añade `O(I)`
bytes, siendo `I` su longitud. Estas cotas se distinguen de las matrices
y mapas de bits optimizados descritos abajo.

Detalles a tener en cuenta:

- la entrada enumera hijos, no padres: cuenta los grados de entrada a partir
  de las listas;
- una línea con solo `0` es una lista vacía, no el final de la entrada.

## Soluciones optimizadas

Java conserva Kahn y empaqueta las filas de adyacencia en palabras `long`. Ignora hijos repetidos antes de aumentar el grado de entrada. Recorre los bits activos con `numberOfTrailingZeros` y `bits ^= 1L << bitIndex`; un arreglo de enteros sirve de cola y respuesta. Dos búferes de 4096 bytes analizan y emiten números sin listas de objetos ni StringBuilder. Incluida la entrada, tiempo O(I + N ceil(N/64) + E) y espacio O(N ceil(N/64) + N), más búferes fijos.

Python usa Kahn y una lista creciente como cola y respuesta. Divide de una vez la entrada acotada; procesa cada vértice y arista una vez, en O(I + N + E) tiempo y espacio. Vacía la salida antes de salir directamente. Se conserva la alternativa DFS legible.

C++ Kahn usa una matriz booleana fija de 101 × 101 y una cola fija. Recorre una fila completa por vértice emitido: tiempo O(I + N²); la matriz ocupa unos 10 KB incluso para N pequeño. Se conservan Kahn con listas y DFS básicos.

## Notas por lenguaje

Las parejas de las tablas muestran igual tiempo y menos memoria en C++, menor tiempo y memoria en Java, y menor tiempo con más memoria en Python. Las mediciones de entornos distintos describen programas completos y no aíslan una mejora algorítmica. La auditoría guardada admite estas filas optimizadas; Go y Rust básicos también cumplen y no requieren otro archivo. Se aplican los [criterios compartidos](../../RATING_CRITERIA.md), solo tiempo con memoria del candidato estrictamente menor que 1024 KB.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1022_bfs_graphs.cpp](1022_bfs_graphs.cpp) | G++ 13.2 x64 | bfs, graphs | O(N + E) | AC | 0.015 s | 204 KB | 11278266 |
| [1022_dfs_graphs.cpp](1022_dfs_graphs.cpp) | G++ 13.2 x64 | dfs, graphs | O(N + E) | AC | 0.015 s | 196 KB | 11278269 |
| [1022_bfs_graphs.go](1022_bfs_graphs.go) | Go 1.14 x64 | bfs, graphs | O(N + E) | AC | 0.015 s | 1124 KB | 11278272 |
| [1022_bfs_graphs.java](1022_bfs_graphs.java) | Java 1.8 | bfs, graphs | O(N + E) | AC | 0.125 s | 1828 KB | 11278276 |
| [1022_dfs_graphs.py](1022_dfs_graphs.py) | Python 3.12 x64 | dfs, graphs | O(N + E) | AC | 0.078 s | 512 KB | 11278274 |
| [1022_dfs_graphs.rs](1022_dfs_graphs.rs) | Rust 1.75 x64 | dfs, graphs | O(N + E) | AC | 0.015 s | 236 KB | 11278277 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1022_bfs_graphs_optimized.cpp](1022_bfs_graphs_optimized.cpp) | G++ 13.2 x64 | bfs, graphs | O(N²) | AC | 0.015 s | 112 KB | 11304480 |
| [1022_bfs_graphs_optimized.java](1022_bfs_graphs_optimized.java) | Java 1.8 | bfs, graphs | O(N ceil(N/64) + E) time; O(N ceil(N/64) + N) space | AC | 0.078 s | 372 KB | 11341123 |
| [1022_bfs_graphs_optimized.py](1022_bfs_graphs_optimized.py) | Python 3.12 x64 | bfs, graphs | O(V+E) time; O(V+E) space | AC | 0.062 s | 724 KB | 11327003 |
