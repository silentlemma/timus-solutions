# 1930. Una ruta con el mínimo de cambios de marcha

[Timus 1930](https://acm.timus.ru/problem.aspx?space=1&num=1930) · dificultad 162 · shortest_paths

Original problem from Ural Regional Team Programming Contest 2012 | by Grigoriy Nazarov (prepared by Bulat Zaynullin).

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada carretera se recorre en ambos sentidos. El registro a,b indica
subida de a hacia b; el sentido opuesto requiere marcha de bajada.
Hallar una ruta entre origen y destino distintos que minimice cambios
entre esas dos marchas. La primera se elige gratis. Existe una ruta.
Límites: 1,5 segundos, 64 MB.

## Entrada

La primera línea contiene enteros n,m, con 2≤n≤10000 y 1≤m≤100000. Siguen m líneas de índices enteros distintos a,b en 1..n, indicando subida a→b. No hay bucles ni carreteras múltiples para un par no ordenado. La última línea da índices enteros distintos de inicio y destino, conectados por una ruta. Otras ciudades pueden estar desconectadas y el orden numérico no codifica dirección.

## Salida

Un entero: mínimo número de cambios de marcha.

## Evaluación

Comparación exacta de un token entero.

## Ejemplos

```
6 7
1 3
3 5
6 5
1 2
4 2
4 6
5 2
1 6
```

```
1
```

```
5 5
1 4
4 3
3 1
2 4
4 5
5 2
```

```
0
```

## Solución

Crear dos estados por ciudad, ciudad y marcha actual. Un recorrido que
necesita marcha d pasa de (ciudad,g) a (vecina,d), con coste 0 si g=d
y 1 en caso contrario. Ambos estados del origen empiezan en distancia
cero, incorporando la elección inicial gratis. Sirve cualquier marcha final.

Usar BFS 0–1: una mejora de coste cero entra por delante del deque,
una de coste uno por detrás. Fijar un estado al extraerlo por primera
vez y omitir copias posteriores. Devolver al fijar un estado del destino.
La cola procesa distancias pendientes como Dijkstra: transiciones cero
conservan la distancia actual y las unitarias quedan después. Por ello,
la primera distancia fijada de cada estado es óptima.

Cada ruta real corresponde a un camino de estados con el mismo número
de cambios; cada transición de estados corresponde a una carretera
válida, quizá precedida de un cambio. Los dos estados iniciales gratis
representan ambas primeras marchas. Así, la mínima distancia expandida
es exactamente la respuesta, alcanzada por el primer destino fijado.

El grafo expandido tiene 2n estados y 4m arcos de recorrido. Cada estado asentado escanea la adyacencia de su ciudad una vez; se omiten duplicados y las mejoras se cargan a arcos. Trabajo y espacio del grafo son O(n+m). Con I bytes físicos de entrada, el tiempo completo es O(I+n+m); las lecturas completas retienen además O(I) almacenamiento.

Menos carreteras no implica menos cambios. Separar las dos marchas
de cada ciudad: llegadas igualmente baratas en marchas distintas no
son intercambiables. No cobrar la primera marcha ni imponer subida
inicial. Interpretar cada sentido por separado: el segundo ejemplo
contiene un ciclo dirigido. No deducir alturas a partir de identificadores.
Solo se garantiza conexión entre origen y destino, no de todo el grafo.

## Soluciones optimizadas

C++ y Go conservan el grafo y 0–1 BFS de dos marchas, sustituyendo entrada formateada por lectores recargables de cuatro KiB. Java usa lectura primitiva BufferedInputStream y anillo int en lugar de Integer de ArrayDeque. Con A=2m entradas hay2A arcos dirigidos de relajación; cada estado asentado los recorre una vez, con un máximo total2+2A inserciones. Capacidad2A+3 deja una casilla libre incluso bajo esa cota conservadora.

Python/Rust compactos guardan destinos2·city+gear en arreglos sin signo de dieciséis bits, máximo 19999. array("H") y Vec<u16> reducen representación y ambos rellenan bloques acotados de cuatro KiB sin guardar todo el texto. Python también admite tokens partidos entre bloques. Todos conservan marcas de asentado para omitir duplicados y terminan en el primer destino asentado.

C++/Go mejoran ambas métricas; Java mejora tiempo pero usa más memoria registrada; Python/Rust tienen igual tiempo mostrado y menor memoria. Cada fila optimizada aporta una ventaja sin requisito adicional porcentual. Se conservan bases y comentarios útiles; compiladores y pares exactos figuran solo en tablas.

## Notas por lenguaje

Hay dos entradas compactas por carretera y cuatro arcos dirigidos al expandir las dos marchas de llegada. Un camino simple tiene menos de2n arcos de coste como máximo1, así que2n es infinito seguro y las distancias caben en enteros de 32 bits con signo. Java básico usa StreamTokenizer y ArrayDeque; Go usa dos pilas y transfiere cada entrada diferida una vez. C++/Rust usan deques estándar y Python deque con bytearray de marcas.

Sea I el número de bytes físicos de entrada, incluidos separadores. El núcleo cuestaO(n+m), el procesamiento completoO(I+n+m). Python/Rust básicos conservan entrada completa y necesitan espacio máximoO(I+n+m); los demás retienen grafo/colaO(n+m) más búferes acotados. No hay secuencia pregenerada.

Las cinco familias tienen fuentes aptas según los [criterios compartidos](../../RATING_CRITERIA.md), ignorando memoria solo estrictamente bajo 1024 KB. `tests/test_gears.py` verifica referencias guardadas con arcos explícitos de cambio de marcha de coste1, carreteras de misma marcha de coste0 y Dijkstra con montículo, en vez de transiciones combinadas y deque0–1. Las suites completas ejecutan también todos los casos de estrés generados.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1930_shortest_paths.cpp](1930_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.046 s | 1936 KB | 11291679 |
| [1930_shortest_paths.go](1930_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.093 s | 6744 KB | 11291681 |
| [1930_shortest_paths.java](1930_shortest_paths.java) | Java 1.8 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.125 s | 2536 KB | 11307200 |
| [1930_shortest_paths.py](1930_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(I+n+m) time; O(I+n+m) space | AC | 0.187 s | 19520 KB | 11291686 |
| [1930_shortest_paths.rs](1930_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(I+n+m) time; O(I+n+m) space | AC | 0.015 s | 4468 KB | 11291694 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1930_shortest_paths_optimized.cpp](1930_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.015 s | 1688 KB | 11307202 |
| [1930_shortest_paths_optimized.go](1930_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.031 s | 5388 KB | 11307203 |
| [1930_shortest_paths_optimized.java](1930_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.078 s | 3464 KB | 11307206 |
| [1930_shortest_paths_optimized.py](1930_shortest_paths_optimized.py) | Python 3.12 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.187 s | 2356 KB | 11307205 |
| [1930_shortest_paths_optimized.rs](1930_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.015 s | 1384 KB | 11307204 |
