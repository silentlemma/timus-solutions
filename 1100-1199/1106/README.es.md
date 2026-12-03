# 1106. Dividir un grafo de modo que cada vértice tenga un vecino al otro lado

[Timus 1106](https://acm.timus.ru/problem.aspx?space=1&num=1106) · dificultad 74 · bfs

Problema original de Dmitry Filimonenkov, del Tetrahedron Team Contest, mayo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo no dirigido tiene `N ≤ 100` vértices, y cada vértice tiene al
menos un vecino. Divide los vértices en dos grupos de modo que cada
vértice tenga un vecino en el otro grupo. Imprime `0` si es imposible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas: la línea `i` enumera los vecinos del vértice `i`
y termina en `0`. Las listas son simétricas.

Los vértices se numeran de 1 a N; 0 solo termina cada lista.

## Salida

El tamaño del primer grupo y, en la segunda línea, sus vértices
separados por espacios simples.

## Evaluación

El comprobador local exige una línea con el tamaño y otra con los IDs separados por un solo espacio; ignora blancos en los extremos y líneas vacías finales. Comprueba IDs distintos, el tamaño declarado y un vecino del otro grupo para cada vértice.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
2 3 0
1 3 0
1 2 4 0
3 0
6 8 0
5 7 0
6 8 0
5 7 0
```

Salida:

```
4
1 4 5 7
```

## Solución

Siempre existe una división, así que nunca se imprime `0`. Se lanza un
BFS desde cada vértice aún no alcanzado y cada vértice va al grupo que da
la paridad de su profundidad en el árbol del BFS. Un vértice que no es
raíz queda al otro lado de su padre; una raíz tiene al menos un vecino, y
ese vecino es su hijo en el árbol, a profundidad 1. Solo importan las
aristas del árbol, así que los ciclos impares no molestan. `O(N + M)`
para `M` amistades.

Todas las versiones guardan O(N+M) entradas de adyacencia, lados y
celdas de cola; usar bytes reduce constantes sin cambiar la cota.
Rust sencillo conserva su String de entrada de I bytes. Python sencillo
retiene los tokens durante BFS; los I bytes originales coexisten con ellos
solo durante la división y después se liberan. Python optimizado solo retiene
la línea actual y sus tokens. Los IDs del grupo usan O(N) palabras;
las cadenas de salida acumuladas añaden P bytes, como máximo
O(N log(N+1)) para los números de vértice. Los búferes de flujo
fijos añaden espacio constante.

Detalles a tener en cuenta:

- no es una comprobación de bipartición: un triángulo no se puede
  colorear bien con dos colores, pero se divide sin problema como un
  vértice contra dos;
- el grafo puede tener varias componentes, y cada una necesita su propia
  raíz de BFS.

Las respuestas se comprobaron con el comprobador en todas las pruebas y
en cientos de grafos aleatorios de las cuatro formas del generador.

## Soluciones optimizadas

Las soluciones optimizadas (Go, Java) analizan la entrada a mano desde
un búfer, guardan los vecinos de cada vértice como bytes, ya que hay a
lo sumo 100 vértices, y hacen el BFS sobre un arreglo simple usado como
cola. El equipo de un vértice se guarda como 1 o 2, y 0 indica un
vértice aún no alcanzado, de modo que un solo arreglo sustituye a las
marcas de visitado y a los colores. Java reúne los vecinos de un vértice
en un búfer de `n` bytes antes de copiarlos a un arreglo del tamaño
exacto: una línea enumera los vecinos de su vértice entre los otros
`n - 1` vértices, cada uno una vez, así que tiene menos de `n` entradas.
Go: 948 KB en lugar de 1480 KB, con el mismo tiempo; Java: 0.093 s en
lugar de 0.125 s y 420 KB en lugar de 748 KB.

La solución optimizada en Python analiza la entrada línea a línea,
guarda las listas de adyacencia y los lados en `bytearray` (hay a lo
sumo 100 vértices) y recorre una lista simple como cola: 0.078 s / 548 KB en lugar
de 0.093 s / 964 KB.

## Notas por lenguaje

- Rust toma cada lista con `take_while` sobre un iterador de tokens
  compartido.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1106_bfs.cpp](1106_bfs.cpp) | G++ 13.2 x64 | bfs | O(N + M) | AC | 0.015 s | 272 KB | 11279182 |
| [1106_bfs.go](1106_bfs.go) | Go 1.14 x64 | bfs | O(N + M) | AC | 0.031 s | 1480 KB | 11279183 |
| [1106_bfs.java](1106_bfs.java) | Java 1.8 | bfs | O(N + M) | AC | 0.125 s | 748 KB | 11279185 |
| [1106_bfs.py](1106_bfs.py) | Python 3.12 x64 | bfs | O(N + M) | AC | 0.093 s | 964 KB | 11279184 |
| [1106_bfs.rs](1106_bfs.rs) | Rust 1.75 x64 | bfs | O(N + M) | AC | 0.031 s | 296 KB | 11279186 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1106_bfs_optimized.go](1106_bfs_optimized.go) | Go 1.14 x64 | bfs | O(N + M) | AC | 0.031 s | 948 KB | 11303554 |
| [1106_bfs_optimized.java](1106_bfs_optimized.java) | Java 1.8 | bfs | O(N + M) | AC | 0.093 s | 420 KB | 11303555 |
| [1106_bfs_optimized.py](1106_bfs_optimized.py) | Python 3.12 x64 | bfs | O(N + M) | AC | 0.078 s | 548 KB | 11303707 |
