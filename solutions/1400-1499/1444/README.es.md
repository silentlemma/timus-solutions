# 1444. Una cadena poligonal simple por el máximo número de puntos

[Timus 1444](https://acm.timus.ru/problem.aspx?space=1&num=1444) · dificultad 262 · geometry

Problema original de Ekaterina Vasilyeva (idea y texto) y Alexander Mironenko, Alexey Lakhtin y Den Raskovalov (programación), del Décimo Campeonato Universitario de Programación por Equipos de los Urales, 24–25 de marzo de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan N puntos distintos de coordenadas enteras entre −1000 y 1000 inclusive (3 ≤ N ≤ 30000), no todos colineales. Elige una secuencia de K índices diferentes que empiece por 1. Une puntos consecutivos con segmentos. Los segmentos no adyacentes deben ser disjuntos y los adyacentes solo pueden coincidir en su extremo común. Maximiza K.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. Cada una de las N líneas siguientes da las coordenadas enteras x y de un punto, en orden de índice.

## Salida

Escribe el máximo K en la primera línea y luego los K índices en orden de recorrido, uno por línea. Se acepta cualquier cadena óptima.

## Evaluación

El recorrido debe empezar en el punto 1 y visitar los N puntos exactamente una vez. Se acepta cualquier orden así obtenido sin contactos ni cruces del camino consigo mismo.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
0 0
3 5
4 0
0 3
5 2
```

Salida:

```
5
1
3
5
2
4
```

## Solución

Se pueden visitar los N puntos. Agrupa los puntos del 2 al N por su dirección desde el punto 1. Ordena los rayos por ángulo con semiplanos y productos vectoriales enteros. En cada rayo avanza del punto más cercano al más lejano. Así se evitan retrocesos y no hay otros vértices en el interior del primer segmento.

Si dos rayos consecutivos dejan un hueco de al menos media vuelta, empieza justo después de ese hueco. Dos huecos así implicarían colinealidad. En otro caso empieza en cualquier límite entre grupos. El interior de cada segmento que enlaza rayos distintos queda en un sector abierto diferente de menos de media vuelta. Los sectores son disjuntos y ningún enlace toca otros rayos ni pasa por el punto 1. La cadena es simple y alcanza K = N en tiempo O(N log N).

Las bases usan espacio auxiliar O(N) para registros de puntos/direcciones, índices ordenados, posible salida acumulada y espacio de ordenación. Lectores de toda la entrada retienen además I bytes; no se construye matriz de intersecciones por pares.

No dividas los grupos de un mismo rayo aunque todos los huecos sean pequeños (prueba 06). Los casos 03, 06 y gen2 cubren puntos en un mismo rayo, 03 y 09 un hueco de media vuelta y 04, gen3 y gen4 un origen en una esquina.

## Soluciones optimizadas

Se ordenan claves enteras exactas de dirección, evitando productos cruzados repetidos. Un parámetro racional basado en la longitud Manhattan es monótono alrededor del origen. La cota de coordenadas garantiza una separación mínima entre fracciones distintas, por lo que escalar y truncar no fusiona direcciones. La clave incluye rango angular, distancia Manhattan |dx|+|dy| e índice; los puntos del mismo rayo siguen de cerca a lejos. El hueco angular determina el mismo corte cíclico de la prueba simple, sin ángulos de coma flotante.

Sea d = |x|+|y| para el desplazamiento desde el primer punto. En la mitad superior desde el semieje x positivo se usa 1−x/d. En la inferior desde el semieje negativo se usa 3+x/d. El parámetro crece de 0 a 4 en una vuelta y los rayos opuestos difieren en 2 módulo 4. Los denominadores son como máximo 4000, así que los valores distintos difieren al menos en 1/4000². Multiplicar por 4000² y redondear hacia abajo conserva el orden estricto y separa los rangos opuestos exactamente en 2·4000². Bastan 12 bits para la distancia, 15 para el índice y 53 para la clave completa. Las claves ocupan O(N). Ordenar cuesta O(N log N), con una salvedad en Java 8. La ordenación de arreglos primitivos de tipo long tarda O(N log N) en promedio y puede tardar O(N²) en el peor caso.

## Notas por lenguaje

C++ y Rust usan búferes de entrada y salida de tamaño fijo. Python construye las claves dentro de una función para usar variables locales en el bucle. En las mediciones de las tablas las versiones compactas usaron menos memoria sin aumentar el tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1444_geometry.cpp](1444_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.062 s | 444 KB | 11286284 |
| [1444_geometry.go](1444_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.078 s | 2336 KB | 11286286 |
| [1444_geometry.java](1444_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.187 s | 6232 KB | 11286290 |
| [1444_geometry.py](1444_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.453 s | 11600 KB | 11286289 |
| [1444_geometry.rs](1444_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 2104 KB | 11286291 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1444_geometry_optimized.cpp](1444_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 324 KB | 11342482 |
| [1444_geometry_optimized.go](1444_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1188 KB | 11342484 |
| [1444_geometry_optimized.java](1444_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) avg, O(N²) worst | AC | 0.14 s | 740 KB | 11342489 |
| [1444_geometry_optimized.py](1444_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.125 s | 4068 KB | 11342492 |
| [1444_geometry_optimized.rs](1444_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.015 s | 312 KB | 11342598 |
