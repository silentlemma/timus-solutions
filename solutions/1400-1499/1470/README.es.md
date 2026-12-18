# 1470. OVNI

[Timus 1470](https://acm.timus.ru/problem.aspx?space=1&num=1470) · dificultad 253 · fenwick

Problema original de Dmitry Zhukov, del concurso de la Universidad Estatal de los Urales y la Universidad Técnica Estatal de Oriol en el campus de verano de Petrozavodsk, agosto de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cubo de N × N × N sectores unitarios (1 ≤ N ≤ 128, coordenadas de 0
a N − 1) empieza vacío. Los registros llegan uno por línea. «1 x y z K»
cambia en K (−20000 ≤ K ≤ 20000) el número de objetos del sector
(x, y, z); ningún sector baja nunca de cero. «2 x1 y1 z1 x2 y2 z2»
pregunta cuántos objetos hay en la caja x1 ≤ x ≤ x2, y1 ≤ y ≤ y2,
z1 ≤ z ≤ z2. «3» termina la entrada. Hay como mucho 100002 registros.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

N y luego los registros, el último de ellos «3».

## Salida

La respuesta a cada pregunta en su propia línea.

## Evaluación

Se compara toda la salida exactamente tras quitar sólo espacio en blanco final. Espacios iniciales, espacios internos, saltos, capitalización y tokens extra siguen siendo significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
2 1 1 1 3 3 3
1 0 0 0 5
1 2 1 3 7
1 3 1 2 4
2 2 1 3 2 1 3
2 1 1 2 3 1 3
1 2 1 3 -3
2 0 0 0 3 3 3
2 0 0 0 0 0 0
3
```

Salida:

```
0
7
11
13
5
```

## Solución

Un árbol de Fenwick funciona en cualquier número de dimensiones: la
celda (i, j, w) guarda la suma de un bloque de sectores cuyos índices
terminan en i, j y w y cuyas longitudes son los valores de sus bits activos menos significativos (para 12 es 4). Un
cambio recorre i hacia arriba y, dentro, j y w hacia arriba; una suma
de prefijo sobre [1, x] × [1, y] × [1, z] recorre los tres hacia abajo.
Cada recorrido da como mucho 8 pasos por eje, así que un cambio o suma
de prefijo visita como mucho 8³ celdas. La suma sobre una caja sale de la
inclusión-exclusión en sus ocho esquinas, con las esquinas inferiores
desplazadas en uno. El árbol ocupa (N + 1)³ celdas de 64 bits, unos
17 MB. `O(log³ N)` por registro.

Detalles a tener en cuenta:

- las coordenadas empiezan en 0 y un árbol de Fenwick en 1, así que
  cada índice sube en uno (pruebas 03, 04);
- Cada nodo está acotado por 100002 × 20000 < 2³¹. Al descontar la consulta y el registro final quedan como máximo 100000 actualizaciones, así que la respuesta no supera 2·10⁹. Las sumas intermedias de la fórmula de las ocho esquinas pueden desbordar 32 bits con signo (gen4). Hay que usar aritmética más ancha.
- puede haber preguntas antes de cualquier cambio y un cambio puede
  valer 0 (pruebas 01, 02).

## Soluciones optimizadas

C++ conserva la disposición plana del árbol y cambia las celdas de long long a enteros de 32 bits con signo. Las sumas de inclusión y exclusión siguen usando 64 bits. Búferes numéricos de 16 KB sustituyen scanf y printf por respuesta. No cambian rangos, signos ni las cotas de desbordamiento demostradas.

Se mantiene Fenwick tridimensional con sumas de nodos en 32 bits. Al ser no negativos los sectores, cada nodo queda acotado por la masa legal total, inferior al máximo de 32 bits con signo. Las sumas de prefijos y los términos intermedios de inclusión–exclusión usan aritmética suficientemente ancha. Disminuye la memoria sin cambiar rangos ni signos. Python también procesa cada operación sin retener todos los tokens y respuestas.

## Notas por lenguaje

El árbol ocupa O(N³), pero no es toda la memoria auxiliar de cada fuente. Python sencillo retiene entrada separada, Q respuestas y salida final; Rust sencillo/optimizado retienen I bytes de entrada y O caracteres de salida; Java acumula salida. Añadir O(I+Q+O) donde se retienen esos búferes. Versiones por flujo sólo necesitan búferes acotados además del árbol; Python optimizado procesa un registro y escribe respuestas progresivamente. Inicialización O(N³), después O(log³N) por operación.

Comparación de las versiones optimizadas con sus respectivas versiones básicas según las mediciones de las tablas.

- C++, Go, Java, PyPy, Rust — menos tiempo y memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1470_fenwick.cpp](1470_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(log^3 N) per record | AC | 0.375 s | 16552 KB | 11286549 |
| [1470_fenwick.go](1470_fenwick.go) | Go 1.14 x64 | fenwick | O(log^3 N) per record | AC | 0.156 s | 20044 KB | 11286550 |
| [1470_fenwick.java](1470_fenwick.java) | Java 1.8 | fenwick | O(log^3 N) per record | AC | 0.281 s | 20908 KB | 11286552 |
| [1470_fenwick.py](1470_fenwick.py) | PyPy 3.10 x64 | fenwick | O(log^3 N) per record | AC | 0.890 s | 61120 KB | 11286551 |
| [1470_fenwick.rs](1470_fenwick.rs) | Rust 1.75 x64 | fenwick | O(log^3 N) per record | AC | 0.125 s | 19804 KB | 11286553 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1470_fenwick_optimized.cpp](1470_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(log^3 N) per operation | AC | 0.062 s | 8124 KB | 11326644 |
| [1470_fenwick_optimized.go](1470_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(log^3 N) per operation | AC | 0.140 s | 10320 KB | 11308810 |
| [1470_fenwick_optimized.java](1470_fenwick_optimized.java) | Java 1.8 | fenwick | O(log^3 N) per operation | AC | 0.187 s | 12064 KB | 11308811 |
| [1470_fenwick_optimized.py](1470_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(log^3 N) per operation | AC | 0.734 s | 16836 KB | 11308813 |
| [1470_fenwick_optimized.rs](1470_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(log^3 N) per operation | AC | 0.046 s | 11476 KB | 11308812 |
