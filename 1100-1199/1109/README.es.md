# 1109. El menor número de aristas que tocan todos los vértices de un grafo bipartito

[Timus 1109](https://acm.timus.ru/problem.aspx?space=1&num=1109) · dificultad 249 · matching

Problema original de la Olimpiada Nacional Búlgara de Informática, primer día.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo bipartito tiene `M` vértices a la izquierda y `N` a la derecha
(`M, N ≤ 1000`) y `K` aristas, cada una entre un vértice izquierdo y uno
derecho; todo vértice tiene al menos una arista. Halla el menor número de
aristas tal que todo vértice sea extremo de al menos una arista elegida.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

`M N K` y luego `K` líneas `a b`: una arista entre el vértice izquierdo
`a` y el vértice derecho `b`. Las aristas pueden repetirse.

Las etiquetas izquierdas cumplen 1<=a<=M y las derechas 1<=b<=N.

## Salida

El menor número de aristas.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3 4
1 1
1 2
2 3
3 3
```

Salida:

```
4
```

## Solución

Los delegados son vértices bipartitos y las llamadas permitidas,
aristas. No hay vértices aislados. Un matching máximo de tamaño `q` cubre
`2q` vértices; añade una arista incidente por cada restante. Dos vértices
libres no pueden ser adyacentes, pues aumentarían el matching. Se construye
así una cobertura por aristas de tamaño `M+N−q`.

Para la cota inferior, una cobertura con `c` componentes tiene al menos
`M+N−c` aristas. Una arista de cada componente forma un matching de tamaño
`c`, así que `c≤q`. Toda cobertura tiene al menos `M+N−q`: es el óptimo.
La garantía de no tener aislados es esencial.

La base didáctica C++ usa DFS de Kuhn. Inicia cualquier matching voraz y
busca una ruta aumentante desde cada vértice izquierdo inicialmente libre,
marcando derechos por número de búsqueda. El matching inicial es máximo
en el subconjunto de izquierdos que cubre. Añadir un izquierdo libre sube
el óptimo a lo sumo uno, y una nueva ruta debe empezar en él. Si aparece,
se invierte y aumenta uno; si no, el óptimo queda igual. La inducción prueba
la solución final. Esta versión corta está comprobada en C++, sin afirmar
que puertos no probados pasen. Tiempo `O(M(V+K))`, espacio `O(V+K)`, `V=M+N`.

Las cinco fuentes anteriores con capas BFS/DFS se conservan. La ausencia
de ruta aumentante prueba máximo por diferencia simétrica. No toda ruta
elegida es la más corta: filas `[1,2,3]`, `[2,3]`, `[1]` permiten que Python
elija cinco aristas aunque exista una de tres. Para esas implementaciones
se usa la cota segura `O(L(V+K))`, con cursores de aristas y hasta
`L=min(M,N)` fases exitosas, sin asumir la cota estricta de Hopcroft–Karp
basada en rutas mínimas. Espacio `O(V+K)`.

Cada fase comienza con una búsqueda en anchura desde todos los vértices libres de la izquierda. La búsqueda en profundidad sigue capas crecientes a través de parejas y conserva un cursor por vértice. Python básico primero toma vecinos libres de forma voraz y usa una pila explícita. Las demás versiones por capas usan recursión.

El enunciado no fija una cota aparte para K. Las versiones con listas procesan los pares a medida que llegan. Si K ≤ MN, pueden guardar todos los registros. Si K > MN, una tabla de MN celdas permite guardar solo la primera aparición de cada par. Las aristas repetidas no ofrecen parejas nuevas. El grafo ocupa O(V + min(K, MN)) además de los búferes de entrada. Hay que leer los K registros.

## Soluciones optimizadas

El nuevo algoritmo guarda una máscara de vecinos por izquierdo,
orientando la parte menor como `L=min(M,N)`, y `R=max(M,N)` la otra.
Por cada nueva raíz izquierda, BFS busca una ruta alternante. Primero
interseca vecinos con los derechos libres; un acierto termina. Si no,
todos están emparejados: visita cada derecho no visto una vez, guarda
su padre izquierdo y encola su único compañero izquierdo. Caben hasta `L`
entradas. Invierte padres y matching anterior hasta la raíz libre. Sin
extremo libre no existe ruta aumentante; la inducción incremental prueba máximo.

Las aristas repetidas activan el mismo bit. Los bits sobrantes de la última palabra de cada fila quedan a cero. C++, Go y Rust usan palabras de w = 64 bits. Con B = ceil(R/w), se requieren O(K+L²B+LR) operaciones de palabra y O(LB+V) palabras de memoria. Cada búsqueda recorre a lo sumo L filas y visita hasta L vértices derechos emparejados, cada uno a lo sumo una vez. Las cotas de Python que siguen incluyen el coste de los enteros grandes.

## Notas por lenguaje

La respuesta sigue siendo la cobertura mínima de aristas M+N menos el emparejamiento máximo; no hay vértices aislados. Sean L=min(M,N), R=max(M,N). El lector de 4096 bytes conserva números incompletos y medias parejas. Construye máscaras enteras mediante OR con bits derechos precalculados; las aristas repetidas no alteran nada. BFS busca primero vecinos libres y después visita cada vértice derecho emparejado como máximo una vez por raíz; invierte el camino mediante padres. Con B=max(1,ceil(R/w)) palabras por entero, una cota conservadora es O(I+(K+LR)*B) tiempo y O((L+R)*B) almacenamiento máximo de grafo y máscaras, más entrada acotada y vectores de emparejamiento: las operaciones anchas no son constantes. Vacía la salida antes de os._exit(0) dentro de main. Mantiene el algoritmo BFS con máscaras, distinto del DFS didáctico y de la búsqueda por capas conservada.

En grafos dispersos las filas de bits pueden recorrer palabras vacías, mientras que las listas solo visitan aristas almacenadas. En estas ejecuciones C++ mejoró ambas medidas. Go ahorró memoria a igual tiempo. En Python la búsqueda con máscaras fue más rápida, pero usó más memoria que la versión con arreglos compactos. Esto no garantiza acelerar todos los grafos.

Python básico lee una pareja por línea y guarda índices en arreglos unsigned short. El grafo completo de 1000 por 1000 requiere un millón de entradas, unos 2 MB de datos, sin retener dos millones de tokens.

La versión de Rust con máscaras usa un búfer de entrada fijo y empaqueta cada fila en palabras de 64 bits. Igualó el tiempo de la versión con listas y lectura por líneas, con menos memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1109_dfs_matching.cpp](1109_dfs_matching.cpp) | G++ 13.2 x64 | dfs, matching | O(M(V+K)) | AC | 0.031 s | 504 KB | 11342294 |
| [1109_matching.go](1109_matching.go) | Go 1.14 x64 | matching | O(L(V+K)) | AC | 0.015 s | 2504 KB | 11342296 |
| [1109_matching.java](1109_matching.java) | Java 1.8 | matching | O(L(V+K)) | AC | 0.078 s | 1296 KB | 11342292 |
| [1109_matching.py](1109_matching.py) | Python 3.12 x64 | matching | O(L(V+K)) | AC | 0.109 s | 1016 KB | 11342297 |
| [1109_matching.rs](1109_matching.rs) | Rust 1.75 x64 | matching | O(L(V+K)) | AC | 0.031 s | 1292 KB | 11342319 |
| [1109_matching.cpp](1109_matching.cpp) | G++ 13.2 x64 | matching | O(L(V+K)) | AC | 0.062 s | 456 KB | 11342295 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1109_bfs_bitmask_matching_optimized.cpp](1109_bfs_bitmask_matching_optimized.cpp) | G++ 13.2 x64 | bfs, bitmask, matching | O(K+L²B+LR) | AC | 0.015 s | 284 KB | 11342291 |
| [1109_bfs_bitmask_matching_optimized.go](1109_bfs_bitmask_matching_optimized.go) | Go 1.14 x64 | bfs, bitmask, matching | O(K+L²B+LR) | AC | 0.015 s | 1240 KB | 11342326 |
| [1109_bfs_bitmask_matching_optimized.py](1109_bfs_bitmask_matching_optimized.py) | Python 3.12 x64 | bfs, bitmask, matching | O(I+(K+LR)*B) time; O((L+R)*B) peak state | AC | 0.078 s | 1240 KB | 11342386 |
| [1109_bfs_bitmask_matching_optimized.rs](1109_bfs_bitmask_matching_optimized.rs) | Rust 1.75 x64 | bfs, bitmask, matching | O(K+L²B+LR) | AC | 0.031 s | 356 KB | 11308431 |
