# 1218. Qué jedi puede ganar el torneo

[Timus 1218](https://acm.timus.ru/problem.aspx?space=1&num=1218) · dificultad 323 · graphs

Problema original de Leonid Volkov, del séptimo concurso universitario de programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de los `N ≤ 200` jedi tiene tres parámetros, y en cada
parámetro todos los valores son distintos. De dos jedi gana el combate el
que es más fuerte en al menos dos parámetros, y el perdedor deja el
torneo. Hay que listar, en el orden de la entrada, a cada jedi para el
que algún calendario de combates deja a ese jedi como el último en pie.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene entero positivo `1 ≤ N ≤ 200`. Cada una de las N siguientes da un nombre no vacío de hasta 30 letras latinas minúsculas/mayúsculas y tres parámetros enteros en `[−100000, 100000]`. En cada parámetro todos los participantes tienen valores distintos. Mayor es más fuerte; se conservan nombres y orden de entrada al imprimir.

## Salida

Los posibles ganadores, uno por línea, en el orden de la entrada.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
Cedar 30 10 20
Dune 0 0 0
ash 20 30 10
Birch 10 20 30
```

Salida:

```
Cedar
ash
Birch
```

## Solución

Cada pareja tiene exactamente un ganador, así que la relación «vence a»
es un grafo de torneo. Un jedi puede ganar el torneo exactamente cuando
desde ese jedi se llega a todos los demás por cadenas de victorias.

Si se llega a todos, se toma un árbol de esas cadenas con raíz en el
candidato y se juegan los combates desde las hojas hacia arriba: cada jedi
se enfrenta al que está justo encima en el árbol, que gana ese combate, hasta que
solo queda el candidato. Si a algunos no se llega, nadie alcanzable puede
vencer a ninguno de ellos, así que el último de ellos nunca puede ser
eliminado por el lado del candidato.

Por eso se calcula el cierre transitivo de «vence a» con el algoritmo de
Warshall y se imprime cada jedi que alcanza a todos los demás. `O(N³)`.

Detalles a tener en cuenta:

- un único jedi gana por defecto;
- en un anillo de tres, cualquiera de ellos puede ganar, como muestra el
  ejemplo;
- la salida conserva el orden de la entrada, no un orden de fuerza.

Las respuestas se compararon con una solución escrita aparte en 200
torneos aleatorios y en todas las pruebas.

Sean A≤30 la longitud máxima del nombre e I los bytes de entrada. Los cierres ordinarios C++/Go/Java/Rust guardan `O(N²)` entradas y nombres/parámetros `O(N A)`; C++ `vector<bool>` empaqueta bits, los demás guardan entradas booleanas. Rust retiene todo el String de entrada y el parser optimizado no cambia esto: añade `O(I)`; clonar una fila necesita `O(N)` temporal. Python retiene entrada separada, nombres, parámetros y N enteros de bits: almacenamiento ordinario `O(I + N A)` más `O(N²)` bits y cabeceras de enteros largos. Una operación de fila Python no es constante para N arbitrario: con w bits por limb, el cierre hace `O(N² ceil(N/w))` trabajo de limbs más construcción de pares; la cota cúbica es conservadora. Java optimizado conserva la matriz pese a su lector rápido acotado. BFS C++/Go evita matriz: `O(N²)` comparaciones y espacio lógico `O(N A)`. Sus arrays reales se reservan para M=200, con salida de todos los nombres en Go, `O(M A + B)` incluso con N pequeño, B búfer de entrada.

## Soluciones optimizadas

C++ y Go buscan primero un jedi que alcance a todos. Mantienen un candidato y lo sustituyen solo si el siguiente jedi lo vence. El ganador de esa comparación alcanza a todos los ya vistos. Después ejecutan una búsqueda en anchura desde el candidato por las aristas invertidas. Cada jedi encontrado alcanza al candidato y por tanto a todos los demás. Se calculan las aristas según se necesitan, con tiempo O(N²) y espacio O(N). Go usa vectores fijos, parámetros de 32 bits y entradas de cola de un byte, con una sola escritura almacenada en búfer para los nombres.

Java lee con un búfer de bytes de tamaño fijo. Rust interpreta directamente los dígitos decimales. Ambos conservan el algoritmo básico.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, más memoria.

## Notas por lenguaje

Python empaqueta cada fila del cierre en un entero y combina mediante OR con el coste de limbs indicado. C++ usa vectores booleanos empaquetados; Go/Java/Rust, matrices booleanas. Son representaciones del cierre sencillo. BFS calcula aristas a demanda y no guarda matriz.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1218_graphs.cpp](1218_graphs.cpp) | G++ 13.2 x64 | graphs | O(N³) | AC | 0.031 s | 424 KB | 11283678 |
| [1218_graphs.go](1218_graphs.go) | Go 1.14 x64 | graphs | O(N³) | AC | 0.031 s | 1188 KB | 11283679 |
| [1218_graphs.java](1218_graphs.java) | Java 1.8 | graphs | O(N³) | AC | 0.171 s | 2196 KB | 11283681 |
| [1218_graphs.py](1218_graphs.py) | Python 3.12 x64 | graphs | O(N² ceil(N/w)) limb work; see storage | AC | 0.109 s | 520 KB | 11283680 |
| [1218_graphs.rs](1218_graphs.rs) | Rust 1.75 x64 | graphs | O(N³) | AC | 0.046 s | 288 KB | 11283682 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1218_bfs_optimized.cpp](1218_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(N²) | AC | 0.015 s | 112 KB | 11310617 |
| [1218_bfs_optimized.go](1218_bfs_optimized.go) | Go 1.14 x64 | bfs | O(N²) | AC | 0.015 s | 804 KB | 11310879 |
| [1218_graphs_optimized.java](1218_graphs_optimized.java) | Java 1.8 | graphs | O(N³) | AC | 0.109 s | 656 KB | 11324794 |
| [1218_graphs_optimized.rs](1218_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N³) | AC | 0.015 s | 292 KB | 11328524 |
