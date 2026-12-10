# 1353. Contar enteros acotados por suma de cifras

[Timus 1353](https://acm.timus.ru/problem.aspx?space=1&num=1353) · dificultad 103 · dp

Problema original de Denis Musin, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado S, 1 ≤ S ≤ 81, hay que contar los enteros de 1 a 10⁹ cuya suma de
cifras es S.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número S.

## Salida

La cantidad.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
```

Salida:

```
495
```

## Solución

Todo número menor que 10⁹ es una cadena de nueve cifras si se le añaden
ceros a la izquierda, y esos ceros no cambian la suma de cifras. Así que
se cuentan cadenas de cifras: ways[s] tras k cifras es la cantidad de
cadenas de k cifras con suma s, y cada cifra nueva d de 0 a 9 lleva
ways[s] a s + d. Tras nueve cifras, ways[S] cuenta los números de 0 a
999 999 999 con suma S. El cero tiene suma 0 y nunca se cuenta, y el
propio 10⁹, con suma de cifras 1, suma uno cuando S = 1.
`O(9 · 81 · 10)`.

El DP sencillo retiene dos filas: O(M) espacio auxiliar con M=81, constante acotada para nueve dígitos decimales. Rust también retiene O(I) bytes de entrada; los Python rápidos que leen todo añaden O(I) de entrada aparte del estado DP.

Detalles a tener en cuenta:

- 10⁹ está en el rango: S = 1 da 10, no 9 (prueba endpoint_one);
- desde S = 10 una sola cifra ya no puede llevar toda la suma, y el
  conteo simple de barras y estrellas cuenta de más (prueba 07);
- los valores son simétricos, ways[s] = ways[81 − s], y el mayor es
  45 433 800 en S = 40 y 41, que cabe en 32 bits.

La misma tabla para 10⁶ en lugar de 10⁹ se comparó con contar las sumas
de cifras de todos los números hasta 10⁶.

## Soluciones optimizadas

Python sustituye el DP por inclusión–exclusión sobre nueve dígitos. Sea T=min(S,81−S). Al restar diez en j posiciones que exceden el límite queda r=T−10j. Se suma (−1)^j C(9,j) C(r+8,8) para 0≤j≤floor(T/10). Se evalúa C(r+8,8) como (a+8)(a+14)(a+18)(a+20)/8!, con a=r(r+9), y se actualiza C(9,j) exactamente. Hay como máximo cinco términos. Se añade aparte 10^9 solo si S=1. Todo se calcula con enteros exactos durante la ejecución; permanecen ambas bases DP legibles.

versión optimizada en Java. Conserva el DP de nueve dígitos y añade 10^9 si S=1. Sustituye diez transiciones por suma por una ventana de diez estados previos, reutilizando dos arreglos long de S+1 celdas. Lee el único entero con un búfer de 1024 bytes en vez de Scanner. Tiempo O(9S), espacio auxiliar O(S); conserva intacto el DP sencillo. Java cumple por el puesto temporal verificado 4/94; con 476 KB se excluye memoria.

versión alternativa en Python. Mantiene DP por dígitos, con suma deslizante en vez de diez adiciones por estado. Tras k dígitos guarda solo sumas hasta min(S,9k), en dos filas: O(9S) tiempo y O(S) espacio auxiliar. Hay un entero acotado de entrada. Vacía toda la salida antes de os._exit(0), que omite el cierre del intérprete; esto no garantiza aceleración algorítmica.

versión optimizada en Rust. El mismo DP sustituye diez transiciones por una suma deslizante de diez estados. Dos arreglos fijos de 82 u32 cubren sumas hasta 81; visita solo sumas alcanzables por longitud. Para D=9 y M=9D, O(DM) tiempo y O(M) espacio auxiliar, constantes acotadas en esta tarea. Las cuentas no superan 10^9 cadenas y caben en u32. Entrada/salida por bytes del runtime C evita asignaciones de texto y formato de Rust. Conserva la sencilla y el extra 10^9 si S=1. La mejora medida es memoria; no deduce aceleración de otra ejecución histórica.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md), sin primer puesto separado ni admisión por mejora del 30%. Sólo memoria estrictamente menor que 1024 KB excluye su comparación; exactamente 1024 KB requiere ambas. Se excluyen rivales bajo 0.015 s; sólo nuestro tiempo usa suelo. Las medidas emparejadas se conservan como historia del corte.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1353_dp.cpp](1353_dp.cpp) | G++ 13.2 x64 | dp | O(9·81·10) | AC | 0.015 s | 184 KB | 11325593 |
| [1353_dp.go](1353_dp.go) | Go 1.14 x64 | dp | O(9·81·10) | AC | 0.031 s | 1096 KB | 11325576 |
| [1353_dp.java](1353_dp.java) | Java 1.8 | dp | O(9·81·10) | AC | 0.125 s | 1576 KB | 11325572 |
| [1353_dp.py](1353_dp.py) | Python 3.12 x64 | dp | O(9·81·10) | AC | 0.093 s | 496 KB | 11325599 |
| [1353_dp.rs](1353_dp.rs) | Rust 1.75 x64 | dp | O(9·81·10) | AC | 0.062 s | 216 KB | 11325616 |
| [1353_dp_optimized.py](1353_dp_optimized.py) | Python 3.12 x64 | dp | O(9S) time; O(S) space | AC | 0.093 s | 768 KB | 11336001 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1353_dp_optimized.java](1353_dp_optimized.java) | Java 1.8 | dp | O(9S) time; O(S) space | AC | 0.093 s | 476 KB | 11324972 |
| [1353_combinatorics.py](1353_combinatorics.py) | Python 3.12 x64 | combinatorics | O(1) for fixed nine digits; exact integers | AC | 0.078 s | 780 KB | 11335997 |
| [1353_dp_optimized.rs](1353_dp_optimized.rs) | Rust 1.75 x64 | dp | O(DM) time; O(M) space | AC | 0.046 s | 64 KB | 11336004 |
