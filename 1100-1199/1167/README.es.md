# 1167. Repartir una fila de caballos negros y blancos en establos con el menor descontento

[Timus 1167](https://acm.timus.ru/problem.aspx?space=1&num=1167) · dificultad 136 · dp

Problema original de Mugurel Ionut Andreica, del Romanian Open Contest de diciembre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`1 ≤ N ≤ 500` caballos, negros o blancos, están en fila. Hay que partir la
fila en exactamente `K` tramos consecutivos no vacíos (`1 ≤ K ≤ N`), uno
por establo. Un establo con `i` caballos negros y `j` blancos tiene
descontento `i·j`. Hay que hallar el menor descontento total posible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros N y K, 1<=K<=N<=500, seguidos de N colores (1 negro, 0 blanco).

## Salida

El menor descontento total.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 3
1
0
0
1
1
0
1
0
```

Salida:

```
4
```

## Solución

Sea `best[s][i]` el menor descontento de los primeros `i` caballos en `s`
establos. El último establo se lleva los caballos `j..i−1`, así que
`best[s][i] = min sobre j de best[s−1][j] + cost(j, i)`, donde el coste es
negros por blancos, sacado de sumas prefijas de caballos negros. Eso es
`O(K·N²)` en total, unos 20 millones de pasos en los límites: bien para
lenguajes compilados pero lento para Python.

El coste tiene una propiedad útil. Para `a ≤ b ≤ c ≤ d`, sean `x`, `y`,
`z` los trozos `a..b`, `b..c`, `c..d`; entonces
`cost(a, d) + cost(b, c) − cost(a, c) − cost(b, d) = Bx·Wz + Bz·Wx ≥ 0`,
con `B` y `W` las cuentas de negros y blancos. Por esta desigualdad del
cuadrilátero, el mejor último corte nunca se mueve a la izquierda cuando
`i` crece. Así que cada capa se llena con divide y vencerás: se halla el
mejor corte para la `i` del medio, y luego la mitad izquierda solo busca
cortes hasta él y la derecha solo desde él. Cada capa cuesta
`O(N log N)`, todas juntas `O(K·N log N)`.

La recurrencia usa dos filas DP y prefijos negros: O(N) palabras, no una tabla K por N. Todas las implementaciones publicadas ya calculan capas divide y vencerás. La recursión nativa y las pilas Python de recorrido en profundidad guardan O(log N) marcos, de modo que DP, prefijos y pila mantienen O(N) datos vivos. Python y Rust básico conservan además I bytes o tokens: O(N+I) en total. Rust optimizado lee incrementalmente mediante C, sin guardar un String de entrada ni vector de tokens, con O(1) estado de entrada adicional. C++ optimizado reserva tres arreglos fijos de 501 elementos para cualquier N. Reutilizar filas reduce asignaciones acumuladas, no la cota viva O(N).

Detalles a tener en cuenta:

- hay que usar todos los establos, así que `best[s][i]` solo existe para
  `i ≥ s`;
- sin establos solo es posible `best[0][0] = 0`, y todo otro inicio debe
  contar como inalcanzable.

Las respuestas se compararon con la recurrencia simple en `O(K·N²)` en
400 entradas aleatorias de hasta 40 caballos y en todas las pruebas.

## Soluciones optimizadas

versión optimizada en Rust. Conserva mismo DP monótono por divide y vencerás y coste por prefijo negro. Reutiliza dos capas u16 frente a asignar i64 por establo; candidatos en u32. Para N≤500, pares mixtos factibles≤62500, bajo centinela65535. Mismos límites no vacíos, O(KN log N) tiempo y O(N) espacio con recursión.

Frente a versión básica en Rust: tiempo 0.031 s → 0.031 s; memoria 244 KB → 64 KB.

La solución optimizada en C++ guarda las sumas prefijas y las dos capas
en arreglos `int` fijos de 501 elementos, suficientes porque `N ≤ 500`,
en lugar de vectores, e intercambia los punteros a las dos capas en
lugar de crear una capa nueva y copiarla de vuelta después de cada
establo: versión optimizada en C++.

La solución optimizada en Go reserva las dos capas una sola vez y las
intercambia después de cada establo en lugar de crear un slice nuevo por
establo. Los valores viejos que quedan en la capa reutilizada no
estorban, porque la capa `s` solo lee las posiciones desde `s − 1`, que
la capa anterior acaba de escribir. Esto elimina asignaciones de slice por capa: versión optimizada en Go.

La solución optimizada en Java reserva las dos capas una sola vez y las
intercambia después de cada establo en lugar de crear un arreglo nuevo
por establo. Los valores viejos que quedan en la capa reutilizada no
estorban, porque la capa `s` solo lee las posiciones desde `s − 1`, que
la capa anterior acaba de escribir. Así el bucle no reserva memoria:
versión optimizada en Java.

La solución optimizada en Python reduce el trabajo del intérprete. Si
`K` es al menos el número de tramos monocolor, imprime 0 de
inmediato: cada tramo recibe su propio establo, y los tramos se pueden
seguir partiendo sin coste hasta tener exactamente `K` establos, lo que
es posible porque `K ≤ N`. La primera capa es el coste de un solo
establo y se calcula directamente. La capa `s` solo rellena las
posiciones hasta `N − K + s`, porque cada establo posterior necesita al
menos un caballo. El coste va escrito dentro del bucle más interno, y
los rangos vacíos nunca entran en la pila: versión optimizada en Python.

### Mejora medida

Los cambios pareados siguientes son medidas, no admisión
independiente por mejora del 30%. Rigen los
[criterios compartidos](../../RATING_CRITERIA.md); la caché ligada
a fuentes confirma las diez versiones por sus métricas. Bajo
1024 KB solo tiempo; Go/Java simples necesitan ambas métricas.
Bases intactas. Reducción negativa significa mayor coste.

- versión optimizada en C++: reducción de tiempo +0.00%; reducción de
  memoria +44.90%; base: versión básica en C++.

- versión optimizada en Go: reducción de tiempo +0.00%; reducción de
  memoria +65.79%; base: versión básica en Go.

- versión optimizada en Java: reducción de tiempo +12.80%; reducción de
  memoria +67.49%; base: versión básica en Java.

- versión optimizada en Python: reducción de tiempo +59.38%; reducción de
  memoria -25.36%; base: versión básica en Python.

## Notas por lenguaje

La auditoría guardada ligada a fuentes confirma ambos Rust y
las otras cuatro familias. Bastan los archivos Accepted existentes;
una base apta no necesita copia optimizada idéntica. Mediciones
pareadas históricas separadas de la política actual.

- versión básica en Rust.

- Todos los lenguajes hacen el mismo divide y vencerás; Python usa una
  pila explícita en lugar de recursión.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1167_dp.cpp](1167_dp.cpp) | G++ 13.2 x64 | dp | O(K·N log N) | AC | 0.015 s | 196 KB | 11283090 |
| [1167_dp.go](1167_dp.go) | Go 1.14 x64 | dp | O(K·N log N) | AC | 0.031 s | 3204 KB | 11283095 |
| [1167_dp.java](1167_dp.java) | Java 1.8 | dp | O(K·N log N) | AC | 0.125 s | 1464 KB | 11283098 |
| [1167_dp.py](1167_dp.py) | Python 3.12 x64 | dp | O(K·N log N) | AC | 0.421 s | 552 KB | 11283096 |
| [1167_dp.rs](1167_dp.rs) | Rust 1.75 x64 | dp | O(K·N log N) | AC | 0.031 s | 244 KB | 11283104 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1167_dp_optimized.cpp](1167_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(K·N log N) | AC | 0.015 s | 108 KB | 11304442 |
| [1167_dp_optimized.go](1167_dp_optimized.go) | Go 1.14 x64 | dp | O(K·N log N) | AC | 0.031 s | 1096 KB | 11304443 |
| [1167_dp_optimized.java](1167_dp_optimized.java) | Java 1.8 | dp | O(K·N log N) | AC | 0.109 s | 476 KB | 11304444 |
| [1167_dp_optimized.py](1167_dp_optimized.py) | Python 3.12 x64 | dp | O(K·N log N) | AC | 0.171 s | 692 KB | 11304446 |
| [1167_dp_optimized.rs](1167_dp_optimized.rs) | Rust 1.75 x64 | dp | O(KN log N) time; O(N) space | AC | 0.031 s | 64 KB | 11325518 |
