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

Primero `n m`, luego `m` parejas de extremos en `1..n`.
La última línea es `s f r`, todos diferentes.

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

`2034_bfs_dp_optimized.rs`. Conserva dos BFS y DP max–min solo por aristas que avanzan una capa de camino mínimo. Aristas planas u32 sustituyen vectores anidados/extremos retenidos, reutiliza un orden BFS y salida directa. Distancias de grafo conectado caben u32,MAX para no alcanzado. O(N+M) tiempo/espacio; conserva explicación sencilla.

Frente a `2034_bfs_dp.rs`: tiempo 0.078 s → 0.062 s; memoria 13112 KB → 3 448 KB.

`2034_bfs_dp_optimized.go`. Conserva dos BFS y la DP de cuello de botella por aristas que aumentan en uno la distancia desde s. En orden BFS, best[v] maximiza la mínima distancia desde r entre caminos mínimos s-v; propaga min(best[v],clearance[u]) y maximiza en u. Construye al leer arreglos planos int32 first/to/next, sin lista separada de pares ni listas anidadas de int nativo. Distancias, colas y DP usan int32, seguro con n,m<=100000; ambas BFS aún asignan sus propios arreglos. El grafo conexo define todas las distancias necesarias. Tiempo y espacio O(n+m). os.Stdin.Read/os.Stdout.Write portables y conversión entera directa usan búferes fijos de entrada y salida de 4096 bytes. Se atienden escrituras parciales antes de reutilizar el búfer de salida. Se conserva la fuente sencilla original con Accepted.

Frente a `2034_bfs_dp.go`: tiempo 0.109 s → 0.031 s; memoria 11080 KB → 5244 KB.

Tras obtener distancias desde el primer origen, el segundo BFS se fusiona con la DP de cuello de botella por capas de caminos mínimos. FIFO garantiza que al extraer un vértice sus capas predecesoras estén completas y su valor sea definitivo. Se para al extraer el destino, no al descubrirlo. Adyacencia plana, cola reutilizada y distancias compactas conservan el mismo algoritmo lineal.

- `2034_bfs_dp_optimized.cpp`: 0.031 s / 3228 KB; base `2034_bfs_dp.cpp`: 0.078 s / 6892 KB; cambio respecto a la base: tiempo -60.3%, memoria -53.2%.
- `2034_bfs_dp_optimized.py`: 0.468 s / 4072 KB; base `2034_bfs_dp.py`: 0.515 s / 28236 KB; cambio respecto a la base: tiempo -9.1%, memoria -85.6%.

## Notas por lenguaje

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia/tick prescritos con 1–10 rivales exactos; nuestra memoria bajo 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay primer puesto separado ni admisión por mejora del 30%.

Go no tiene rivales elegibles actuales, pero la tabla completa contiene uno Go 1.3. El recurso explícito al mismo lenguaje da a la versión optimizada #11328337 (0.031 s / 5244 KB) puestos 1/2 en ambas métricas; cumple por ranking ordinario, no por otra regla de mejora. La base #11293143 (0.109 s / 11080 KB) también cumple con tiempo 1/2 y memoria 2/2. Rust recurre de igual forma a un Rust 1.45: optimizado #11325553 (0.062 s / 3448 KB), tiempo 2/2 y memoria 1/2, cumple; la base #11293149 (0.078 s / 13112 KB) tiene 2/2 en ambas. Ningún recurso inventa referencia de versión exacta. Ambos Python usan la comparación obligatoria de siete rivales exactos CPython 3.12: el tercero #11208940 (0.468 s / 31196 KB) da límites de 0.53820 s y 35875.40 KB; tanto 0.515 s / 28236 KB como 0.468 s / 4072 KB cumplen ambas métricas, sin alternativa por puestos ordinarios. Java base #11309217 (0.171 s / 8272 KB) cumple por tiempo ordinario 1/48 y memoria 2/48. C++ optimizado #11309340 (0.031 s / 3228 KB) cumple ambas en 1/138; su base #11293137 (0.078 s / 6892 KB), tiempo 5/138 pero memoria 60/138, queda didáctica sin marcador de optimización. Todas las filas usan al menos 1024 KB, por lo que todas comparan memoria. Las bases didácticas preferidas son los cinco archivos 2034_bfs_dp de la tabla sencilla; se conservan todas las optimizadas distintas y observaciones emparejadas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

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
