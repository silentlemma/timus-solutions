# 1008. Conversión entre dos codificaciones de una figura conexa de píxeles

[Timus 1008](https://acm.timus.ru/problem.aspx?space=1&num=1008) · dificultad 367 · bfs

Problema original del Third Open USTU Collegiate Programming Contest (PhysTech Cup), 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una figura es un conjunto no vacío de píxeles negros con coordenadas
`1 ≤ x, y ≤ 10` que es 4-conexo (los píxeles que comparten un lado son
vecinos). Se puede escribir de dos formas:

1. **Lista**: el número de píxeles y luego una línea `x y` por píxel,
   ordenadas por `x` y después por `y`.
2. **Descripción**: la línea `x y` del píxel *inicial* —el de menor `x` y,
   entre esos, menor `y`— seguida de una línea por píxel en orden de
   búsqueda en anchura desde el inicial. La línea de un píxel enumera, en el
   orden `R` (x+1), `T` (y+1), `L` (x-1), `B` (y-1), aquellos vecinos que aún
   no se han mencionado; se añaden a la cola en ese mismo orden. Cada línea
   salvo la última termina en `,`, la última en `.`.

Dada una codificación, imprime la otra.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Una de las dos codificaciones. Las líneas no tienen espacios al principio ni
al final; `x` e `y` van separados por un espacio.

## Salida

La otra codificación.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
2 5
3 3
3 4
3 5
4 3
5 3
5 4
```

Salida:

```
2 5
R,
B,
B,
R,
R,
T,
.
```

### Ejemplo 2

Entrada:

```
2 5
R,
B,
B,
R,
R,
T,
.
```

Salida:

```
7
2 5
3 3
3 4
3 5
4 3
5 3
5 4
```

## Solución

La descripción *es* una búsqueda en anchura, así que ambas direcciones son la
misma búsqueda.

- **Lista → descripción**: se marcan los píxeles en una cuadrícula, se busca
  el inicial y se ejecuta BFS; para cada píxel extraído se prueban las cuatro
  direcciones en el orden `R T L B`, y cada vecino negro aún no visto se
  marca, se encola y se escribe.
- **Descripción → lista**: se reproduce la búsqueda. La cola empieza con el
  píxel inicial; la línea `i` pertenece al `i`-ésimo píxel de la cola y cada
  letra añade el vecino en esa dirección. Al final la cola contiene todos los
  píxeles; se ordenan por `(x, y)`.

Qué codificación llega: solo la descripción termina en `.`, así que basta con
mirar el último token. Leer tokens separados por espacios en blanco también
resuelve la línea vacía `,` (es un token) y los finales de línea CRLF.

Sea `P` el número de píxeles negros y `W = H = 10` el ancho y alto de la
cuadrícula (`P <= W*H`). BFS cuesta `O(P)`; C++, Go, Python y Rust sencillos
ordenan la lista decodificada en `O(P log P)`. Las versiones con cuadrícula
también la inicializan/recorren; Java evita ordenar y tarda `O(P + W*H)`.
El tamaño de cuadrícula es fijo aquí. Colas, entrada/salida conservada y
cuadrícula, cuando se usa, requieren a lo sumo espacio auxiliar
`O(P + W*H)`. Un borde vacío (índices `0..11`) evita comprobar límites.

Detalles a tener en cuenta:

- un solo píxel se describe con sus coordenadas y una línea con solo `.`;
- el inicial es el más bajo entre los píxeles *más a la izquierda*, no el más
  bajo de todos;
- un vecino se escribe una sola vez, por el píxel que lo descubre primero.

## Soluciones optimizadas

C++, Go y Rust codifican cada píxel con un índice en un mapa plano de 12 × 12 con borde de ceros y usan una cola de índices de un byte. Al codificar, borran la marca al encolarlo para descubrirlo una sola vez. Al decodificar, marcan los píxeles y recorren el mapa en orden de coordenadas, sin ordenación adicional. S = 10 es el lado y P ≤ 100 el número de píxeles negros. Go lee la cabecera y los tokens de forma incremental con un búfer fijo de bytes y escribe las cifras decimales directamente. Accede directamente a los descriptores estándar, reintenta llamadas interrumpidas y completa las escrituras parciales.

Las bases Accepted de Java y Python cumplen los
[criterios compartidos](../../../docs/RATING_CRITERIA.md) según la auditoría en caché.
Usan 536 KB y 624 KB respectivamente, ambos inferiores a 1024 KB, por lo
que solo se compara el tiempo. Sus archivos cubren esos lenguajes sin copias
idénticas. Las versiones sencillas conservadas no se marcan como objetivos
de optimización.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

El mismo BFS en todos los lenguajes. La versión en Java, al reproducir la
descripción, rellena una cuadrícula y la imprime columna a columna, lo que da
el orden correcto sin ordenar.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1008_bfs.cpp](1008_bfs.cpp) | G++ 13.2 x64 | bfs | O(P log P), P ≤ 100 pixels | AC | 0.015 s | 380 KB | 11277704 |
| [1008_bfs.go](1008_bfs.go) | Go 1.14 x64 | bfs | O(P log P), P ≤ 100 pixels | AC | 0.015 s | 1112 KB | 11277706 |
| [1008_bfs.java](1008_bfs.java) | Java 1.8 | bfs | O(P + W·H) | AC | 0.093 s | 536 KB | 11277711 |
| [1008_bfs.py](1008_bfs.py) | Python 3.12 x64 | bfs | O(P log P), P ≤ 100 pixels | AC | 0.078 s | 624 KB | 11277709 |
| [1008_bfs.rs](1008_bfs.rs) | Rust 1.75 x64 | bfs | O(P log P), P ≤ 100 pixels | AC | 0.046 s | 252 KB | 11277716 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1008_bfs_optimized.cpp](1008_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(P + S²), S = 10 | AC | 0.015 s | 124 KB | 11345817 |
| [1008_bfs_optimized.go](1008_bfs_optimized.go) | Go 1.14 x64 | bfs | O(P + S²), S = 10 | AC | 0.015 s | 288 KB | 11345820 |
| [1008_bfs_optimized.rs](1008_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(P + S²), S = 10 | AC | 0.015 s | 192 KB | 11310787 |
