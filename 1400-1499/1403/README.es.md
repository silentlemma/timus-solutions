# 1403. El mensajero

[Timus 1403](https://acm.timus.ru/problem.aspx?space=1&num=1403) · dificultad 349 · greedy

Problema original de Nikita Rybak, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de N ≤ 1000 pedidos tarda un día en entregarse y tiene un
plazo y una recompensa; un pedido atrasado no da nada y no debe
entregarse. Hay que elegir los pedidos y su orden de entrega para la
mayor recompensa total.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N (1 ≤ N ≤ 1000) y luego el plazo y la recompensa enteros de cada pedido,
ambos en 1..100000.

## Salida

Imprime el número de pedidos entregados en la primera línea y sus identificadores en orden de entrega en la segunda. Los identificadores son 1..N en orden de entrada. Se entrega uno al día empezando en el día 1, sin retrasos. Se acepta cualquier plan de recompensa total máxima.

## Comprobación

El verificador semántico lee tokens enteros: la cantidad y exactamente esa cantidad de identificadores distintos en 1..N. El pedido j debe tener plazo al menos j. Su recompensa total debe coincidir con el óptimo, que el verificador calcula independientemente asignando los pedidos por recompensa decreciente al último día libre. Se permiten otros planes óptimos y distintos separadores blancos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1 17
5 15
2 10
2 11
```

Salida:

```
3
1 4 2
```

## Solución

Un conjunto de pedidos se puede entregar a tiempo justo cuando, ordenado
por plazo, el k-ésimo vence el día k o más tarde. Así que se recorren
los pedidos por plazo y los elegidos se guardan en un montículo de
mínimos por recompensa: se añade cada pedido y, cuando el montículo
tiene más pedidos de los que su plazo permite, se descarta el más
barato. Cada paso conserva el mejor conjunto factible de los pedidos
vistos, porque siempre cede el sitio la recompensa más pequeña. Los
pedidos que quedan, ordenados por plazo, son el plan. `O(N log N)`.

Detalles a tener en cuenta:

- los plazos pueden ser mucho mayores que N, hasta 100000; no se debe usar
  un plazo sin limitar como índice de un arreglo de N elementos (prueba 06);
- si todos los pedidos vencen el primer día, solo se entrega la mayor
  recompensa (prueba 07).

Las respuestas se compararon con una búsqueda sobre todos los
subconjuntos en 1000 casos pequeños aleatorios. Las pruebas se juzgan con
un verificador que halla el mejor total de otra forma, colocando los
pedidos más valiosos en los últimos días libres.

## Soluciones optimizadas

Go visita los pedidos por recompensa decreciente y coloca cada uno en el último día libre hasta su fecha límite. Si un plan óptimo usaba un día anterior para ese pedido, el pedido desplazado puede ocupar ese día anterior. Si el plan no lo incluía, puede sustituir al ocupante sin reducir la recompensa. Un vector de predecesores con compresión de caminos encuentra el día libre y lo enlaza a su predecesor tras ocuparlo.

El conjunto rápido reutiliza las bases válidas C++, Java y Python y usa archivos optimizados separados para Go y Rust. Rust sencillo se conserva para enseñanza: sus 0.046 s superan el límite efectivo de 0.031 s del único rival. Rust optimizado #11328547, 0.015 s / 276 KB, cumple. No se duplican fuentes idénticos.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1403_greedy_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328547 (Rust 1.75 x64): **0.015 s / 276 KB**. Comparación archivada: `1403_greedy.rs` (Rust 1.75 x64) — 0.046 s / 268 KB (#11286037).

## Notas por lenguaje

Todas las variantes usan O(N log N) tiempo y O(N) espacio auxiliar para pedidos, montículo/plan y salida. Python/Rust con lectura completa conservan además I bytes de entrada, total O(N+I). C++ transmite números, Java usa StreamTokenizer y StringBuilder, Python heapq y todos los tokens; ambas versiones Rust conservan entrada, vectores de tokens/pedidos y salida unida. Rust optimizado cambia la conversión decimal, no la planificación.

Go optimizado limita los plazos a N y empaqueta recompensa, plazo e identificador desde 1 en un int de 64 bits; los dos últimos campos ocupan 10 bits cada uno con N≤1000. Dos arreglos uint16 guardan predecesores e identificadores asignados. La ordenación de enteros sustituye objetos de pedidos y el montículo general; E/S con búfer y almacenamiento decimal reutilizable evitan la salida completa unida. Accepted emparejados: 0.031 s / 936 KB frente a la base 0.031 s / 1348 KB; mismo tiempo observado, 30.56% menos memoria. Es una medida histórica, no otra regla de admisión.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB. Cumplen C++ tiempo 1/58, Java tiempo 5/26 y memoria 10/26, Python tiempo 2/19 en la caché. Go tiene un rival exacto: la versión optimizada de 936 KB sólo compara tiempo y cumple 0.046 s; la base de 1348 KB incumple memoria 1269.60 KB. Rust sólo compara tiempo: optimizado 0.015 s cumple 0.031 s, sencillo 0.046 s no. Se excluyen rivales menores de 0.015 s y sólo nuestros tiempos usan suelo; no hay excepción separada de primer puesto o mejora.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1403_greedy.cpp](1403_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 228 KB | 11286033 |
| [1403_greedy.go](1403_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1348 KB | 11286034 |
| [1403_greedy.java](1403_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.140 s | 2860 KB | 11286036 |
| [1403_greedy.py](1403_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 812 KB | 11286035 |
| [1403_greedy.rs](1403_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.046 s | 268 KB | 11286037 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1403_dsu_greedy.go](1403_dsu_greedy.go) | Go 1.14 x64 | dsu, greedy | O(N log N) | AC | 0.031 s | 936 KB | 11310421 |
| [1403_greedy_optimized.rs](1403_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 276 KB | 11328547 |
