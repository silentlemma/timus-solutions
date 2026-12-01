# 1254. Desactivar bombas en orden por una ciudad

[Timus 1254](https://acm.timus.ru/problem.aspx?space=1&num=1254) · dificultad 646 · shortest_paths

Problema original de Pavel Atnashev, del Concurso Abierto por Equipos de la Universidad Estatal de los Urales, 15 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una ciudad es una cuadrícula de N × M (N, M ≤ 75) de manzanas libres `.`
y edificios `#`. John se mueve entre manzanas vecinas, por un lado o en
diagonal, a velocidad V. Desde (x₀, y₀) debe desactivar K bombas
(K ≤ 1000) en el orden dado; una bomba a la que no puede llegar se salta.
Hay que hallar el menor tiempo total, con dos decimales.

Límite de tiempo: 5 segundos. Límite de memoria: 64 MB.

## Entrada

Primera línea N M K V: 1 ≤ N, M ≤ 75, 1 ≤ K ≤ 1000 y 0.01 < V < 10.00. Siguen M filas de N símbolos (`.` libre, `#` edificio), inicio x₀ y₀ y K posiciones x y en orden. x=1..N indica columna, y=1..M fila; ninguna bomba está en un edificio. Un paso lateral mide 1 y diagonal √2; basta que el destino esté libre, incluso entre esquinas de dos edificios. Saltar una bomba conserva la posición; desactivar no consume tiempo.

## Salida

El menor tiempo, con dos cifras tras el punto.

## Evaluación

`tests/tests.json` usa `tokens` exactos: un token decimal de tiempo con dos cifras fraccionarias. Ignora blancos alrededor; tokens extra u otra escritura, como `2.410` por `2.41`, fallan. El comparador local no tiene tolerancia numérica. Sumar todos los caminos, dividir por V y redondear una sola vez al final.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3 3 2.00
.#.
#..
...
1 1
2 2
3 3
1 3
```

Salida:

```
2.41
```

## Solución

Desactivar es instantáneo y el orden está fijado, así que el total es la
suma de los caminos más cortos desde cada posición hasta la siguiente
bomba alcanzable, dividida entre V. Un paso por un lado mide 1 y uno en
diagonal √2; un paso en diagonal puede pasar por la esquina de un
edificio, como el primer paso diagonal del ejemplo entre dos edificios.

Hacen falta hasta 1000 búsquedas de camino mínimo sobre 5625 casillas.
Tres cosas las abaratan:

- la ciudad se divide una vez en partes unidas por movimientos, así que
  una bomba en otra parte se salta enseguida en vez de tras una búsqueda
  completa;
- cada búsqueda es A* con la distancia octil
  `max(dx, dy) + (√2 − 1)·min(dx, dy)` como estimación, que nunca supera
  la longitud real, así que la primera vez que la bomba sale de la cola su
  distancia ya es definitiva, y en ciudad abierta la estimación es exacta;
- los caminos ya hallados se guardan por su par de extremos, en los dos
  sentidos.

El mapa está rodeado de un borde de edificios, así que los movimientos
no necesitan comprobar límites. `O(K · NM log NM)` en el peor caso.

Detalles a tener en cuenta:

- tras una bomba inalcanzable John se queda donde estaba (prueba 03);
- el inicio puede coincidir con una bomba, un camino de longitud 0
  (prueba 02);
- la casilla inicial se considera libre, diga lo que diga el mapa.

Los totales se compararon con un Dijkstra simple en 300 ciudades
pequeñas aleatorias con edificios y bombas inalcanzables.

Sean P=(N+2)(M+2)=Θ(NM), U≤K pares no almacenados e I bytes de entrada. Mapa, componentes, pila, distancias y montículo O(P); caché O(K), sin matriz P×P. Bases guardan hasta dos entradas dirigidas por camino, rápidos Go/Java una clave no ordenada. Python retiene entrada dividida y Rust toda la entrada: O(I+P+K); Java base guarda texto restante de coordenadas, O(P+K+Icoords). C++/Go por flujo y Java rápido O(P+K+B), búfer B acotado. Montículo indexado Java: máximo una entrada por celda; otros admiten entradas caducadas, aún O(P) por grado acotado y heurística octil consistente. Búsquedas O(U·P log(P+1)), preparación/entrada O(P+I), mapas hash O(K) esperado; map ordenado C++ añade O(K log(K+1)). Las tablas resumen búsquedas; lectura, caché y caso de una celda tienen además estos costes.

## Notas por lenguaje

- Python es aquí el más lento: alrededor de 1.5 s en la calle sinuosa
  más grande de las pruebas, con un límite de 5 segundos.

## Soluciones optimizadas

Go usa un montículo de tipo específico para A* y reutiliza el montículo y los arreglos de distancias entre búsquedas. El número de búsqueda distingue las distancias anteriores. En una ciudad sin edificios, la distancia octil es exacta y se usa directamente. El envío 11317201 tardó 0,171 s y usó 1376 KB frente a 0,359 s y 6564 KB en la base.

Java guarda las posiciones de las celdas en un montículo indexado. Si aparece una ruta más corta, actualiza directamente la prioridad de la celda en la cola. Reutiliza los arreglos de tipos primitivos entre búsquedas. El envío 11317202 tardó 0,218 s y usó 1980 KB frente a 0,375 s y 7200 KB en la base.

Java también cuenta celdas tras liberar el inicio. Si las N·M están libres, `Search.walk` devuelve directamente la distancia octil exacta, igual que Go rápido. Si no, avanza generación, reutiliza arrays primitivos y actualiza el montículo indexado. Ambos rápidos saltan objetivos iguales a la posición actual y guardan una clave canónica no ordenada por par.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321821 · Python 3.12 x64 №11321822 · Rust 1.75 x64 №11321824 · Go 1.14 x64 №11322060 · Java 1.8 №11322061.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1254_shortest_paths.cpp](1254_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(K · NM log NM) | AC | 0.109 s | 288 KB | 11321821 |
| [1254_shortest_paths.go](1254_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(K · NM log NM) | AC | 0.359 s | 6564 KB | 11322060 |
| [1254_shortest_paths.java](1254_shortest_paths.java) | Java 1.8 | shortest_paths | O(K · NM log NM) | AC | 0.375 s | 7200 KB | 11322061 |
| [1254_shortest_paths.py](1254_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(K · NM log NM) | AC | 2.875 s | 1684 KB | 11321822 |
| [1254_shortest_paths.rs](1254_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(K · NM log NM) | AC | 0.14 s | 796 KB | 11321824 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1254_shortest_paths_optimized.go](1254_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(K · NM log NM) | AC | 0.171 s | 1376 KB | 11317201 |
| [1254_shortest_paths_optimized.java](1254_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(K · NM log NM) | AC | 0.218 s | 1980 KB | 11317202 |
