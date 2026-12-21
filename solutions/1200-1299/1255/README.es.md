# 1255. Meter rectángulos de 1 × K en un cuadrado

[Timus 1255](https://acm.timus.ru/problem.aspx?space=1&num=1255) · dificultad 282 · math

Problema original de Stanislav Vasilyev y Alexey Lakhtin, del Concurso Abierto por Equipos de la Universidad Estatal de los Urales, 15 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

¿Cuántos rectángulos de 1 × K caben, sin solaparse y paralelos
a los lados, en un cuadrado de N × N (1 < N, K < 10 000)?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Dos enteros N y K.

## Salida

El mayor número de rectángulos.

## Evaluación

Se compara la respuesta entera como un único token. Se ignoran los espacios en blanco alrededor.

## Ejemplos

### Ejemplo 1

Entrada:

```
11 4
```

Salida:

```
30
```

## Solución

Si K > N no cabe nada. Si no, se escribe N = qK + r con 0 ≤ r < K y
s = min(r, K − r). La respuesta es

```text
(N² − s²) / K
```

y siempre es entera, porque N ≡ r y por tanto N² ≡ r² ≡ (K − r)² módulo K.

Caben tantos:

- con r ≤ K/2, rectángulos tumbados a lo largo de las filas llenan las
  primeras qK columnas de cada fila, y rectángulos de pie a lo largo de las
  columnas llenan las últimas r columnas en todas las filas menos r,
  dejando vacía una esquina de r × r;
- Si r > K/2, se cubren q−1 franjas de ancho K arriba y otras q−1 a la izquierda de la parte restante. En la esquina superior izquierda del cuadrado restante de lado K+r se coloca un bloque de altura r y anchura K. Al girarlo 90°, 180° y 270° alrededor del centro se obtienen otros tres bloques. Los cuatro quedan disjuntos y dejan en el centro un cuadrado de lado K−r.

Incluso con posiciones fraccionarias, redondeamos hacia abajo las dos coordenadas de la esquina inferior izquierda de cada rectángulo. Las dimensiones son enteras, así que ninguno sale del cuadrado. Si x + ancho ≤ x′, la desigualdad se mantiene al redondear ambas coordenadas y lo mismo ocurre en el otro eje. No aparecen solapamientos y podemos contar casillas completas.

Numeramos desde cero y coloreamos según (fila + columna) mod K. Cada rectángulo usa una casilla de cada color. Las qK filas completas y las primeras qK columnas de las r filas restantes aportan qN + qr casillas por color. En la esquina final de r × r el color c aparece tantas veces como residuos hay en la intersección de 0,…,r−1 con c menos esos residuos módulo K. Hay al menos max(0, 2r−K) elementos comunes y se alcanza la igualdad para c = K−1. La clase menor contiene qN + qr + max(0, 2r−K) = (N²−s²)/K casillas, lo que prueba la cota superior.

Detalles a tener en cuenta:

- el cuadrado sobrante tiene lado min(r, K − r), no r: con N = 7, K = 4,
  r = 3 pero solo queda un hueco de 1 × 1 y caben 12 rectángulos (prueba 08);
- N² es como máximo 99 980 001 (N = 9999, prueba 03), que aún cabe en 32 bits.

La fórmula se comparó con una búsqueda exhaustiva para todos los N y K
de 2 a 7.

## Soluciones optimizadas

Java devuelve cero si N<K. En otro caso calcula r=N mod K y s=min(r,K−r) y devuelve (N²−s²)/K. Tras leer los dos números se reutiliza el búfer de bytes para los dígitos de salida.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Los cinco lenguajes evalúan la fórmula con enteros. La optimización en Java solo afecta a la entrada, la salida y el almacenamiento. El cálculo usa tiempo y espacio constantes bajo los límites indicados. Leer I bytes añade O(I) tiempo y almacenar la entrada en Python y Rust añade O(I) espacio.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1255_math.cpp](1255_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11343988 |
| [1255_math.go](1255_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1056 KB | 11343985 |
| [1255_math.java](1255_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1560 KB | 11343990 |
| [1255_math.py](1255_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 304 KB | 11344011 |
| [1255_math.rs](1255_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 216 KB | 11343989 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1255_math_optimized.java](1255_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 348 KB | 11331206 |
