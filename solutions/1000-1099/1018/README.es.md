# 1018. Conservar las ramas conexas más valiosas de un árbol binario

[Timus 1018](https://acm.timus.ru/problem.aspx?space=1&num=1018) · dificultad 281 · dp, graphs, trees

Problema original del Ural State University Internal Contest '99 #2.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol tiene `N` vértices (`2 ≤ N ≤ 100`) numerados `1..N` con raíz `1`;
cada vértice tiene cero o dos hijos. Cada una de las `N - 1` aristas (ramas)
lleva entre 0 y 30 000 manzanas. Conserva exactamente `Q` ramas
(`1 ≤ Q ≤ N - 1`) de modo que sigan conectadas a la raíz —una rama quitada
se lleva todo lo que hay por encima— y el número de manzanas en las ramas
conservadas sea máximo. Imprime ese número.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y `Q`, y luego `N - 1` líneas `a b c`: una rama entre los vértices `a`
y `b` (en cualquier orden) con `c` manzanas.

## Salida

El mayor número de manzanas.

## Evaluación

Se compara la respuesta entera como un único token. Se ignoran los espacios en blanco alrededor.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 3
1 2 1
1 3 5
2 4 9
2 5 9
3 6 2
3 7 3
```

Salida:

```
19
```

### Ejemplo 2

Entrada:

```
3 1
2 1 30000
1 3 0
```

Salida:

```
30000
```

## Solución

Las ramas conservadas forman un subárbol que contiene la raíz. Se enraíza el
árbol en 1 (la entrada da las aristas en dirección arbitraria) y se calcula,
para cada vértice `v`, la tabla `best_v[k]`: el máximo de manzanas en `k`
ramas conservadas en el subárbol de `v` y conectadas a `v`.

**Mochila en árbol.** Se empieza con `best = [0]` (nada conservado). Para
cada hijo `c` de `v` con `w` manzanas en la arista `v–c`: conservar `j ≥ 1`
ramas de ese lado significa conservar la propia arista y `j - 1` ramas bajo
`c`, lo que vale `w + best_c[j - 1]`. Se combina con la tabla actual como en
una mochila:

`new[i + j] = max(new[i + j], best[i] + (j = 0 ? 0 : w + best_c[j - 1]))`.

La respuesta es `best_1[Q]`. Cortando cada tabla a `Q + 1` entradas, las
combinaciones cuestan en total `O(N · Q^2)`, como mucho unos `10^6` pasos;
con tablas del tamaño del subárbol es incluso `O(N^2)`.

Una cota conservadora del espacio auxiliar es `O(N*(Q + 1))` palabras
para vectores DP/mezcla vivos en la recursión, incluida adyacencia y pila
`O(N)`. Python y Rust leen toda la entrada, añadiendo `O(I)` bytes para
su preparación, con `I` igual a la longitud de entrada. La cota DP cuenta
datos de trabajo alcanzables, no todas las mezclas asignadas durante la ejecución.

Por qué se mantiene la conexión: una rama bajo `c` solo se cuenta junto con
la arista `v–c` (el caso `j ≥ 1`), así que ninguna rama conservada queda en
el aire.

Detalles a tener en cuenta:

- cada vértice del árbol de entrada debe tener cero o dos hijos, así que el
  árbol válido más pequeño tiene tres vértices; se permite conservar una sola
  rama (prueba 02);
- una arista puede venir como «hijo padre»: construye una lista de
  adyacencia no dirigida y enraízala con una DFS desde 1;
- elegir con voracidad la rama disponible más pesada falla: una rama ligera
  puede llevar a otras pesadas.

## Soluciones optimizadas

El preorden sitúa cada subárbol en un intervalo. Conservar la arista avanza una posición y cortarla salta el intervalo entero. Se elige la menor dimensión entre Q aristas conservadas y N−1−Q eliminadas. El segundo enfoque minimiza el peso perdido. Tiempo y espacio O(N(1+min(Q,N−1−Q))). Java trata directamente el peso total cero, conservar cero, una, dos o todas las aristas y eliminar una hoja.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Java** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.

## Notas por lenguaje

La tabla básica incluye la mochila en árboles con CPython y los saltos en preorden con PyPy sin JIT. La segunda alternativa usó menos memoria y tardó más. En Go y Rust ambas versiones acotan los intervalos de fusión. La versión rápida de Go lee la entrada en un búfer de bytes y agrupa la salida. La de Rust guarda las aristas en un arreglo plano y fusiona sobre la misma tabla en orden decreciente de aristas para evitar usar un hijo dos veces. La versión básica de Java combina recursivamente las tablas de los hijos mediante mochila en árboles. La optimizada salta subárboles completos en preorden y trata directamente los casos de conservar una o dos aristas o quitar una sola.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1018_dp_trees.cpp](1018_dp_trees.cpp) | G++ 13.2 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 200 KB | 11344051 |
| [1018_dp_trees.go](1018_dp_trees.go) | Go 1.14 x64 | dp, trees | O(N · Q^2) | AC | 0.031 s | 1152 KB | 11278201 |
| [1018_dp_trees.java](1018_dp_trees.java) | Java 1.8 | dp, trees | O(N · Q^2) | AC | 0.140 s | 1912 KB | 11278206 |
| [1018_dp_trees.py](1018_dp_trees.py) | Python 3.12 x64 | dp, trees | O(N · Q^2) | AC | 0.078 s | 596 KB | 11278203 |
| [1018_dp_graphs.py](1018_dp_graphs.py) | PyPy 3.10 x64 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.125 s | 408 KB | 11309731 |
| [1018_dp_trees.rs](1018_dp_trees.rs) | Rust 1.75 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 260 KB | 11278211 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1018_dp_graphs_optimized.java](1018_dp_graphs_optimized.java) | Java 1.8 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.078 s | 432 KB | 11327749 |
| [1018_dp_trees_optimized.rs](1018_dp_trees_optimized.rs) | Rust 1.75 x64 | dp, trees | O(NQ²) time; O(NQ+N) space | AC | 0.015 s | 76 KB | 11325538 |
| [1018_dp_trees_parsing_optimized.go](1018_dp_trees_parsing_optimized.go) | Go 1.14 x64 | dp, trees, parsing | O(N · Q^2) | AC | 0.015 s | 996 KB | 11328891 |
