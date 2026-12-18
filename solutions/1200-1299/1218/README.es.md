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

La caché de fuentes exactos y los [criterios compartidos](../../RATING_CRITERIA.md) confirman Go/Python sencillos, C++/Java/Rust optimizados y BFS Go. C++/Java/Rust sencillos fallan sus comparaciones y quedan didácticos sin estrella. Java rápido es #11324794 con 0.109 s / 656 KB; Rust rápido, #11328524 con 0.015 s / 292 KB, no la base #11283682 de 0.046 s / 288 KB. Menos memoria no mejora admisión si ambos están bajo 1024 KB y solo cuenta tiempo. Go sencillo exige ambas y grupo del mismo lenguaje; Rust usa referencia de compilador exacto. Se conservan versiones significativas sin copias idénticas.

`1218_graphs_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1218_graphs.java`: tiempo 0.171 s → 0.109 s; memoria 2196 KB → 656 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1218_graphs_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328524 (Rust 1.75 x64): **0.015 s / 292 KB**. Comparación archivada: `1218_graphs.rs` (Rust 1.75 x64) — 0.046 s / 288 KB (#11283682).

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
| [1218_bfs.cpp](1218_bfs.cpp) | G++ 13.2 x64 | bfs | O(N²) | AC | 0.015 s | 112 KB | 11310617 |
| [1218_bfs.go](1218_bfs.go) | Go 1.14 x64 | bfs | O(N²) | AC | 0.015 s | 804 KB | 11310879 |
| [1218_graphs_optimized.java](1218_graphs_optimized.java) | Java 1.8 | graphs | O(N³) | AC | 0.109 s | 656 KB | 11324794 |
| [1218_graphs_optimized.rs](1218_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N³) | AC | 0.015 s | 292 KB | 11328524 |
