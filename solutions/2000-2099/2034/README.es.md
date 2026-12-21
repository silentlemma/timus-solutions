# 2034. El mayor cuello de botella entre rutas mínimas

[Timus 2034](https://acm.timus.ru/problem.aspx?space=1&num=2034) · dificultad 283 · bfs, dp

Problema original de Oleg Merkurev, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo simple no dirigido y conexo tiene aristas de longitud uno y
tres vértices distintos `s,f,r`. Solo puede elegirse un camino mínimo de
`s` a `f`. Su puntuación es la menor distancia desde `r` a cualquier
vértice del camino, incluidos ambos extremos. Maximiza esa puntuación
entre todos los caminos mínimos. Las distancias desde `r` usan todo el
grafo; un rodeo más largo no es admisible.

Límites: `3 ≤ n ≤ 100000`, `2 ≤ m ≤ 100000`, sin bucles ni aristas repetidas,
grafo conexo; 1 segundo, 64 MB.

## Entrada

La primera línea contiene n y m. Cada una de las m líneas siguientes da dos extremos de una arista entre 1 y n. La última contiene tres vértices distintos s, f y r en ese orden.

## Salida

Un entero: la máxima puntuación entre rutas mínimas. Cero es válido si todas
pasan por `r`. Los extremos `s` y `f` también pueden ser el vértice más cercano.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
8 8
1 2
2 3
3 8
1 5
5 6
6 8
2 7
7 4
1 8 7
```

```
2
```

## Solución

Un BFS desde `s` obtiene `ds` y el orden de visita; otro desde `r` obtiene `dr`.
Usa la transición `u→v` solo si `ds[v]=ds[u]+1`. Estas aristas forman un grafo
acíclico ordenado por capas BFS. Sea `best[v]` el mayor mínimo de `dr` entre
los caminos mínimos de `s` a `v`. Inicializa `best[s]=dr[s]` y los demás `-1`.
Recorre el orden del primer BFS y actualiza cada transición válida con
`best[v]=max(best[v],min(best[u],dr[v]))`. La respuesta es `best[f]`.

### Corrección

Todo prefijo de una ruta mínima es mínimo: reemplazar uno más largo
acortaría la ruta completa. Por ello cada arista aumenta `ds`
exactamente uno. A la inversa, un camino `s-f` de tales aristas tiene
longitud `ds[f]` y es mínimo. La base incluye el inicio. Toda ruta
mínima a `v` acaba en algún `u` de la capa anterior; su puntuación es el
mínimo de la del prefijo y `dr[v]`. Este mínimo es monótono respecto al
prefijo: basta conservar el mejor en cada `u`. El máximo sobre todos los
predecesores produce exactamente `best[v]`. El orden BFS los procesa
primero, demostrando el resultado por inducción.

También pueden procesarse vértices fuera de todas las rutas mínimas `s-f`.
Si su contribución alcanza `f` por capas crecientes, la ruta completa sigue
teniendo longitud `ds[f]` y es válida; si no, no puede afectar la respuesta.

El ejemplo tiene dos rutas mínimas de tres aristas: 1-2-3-8 tiene distancia mínima 1 desde el origen 7, alcanzada en 2. La ruta 1-5-6-8 tiene distancias 2,3,4,3 y puntuación 2. Ninguna ruta puede superar 2 porque el propio inicio está a distancia 2 de 7. Por tanto, la respuesta es 2.

Dos BFS y un recorrido de aristas cuestan `O(n+m)`. Adyacencia, distancias,
orden y programación dinámica ocupan `O(n+m)` memoria.

Trampas:

- Toma primero el mínimo por vértices de cada ruta y después el máximo
  por rutas.
- Avanza exactamente una capa BFS por transición.
- Usa distancias desde `r` en todo el grafo e incluye `s` y `f`.
- Cero es válido si `r` es inevitable en las rutas mínimas.
- Un rodeo seguro pero más largo queda excluido.

## Soluciones optimizadas

C++ y Python calculan primero las distancias desde r. Durante la BFS desde el inicio propagan el mejor margen solo de la capa d a la d+1. Otro padre puede mejorarlo tras el descubrimiento. Al retirar el destino de la cola ya se han procesado todos sus padres. Go y Rust completan ambas búsquedas y luego calculan la DP por separado en orden BFS sobre las mismas aristas entre capas.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Las versiones optimizadas de C++, Go, Python y Rust almacenan enlaces en arreglos planos. Python usa arreglos compactos de enteros. Disminuye la sobrecarga de objetos y se mantienen O(n+m) tiempo y espacio. Java conserva la versión básica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2034_bfs_dp.cpp](2034_bfs_dp.cpp) | G++ 13.2 x64 | bfs, dp | O(n+m) | AC | 0.078 s | 6892 KB | 11293137 |
| [2034_bfs_dp.go](2034_bfs_dp.go) | Go 1.14 x64 | bfs, dp | O(n+m) | AC | 0.109 s | 11080 KB | 11293143 |
| [2034_bfs_dp.java](2034_bfs_dp.java) | Java 1.8 | bfs, dp | O(n+m) | AC | 0.171 s | 8272 KB | 11309217 |
| [2034_bfs_dp.py](2034_bfs_dp.py) | Python 3.12 x64 | bfs, dp | O(n+m) | AC | 0.515 s | 28236 KB | 11293145 |
| [2034_bfs_dp.rs](2034_bfs_dp.rs) | Rust 1.75 x64 | bfs, dp | O(n+m) | AC | 0.078 s | 13112 KB | 11293149 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2034_bfs_dp_optimized.cpp](2034_bfs_dp_optimized.cpp) | G++ 13.2 x64 | bfs, dp | O(N+M) | AC | 0.031 s | 3228 KB | 11309340 |
| [2034_bfs_dp_optimized.py](2034_bfs_dp_optimized.py) | Python 3.12 x64 | bfs, dp | O(N+M) | AC | 0.468 s | 4072 KB | 11309323 |
| [2034_bfs_dp_optimized.go](2034_bfs_dp_optimized.go) | Go 1.14 x64 | bfs, dp | O(n+m) | AC | 0.031 s | 5244 KB | 11328337 |
| [2034_bfs_dp_optimized.rs](2034_bfs_dp_optimized.rs) | Rust 1.75 x64 | bfs, dp | O(N+M) time; O(N+M) space | AC | 0.062 s | 3448 KB | 11325553 |
