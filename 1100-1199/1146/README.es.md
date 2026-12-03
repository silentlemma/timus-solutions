# 1146. El subrectángulo de mayor suma en un array cuadrado

[Timus 1146](https://acm.timus.ru/problem.aspx?space=1&num=1146) · dificultad 79 · dp

Problema original de Timus; no se indican autor ni fuente.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1146_dp_prefix_sums.py` — #11335768, 0.14 s / 940 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Dado un array de `N × N`, `1 ≤ N ≤ 100`, de enteros de −127 a 127, halla la
mayor suma de un subrectángulo, es decir, de un bloque de al menos `1 × 1`
de filas y columnas vecinas.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene solo `N`. Los siguientes `N²` enteros describen la matriz fila a fila, separados por cualquier espacio en blanco.

## Salida

La mayor suma.

## Evaluación

Las pruebas comparan tokens exactamente (`tests/tests.json`). Una
suma entera debe igualar la referencia; espacios irrelevantes. El
rectángulo no es vacío: con todo negativo no se permite cero.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
2 -5 4
-1 3 -2
6 -4 1
```

Salida:

```
7
```

## Solución

Se fija la fila superior del rectángulo y se baja la inferior de una en
una, guardando para cada columna la suma de sus celdas entre las dos
filas. Para un par de filas fijo, el mejor rectángulo es el mejor tramo
de columnas vecinas en esa lista de sumas, que el recorrido de Kadane
encuentra en una pasada: se guarda la mejor suma de un tramo que acaba en
la columna actual, empezando de nuevo en ella cuando la suma anterior es
negativa. Las sumas de columna para la siguiente fila inferior son las
anteriores más una fila, así que cada par de filas cuesta `O(N)` y toda la
búsqueda `O(N³)`, alrededor de medio millón de pasos para `N = 100`.

Detalles a tener en cuenta:

- el rectángulo no puede estar vacío: si todos los números son negativos
  la respuesta es el mayor, no `0`, así que el mejor valor empieza en una
  celda del array;
- los números pueden repartirse en líneas de cualquier forma, así que se
  leen como un flujo de palabras;
- las sumas no superan `100² · 127`, que cabe en 32 bits.

Las respuestas se compararon con la comprobación de todos los rectángulos
mediante una tabla de sumas prefijas en 150 arrays aleatorios de hasta
`9 × 9`.

## Soluciones optimizadas

`1146_dp_prefix_sums.py`. Prefijos verticales signed short: N≤100 y valores −127..127 limitan prefijos a ±12700. Resta dos filas prefijo y aplica Kadane no vacío. Suma de positivos es cota superior válida; omite solo bandas incapaces de mejorar, separando matriz no positiva. Lee bloques de 512 bytes y libera últimos tokens/fila. Peor caso O(N³), O(N²) espacio; sin poda heurística ni rectángulo vacío. Conserva DP anterior.

**Mediciones históricas anteriores al reenvío de comentarios.** Fuente exacto: Python 3.12 x64 Accepted #11327772: 0.14 s / 972 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 5/81; 22/81. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Este fuente cumple el puesto temporal actual; no hay meta separada
de primer puesto en ambas por lenguaje. La variante anterior conservada tiene su par propio #11303714 (Python 3.12 x64): 0.171 s / 632 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

**Mediciones históricas anteriores al reenvío de comentarios.** - `1146_dp_prefix_sums.py`: 0.14 s / 972 KB; base didáctica conservada `1146_dp.py` (Python 3.12 x64): 0.187 s / 1372 KB.

**Mediciones históricas anteriores al reenvío de comentarios.** `1146_dp_optimized.py` es la variante anterior de lectura de 4096
bytes, filas array de bytes con signo y sumas de columnas por map.
Su #11303714 registra 0.171 s / 632 KB frente a 0.187 s / 1372 KB
de la base: menos tiempo registrado, no igual. El fuente distinto
de prefijos #11327772 usa bloques de 512 bytes y registra 0.140 s / 972 KB;
no mezclar ambas revisiones. Rust parsea BufRead a mano, matriz plana
i8 y vector de sumas reutilizado: base 0.015 s / 372 KB frente
a optimizado 0.046 s / 212 KB. Empaquetar cambia constantes, no
la cota matricial O(N²).

## Notas por lenguaje

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

- Todos los lenguajes hacen el mismo recorrido.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1146_dp.cpp](1146_dp.cpp) | G++ 13.2 x64 | dp | O(N³) | AC | 0.015 s | 248 KB | 11279486 |
| [1146_dp.go](1146_dp.go) | Go 1.14 x64 | dp | O(N³) | AC | 0.031 s | 1308 KB | 11279491 |
| [1146_dp.java](1146_dp.java) | Java 1.8 | dp | O(N³) | AC | 0.078 s | 620 KB | 11279494 |
| [1146_dp.py](1146_dp.py) | Python 3.12 x64 | dp | O(N³) | AC | 0.187 s | 1372 KB | 11279492 |
| [1146_dp.rs](1146_dp.rs) | Rust 1.75 x64 | dp | O(N³) | AC | 0.015 s | 372 KB | 11279497 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1146_dp_optimized.py](1146_dp_optimized.py) \* | Python 3.12 x64 | dp | O(N³) | AC | 0.171 s | 632 KB | 11303714 |
| [1146_dp_prefix_sums.py](1146_dp_prefix_sums.py) | Python 3.12 x64 | dp, prefix_sums | O(N³) time; O(N²) storage | AC | 0.14 s | 940 KB | 11335768 |
| [1146_dp_optimized.rs](1146_dp_optimized.rs) \* | Rust 1.75 x64 | dp | O(N³) | AC | 0.046 s | 212 KB | 11303715 |

\* Ambas alternativas optimizadas con asterisco son Accepted, pero
fallan criterios actuales: Python anterior falla puesto temporal
ordinario; Rust falla referencia temporal pequeña. Ambas bajo 1 MiB,
sin comparar memoria. Python de prefijos cumple tiempo. Bases
Rust/C++/Java cumplen solo tiempo, Go ambas métricas pequeñas; Python
didáctico queda sin estrella aunque no cumpla las métricas requeridas.
