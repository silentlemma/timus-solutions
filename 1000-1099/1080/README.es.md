# 1080. Colorear un mapa con dos colores

[Timus 1080](https://acm.timus.ru/problem.aspx?space=1&num=1080) · dificultad 186 · bfs, graphs, dsu

Problema original de Emil Kelevedzhiev, del Torneo de Informática del Festival Matemático de Invierno, Varna 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un mapa tiene `N` países (`0 < N < 99`); desde cualquier país se llega a
cualquier otro cruzando fronteras. Colorea los países de rojo (0) y azul
(1) de modo que los vecinos siempre difieran, con el país 1 en rojo.
Imprime los colores como una cadena de cifras, o `-1` si no se puede.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas: la línea `i` lista los vecinos del país `i` con
números mayores y termina en 0.

## Salida

Escribe una línea de N dígitos sin separadores. El dígito i indica el color del país i. Si es imposible, escribe `-1`.

## Evaluación

Se comparan tokens. La conectividad y el color inicial fijado hacen única la respuesta válida. Hay pruebas con un solo país, ciclos pares e impares, un camino de 98 países y un grafo bipartito completo.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3 0
3 4 0
0
0
```

Salida:

```
0011
```

## Solución

Se guarda cada una de las E fronteras en ambos sentidos. El recorrido BFS parte del país 1 con el color 0 y asigna el color opuesto a cada vecino nuevo. El camino desde 1 fuerza cada color. Una arista con extremos del mismo color demuestra que no hay solución. En otro caso se satisfacen todas las aristas y la conectividad garantiza que todos reciban color. Tiempo y espacio de O(N + E).

## Soluciones optimizadas

C++, Go y Java pueden procesar las fronteras al leerlas. La estructura de conjuntos disjuntos guarda el XOR de cada color con el de su padre. La compresión de caminos acumula los bits y deja cada uno relativo a la raíz. En un mismo conjunto los extremos deben tener bits distintos. Si las raíces difieren, se enlaza el árbol menor al mayor con paridad `p[u] XOR p[v] XOR 1`. Al final se aplica XOR a cada bit relativo a la raíz con el del país 1. La unión por tamaño y la compresión de caminos dan tiempo total amortizado O((N+E) α(N)) y espacio O(N).

El segundo BFS de Rust usa E/S nativa con búfer y conserva las cotas O(N + E).

## Notas por lenguaje

Al aplicar el mínimo de 0,015 s, C++ y Go consumen menos memoria a igual tiempo. Java y Rust registran menos tiempo y memoria, aunque un solo salto del temporizador no demuestra una mejora estable. El BFS de Python ya cumple el objetivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1080_bfs.cpp](1080_bfs.cpp) | G++ 13.2 x64 | bfs | O(N + E) | AC | 0.001 s | 284 KB | 11279001 |
| [1080_bfs.go](1080_bfs.go) | Go 1.14 x64 | bfs | O(N + E) | AC | 0.031 s | 1364 KB | 11279002 |
| [1080_bfs.java](1080_bfs.java) | Java 1.8 | bfs | O(N + E) | AC | 0.125 s | 5556 KB | 11279004 |
| [1080_bfs.py](1080_bfs.py) | Python 3.12 x64 | bfs | O(N + E) | AC | 0.078 s | 816 KB | 11279003 |
| [1080_bfs.rs](1080_bfs.rs) | Rust 1.75 x64 | bfs | O(N + E) | AC | 0.031 s | 296 KB | 11279005 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1080_dsu_optimized.cpp](1080_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N+E) α(N)) | AC | 0.015 s | 104 KB | 11308353 |
| [1080_dsu_optimized.java](1080_dsu_optimized.java) | Java 1.8 | dsu | O((N+E) α(N)) | AC | 0.078 s | 348 KB | 11308358 |
| [1080_dsu_optimized.go](1080_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N+E) α(N)) | AC | 0.031 s | 780 KB | 11309360 |
| [1080_implementation_parsing_optimized.rs](1080_implementation_parsing_optimized.rs) | Rust 1.75 x64 | bfs, parsing | O(N + E) | AC | 0.015 s | 176 KB | 11331107 |
