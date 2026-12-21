# 1403. Planificar entregas para maximizar la recompensa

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

El verificador semántico lee tokens enteros: la cantidad y exactamente esa cantidad de identificadores distintos en 1..N. El pedido j debe tener plazo al menos j. Su recompensa total debe coincidir con el óptimo, que el verificador calcula independientemente asignando los pedidos por recompensa decreciente al último día libre. La cantidad debe ocupar la primera línea. En la segunda se admite cualquier plan óptimo y se pueden variar los espacios entre identificadores.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
2 40
1 60
2 35
4 10
1 55
```

Salida:

```
3
2 1 4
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

Go procesa los pedidos por recompensa no creciente. Mantenemos un calendario óptimo que respeta todas las asignaciones voraces ya fijadas. Si hasta el plazo inclusive todos los días están fijados, el pedido actual no cabe. En otro caso elegimos el último día libre dentro del plazo. Si el pedido estaba antes, se intercambia con el ocupante de ese día, que también puede adelantarse. Si faltaba, cualquier ocupante aún está pendiente de procesar y su recompensa no es mayor. Reemplazarlo conserva la optimalidad. Un hueco vacío no exige desplazar a nadie. Así se mantiene la concordancia en cada paso. Un arreglo de predecesores con reducción del camino a la mitad localiza días libres. Cada día ocupado se enlaza al último libre anterior. Eliminar días ociosos al imprimir solo adelanta entregas.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Rust** — menos tiempo, más memoria.

## Notas por lenguaje

La planificación cuesta O(N log N) tiempo. Los pedidos, el montículo o el plan y la salida ocupan O(N) espacio. C++ escribe los resultados en flujo y Java usa StreamTokenizer y StringBuilder. Con I bytes de entrada, Python alcanza un máximo de O(N+I) al analizar los datos. Tras la conversión solo conserva los enteros para planificar con heapq. Ambas versiones de Rust mantienen la entrada, los vectores de tokens y pedidos y la salida concatenada en O(N+I) espacio. La optimización de Rust cambia la conversión decimal y conserva el algoritmo de planificación.

Go reserva diez bits para el plazo limitado a N y otros diez para el identificador, pues N ≤ 1000. Rust mantiene la selección mediante montículo y lee directamente los números decimales.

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
| [1403_dsu_greedy_optimized.go](1403_dsu_greedy_optimized.go) | Go 1.14 x64 | dsu, greedy | O(N log N) | AC | 0.031 s | 940 KB | 11344175 |
| [1403_greedy_optimized.rs](1403_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 276 KB | 11328547 |
