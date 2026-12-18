# 1112. Conservar el mayor número de segmentos sin puntos interiores comunes

[Timus 1112](https://acm.timus.ru/problem.aspx?space=1&num=1112) · dificultad 165 · greedy

Problema original de la Olimpiada Nacional Búlgara de Informática, segundo día.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N` segmentos en una recta (`1 ≤ N ≤ 99`), el segmento `i` va de
`A_i` a `B_i` con enteros `−999 ≤ A_i < B_i ≤ 999`. Quita los menos
segmentos posibles para que ningún par de los que quedan comparta un punto
interior; los extremos pueden tocarse. Imprime los segmentos que quedan.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas `A_i B_i`.

## Salida

El número `P` de segmentos conservados y luego `P` líneas `A B` en orden
creciente de los extremos izquierdos. Se acepta cualquier respuesta
óptima.

## Evaluación

La cantidad ocupa su propia primera línea; cada segmento elegido ocupa una línea posterior con un solo espacio entre sus coordenadas.

Se acepta cualquier respuesta óptima. El comprobador calcula el mayor
número posible de segmentos con una programación dinámica cuadrática y
verifica que la salida conserva esa cantidad, los toma de la entrada, los
lista por su extremo izquierdo y no tiene dos que se solapen.

## Ejemplos

Input:

```
6
-4 -1
-2 2
-1 1
1 4
4 7
-4 7
```

Output:

```
4
-4 -1
-1 1
1 4
4 7
```

## Solución

Ordena por extremo derecho creciente y elige un segmento si empieza no antes del último extremo elegido. Sustituir el primer segmento de cualquier óptimo por el que termina primero no impide ninguno posterior. Repetir el intercambio sobre el sufijo demuestra cardinalidad máxima. La longitud positiva y los interiores disjuntos hacen que también crezcan estrictamente los extremos izquierdos. Se permite tocar extremos; segmentos repetidos o anidados no pueden elegirse juntos.

El ejemplo propio conserva los cuatro segmentos consecutivos de −4 a 7 y descarta el que cruza y el que abarca todo. Elegir solo por inicio más temprano o menor longitud no tiene esa garantía de intercambio.

Ordenar por comparaciones cuesta O(N log(N+1)); las bases guardan O(N) segmentos y una lista elegida separada. La ordenación de objetos Java legible tiene esa cota de peor caso; Java compacto usa inserción, O(N²) tiempo y O(N) arreglos. Con I bytes físicos de entrada, el tiempo completo añade O(I). Python/Rust legibles retienen la entrada, usando O(I+N); C++/Go/Java emplean búfer de entrada acotado y O(N) almacenamiento. La salida reunida usa O(N), pues los extremos tienen anchura acotada.

## Soluciones optimizadas

C++ guarda hasta 99 pares en un arreglo fijo y compacta los elegidos en el prefijo ya recorrido. Go codifica cada extremo desplazado en once bits, ordena claves por extremo derecho y luego izquierdo mediante heapsort in situ y compacta el mismo arreglo. Los valores desplazados están en 0..1998 y cada clave cabe en uint32. Una escritura elegida nunca alcanza una posición no visitada. El lector decimal usa un búfer recargable de 256 bytes; como máximo hay 99 líneas de diez bytes y tres bytes de cantidad, que caben en el búfer de salida de 1024 bytes. Sustituye reflexión y formato general conservando O(N log(N+1)) de peor caso y arreglos máximos fijos.

Java usa arreglos primitivos, entrada recargable e inserción; su cota cuadrática es deliberada para N≤99 y el par medido mejora ambos costes. C++ y Go igualan el tiempo básico mostrado y reducen memoria registrada. Los adaptadores Python/Rust más lentos del mismo método voraz se conservan privados con comentarios completos y recibos exactos; sus bases legibles ya cumplen. Permanecen las cinco bases.

## Notas por lenguaje

Las cinco familias tienen cobertura apta con fuentes coincidentes según los [criterios compartidos](../../RATING_CRITERIA.md). Solo se excluye memoria estrictamente bajo 1024 KB. Cada tiempo y memoria proceden del mismo Accepted, sin combinar ejecuciones. Una base apta no requiere copia optimizada. No hay secuencia pregenerada.

`tests/checker.py` valida multiplicidad de entrada, orden, interiores disjuntos y cardinalidad máxima con DP cuadrática independiente de cadenas. `tests/test_subsets.py` también enumera subconjuntos pequeños válidos, comprueba respuestas guardadas y rechaza salida candidata incorrecta. Las pruebas completas cubren cantidad máxima, límites de coordenadas, anidamiento, repeticiones y cadenas que se tocan, con las versiones de compilador indicadas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1112_greedy.cpp](1112_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 192 KB | 11279212 |
| [1112_greedy.go](1112_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.015 s | 1156 KB | 11279213 |
| [1112_greedy.java](1112_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.156 s | 3944 KB | 11279215 |
| [1112_greedy.py](1112_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 460 KB | 11279214 |
| [1112_greedy.rs](1112_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 232 KB | 11279216 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1112_greedy_optimized.cpp](1112_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 112 KB | 11307228 |
| [1112_greedy_optimized.java](1112_greedy_optimized.java) | Java 1.8 | greedy | O(N²) | AC | 0.093 s | 416 KB | 11307227 |
| [1112_greedy_optimized.go](1112_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.015 s | 300 KB | 11341158 |

