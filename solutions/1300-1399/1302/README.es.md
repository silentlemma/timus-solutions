# 1302. Distancia entre celdas triangulares numeradas

[Timus 1302](https://acm.timus.ru/problem.aspx?space=1&num=1302) · dificultad 347 · math

Problema original del Segundo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 3–4 de abril de 1998.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un triángulo infinito está dividido en triángulos unidad numerados fila
por fila: la fila 1 tiene la casilla 1, la fila 2 las casillas 2 a 4,
la fila k las 2k − 1 casillas de (k − 1)² + 1 a k², alternando
triángulos con la punta hacia arriba y hacia abajo. Un paso cruza una
arista hacia una casilla vecina (cruzar un vértice no vale). Hay que
hallar el mínimo de pasos de la casilla m a la n, 1 ≤ m, n ≤ 10⁹.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Dos enteros m y n separados por un espacio, 1 ≤ m, n ≤ 10⁹.

## Salida

La longitud de la ruta más corta.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`). La respuesta
es un entero; los espacios alrededor no afectan la comparación.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 14
```

Salida:

```
3
```

## Solución

Las aristas de la malla están sobre tres familias de rectas paralelas:
las horizontales y dos familias inclinadas. Numeremos las franjas entre
las rectas de cada familia. Cada casilla tiene entonces tres números: su
fila r, su franja contada desde el borde izquierdo y su franja contada
desde el derecho. Para la casilla n con r = ⌈√n⌉ y lugar
p = n − (r − 1)² en su fila (de 1 a 2r − 1):

- franja izquierda ⌊(p + 1) / 2⌋, franja derecha ⌊(2r − p + 1) / 2⌋.

Cruzar una arista cambia en una unidad un solo índice de franja. La suma de las tres diferencias absolutas es por tanto una cota inferior. Para alcanzarla, unimos dos puntos interiores de las casillas con un segmento que no pase por ningún vértice. Como el tablero es convexo, el segmento permanece dentro. Cruza una sola vez cada recta que separa ambas casillas y ninguna otra. Cada cruce se produce en el interior de una arista y da un paso válido. Por tanto,

respuesta = |Δfila| + |Δizquierda| + |Δderecha|.

En nuestro ejemplo, la celda 8 es (3, 2, 1) y la 14 es (4, 3, 2),
así que la respuesta es 1 + 1 + 1 = 3.

Detalles a tener en cuenta:

- números consecutivos pueden estar lejos: k² cierra una fila y k² + 1
  abre la siguiente en el otro borde (pruebas 06 y 07);
- las casillas 1 y 2 solo se tocan en un vértice, así que están a 2
  pasos (prueba 03);
- la fila debe salir de una raíz cuadrada entera exacta: la fila acaba
  justo en k², y una raíz que falle por uno pone la casilla en otra
  fila.

Un grafo independiente por aristas de 60 filas físicas se comprueba
con BFS para los 74256 pares 1≤inicio<120 y 1≤destino<625. Las pruebas
completas también tienen rutas arista a arista que alcanzan la cota
inferior de franjas; las filas se hallan por búsqueda binaria entera,
independientemente de la raíz del fuente.

## Soluciones optimizadas

Todas las versiones usan la misma fórmula de tres franjas. Python
sencillo usa `isqrt(n-1)+1`; las bases nativas empiezan por sqrt(n-1)
y corrigen arriba/abajo con cuadrados enteros. Ninguna construye ni
busca en el tablero infinito.

Go optimizado usa coordenadas de 64 bits. Las versiones optimizadas de C++, Java y Rust usan coordenadas de 32 bits. C++ y Go ajustan la fila con una comparación de cuadrados. Java usa BufferedReader y StringTokenizer y calcula las diferencias en variables locales. Go y Rust usan búferes fijos y conversión decimal manual.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — mismo tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Hasta 10⁹ los cuadrados necesarios caben en 32 bits con signo y son exactos
en double. Las variantes nativas rápidas preservan fronteras de fila.
Aritmética O(1) bajo límites fijos; lectura lineal en bytes. Rust sencillo
retiene entrada; los búferes nativos rápidos son acotados. Se conservan
bases y comentarios útiles; no se afirma otro algoritmo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1302_math.cpp](1302_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 132 KB | 11284779 |
| [1302_math.go](1302_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11284783 |
| [1302_math.java](1302_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1576 KB | 11284790 |
| [1302_math.py](1302_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 504 KB | 11284786 |
| [1302_math.rs](1302_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 224 KB | 11284793 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1302_math_optimized.cpp](1302_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 80 KB | 11310791 |
| [1302_math_optimized.go](1302_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 292 KB | 11311228 |
| [1302_math_optimized.rs](1302_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11311243 |
| [1302_math_optimized.java](1302_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 504 KB | 11324218 |
