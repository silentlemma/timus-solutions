# 1523. K-inversiones

[Timus 1523](https://acm.timus.ru/problem.aspx?space=1&num=1523) · dificultad 296 · fenwick

Problema original de Dmitry Gozman, del Dmitry Gozman Contest 1 en el campus de invierno de Petrozavodsk, enero de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una permutación a1, …, an de 1 … n (1 ≤ n ≤ 20000), hay que contar
sus k-inversiones (2 ≤ k ≤ 10): sucesiones de índices
i1 < i2 < … < ik con ai1 > ai2 > … > aik. Se escribe la cuenta módulo
10⁹.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene n y k. La segunda contiene los n enteros de la permutación en orden.

## Salida

El número de k-inversiones módulo 10⁹.

## Evaluación

Las pruebas comparan todo el texto quitando solo blancos finales. Emita el residuo como un entero decimal. Blancos iniciales, saltos internos y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 2
3 1 4 2
```

Salida:

```
3
```

### Ejemplo 2

Entrada:

```
6 4
6 5 4 3 2 1
```

Salida:

```
15
```

## Solución

Sea ends[i] el número de cadenas decrecientes de longitud L que acaban
en la posición i; para L = 1 vale 1 en todas partes. Una cadena de
longitud L + 1 que acaba en i es una cadena de longitud L que acaba en
una posición anterior p con ap > ai, seguida de i. Así, cada nivel es
una pasada de izquierda a derecha con un árbol de Fenwick sobre los
valores: se consulta la suma de los conteos de la capa anterior para valores mayores que ai y luego se
suma ends[i] en ai. Contando los valores desde arriba, «mayor» se
convierte en un prefijo. k − 1 pasadas dan `O(n·k·log n)`.

Detalles a tener en cuenta:

- k puede superar la longitud de la cadena decreciente más larga, o
  incluso n, y entonces la respuesta es 0 (pruebas 04, 05, gen3);
- las cuentas crecen como C(20000, 10), así que hay que reducirlas
  módulo 10⁹ al sumarlas (gen2, gen5).

## Soluciones optimizadas

Se usa un único arreglo de conteos. Antes de escribir la capa nueva se guarda el valor anterior. Se consultan las posiciones previas con valores mayores y después se inserta el conteo guardado en el árbol de Fenwick. Insertar el nuevo mezclaría longitudes. Se limpia el árbol entre capas. Espacio O(n).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Java** — mismo tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.
- **Go** — mismo tiempo, menos memoria.

## Notas por lenguaje

Las versiones nativas optimizadas usan residuos de 32 bits. Go guarda coordenadas de 32 bits y un búfer acotado. Python básico conserva dos capas. Al leer los I bytes completos, Python y Rust añaden O(I) espacio.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1523_fenwick.cpp](1523_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 580 KB | 11344043 |
| [1523_fenwick.go](1523_fenwick.go) | Go 1.14 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 4556 KB | 11344044 |
| [1523_fenwick.java](1523_fenwick.java) | Java 1.8 | fenwick | O(n * k * log n) | AC | 0.093 s | 3516 KB | 11344040 |
| [1523_fenwick.py](1523_fenwick.py) | Python 3.12 x64 | fenwick | O(n * k * log n) | AC | 0.656 s | 5124 KB | 11344045 |
| [1523_fenwick.rs](1523_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n * k * log n) | AC | 0.015 s | 1284 KB | 11344046 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1523_fenwick_optimized.cpp](1523_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(NK log N) | AC | 0.015 s | 192 KB | 11309407 |
| [1523_fenwick_optimized.java](1523_fenwick_optimized.java) | Java 1.8 | fenwick | O(NK log N) | AC | 0.093 s | 620 KB | 11344048 |
| [1523_fenwick_optimized.rs](1523_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(NK log N) | AC | 0.015 s | 468 KB | 11344050 |
| [1523_implementation_parsing_optimized.go](1523_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n * k * log n) | AC | 0.031 s | 1052 KB | 11344041 |
