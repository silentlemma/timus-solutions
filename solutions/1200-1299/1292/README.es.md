# 1292. Iteraciones de sumas de cubos de dígitos

[Timus 1292](https://acm.timus.ru/problem.aspx?space=1&num=1292) · dificultad 380 · math

Problema original de Denis Musin, de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Sea F(x) la suma de los cubos de las cifras decimales de x, así que
F(12) = 9. Unas bases espaciales están a lo largo de una ruta: la
primera a distancia K del extremo de la ruta, y si el tramo antes de la
base i mide x, el tramo después mide F(x). La clave K es múltiplo de 3.

Una nave está entre las bases N − 1 y N, a distancia L de la base
N − 1. Para cada una de 2 ≤ T ≤ 33 333 consultas con 2 ≤ N ≤ 33 333 y
3 ≤ K ≤ 33 333, hay que imprimir la distancia de la nave a la base N.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero T. Cada una de las siguientes T líneas
contiene tres enteros N, K y L, donde `L ≥ 1`. La nave está entre
las dos bases indicadas; L es su desplazamiento dentro de ese tramo.

## Salida

T líneas con las distancias.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
3 12 100
16 12558 152
```

Salida:

```
629
1
```

## Solución

Si el extremo de la ruta cuenta como base 0, el tramo antes de la base
N es F aplicada N − 1 veces a K, y la respuesta es ese tramo menos L. Nuestro
ejemplo lo confirma: 12 → 9 → 729, y 729 − 100 = 629.

Aplicar F hasta 33 332 veces por consulta sería demasiado lento para
33 333 consultas, pero la cadena se estabiliza casi enseguida. Como
d³ ≡ d (mod 3), F conserva el resto de la suma de cifras módulo 3, así
que los múltiplos de 3 siguen siéndolo. F(153) = 1 + 125 + 27 = 153, y
al comprobar todos los múltiplos de 3 hasta 33 333 se ve que cada uno
llega a 153 en 14 pasos como mucho (el más lento es 12 558). Por eso F
se aplica hasta completar N − 1 pasos o llegar a 153.
`O(T · 14 · cifras)`.

Detalles a tener en cuenta:

- el tramo antes de la base N lleva N − 1 pasos, no N − 2: la primera
  base ya está a K del extremo (prueba 01);
- una cadena puede cortarse justo antes de llegar a 153 (prueba 03);
- el tramo puede ser mucho mayor que K, por ejemplo F(99) = 1458
  (prueba 05).

El ejecutor normal copia las salidas esperadas guardadas y obtiene las generadas del C++ básico, que itera directamente y se detiene en 153. El modo del generador que recorre todas las claves usa N=2 y comprueba una sola transformación por clave.

Por separado durante la revisión, un verificador fuera del ejecutor compuso F por potencias de dos sin parada anticipada y contrastó las 78 927 consultas de los 13 casos actuales fijos o generados con el C++ nativo y las respuestas guardadas. Otro recorrido exhaustivo de las 11 111 claves permitidas estableció una profundidad máxima de 14 pasos. Estas verificaciones son evidencia de revisión, no operaciones adicionales del ejecutor ordinario.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

Python optimizado. Mantiene sumas de cubos de dígitos hasta N-1 pasos o punto fijo 153. Precalcula diez cubos y procesa consultas/salida en bloques de 4096 bytes, sin retenerlas completas. Para K<=33333 múltiplo de tres, la cota finita ya comprobada es catorce pasos: O(Q) total bajo esos límites fijos, O(B) buffer. Un valor intermedio sin cambio también termina. Cada transformación de suma de cubos usa aritmética entera exacta.

Frente a Python básico: tiempo 0.265 s → 0.125 s; memoria 7972 KB → 3 344 KB.

C++ y Go optimizados procesan cada consulta hasta el paso pedido o el punto fijo 153 y escriben con un búfer acotado. Go consulta los cubos de las cifras en una tabla de diez entradas. C++ suma dos resultados precalculados para bloques de tres cifras y mantiene el desplazamiento y la resta en enteros con signo de 64 bits. Go también usa desplazamientos de 64 bits con signo y búferes de bytes para entrada y salida, sin crear una cadena por número. El espacio auxiliar es constante.

Java sencillo ya cumple la comparación ordinaria guardada de tiempo y
memoria y se reutiliza como rápido sin duplicar el archivo. Python y
Rust sencillos se conservan para enseñanza: Python supera el límite
de tiempo del grupo pequeño y Rust el de memoria. Sus archivos
optimizados separados aportan resultados válidos. Ambos Go y C++
optimizado también cumplen; C++ sencillo se conserva por claridad.
La afirmación anterior de admisión universal de las bases queda obsoleta.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../../docs/RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

Rust optimizado. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted (Rust 1.75 x64): **0.015 s / 144 KB**. Comparación archivada: Rust básico (Rust 1.75 x64) — 0.001 s / 2124 KB.

El Rust rápido actual solo extrae la capacidad interna 32 a
`INLINE_TOKEN_BYTES` para cumplir el lint estricto; algoritmo y
comentarios siguen intactos.

## Notas por lenguaje

Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md). Por debajo de 1024 KB solo se compara tiempo; en otro caso ambas métricas. Las muestras pequeñas del mismo compilador usan su referencia y la tolerancia con tick. Las versiones didácticas separadas necesitan corrección; una base usada para cobertura admisible debe cumplir los criterios correspondientes.

Los puestos PyPy del 18 de noviembre de 2026 (tiempo 1/19, memoria 5/19)
son históricos. La auditoría congelada ligada al fuente admite PyPy
optimizado  con referencia de nueve rivales del mismo compilador:
`0.125 s / 3344 KB`, límites `0.19665 s / 7672.80 KB`. CPython base
 tiene `0.265 s`, sobre su límite `0.21505 s`. Rust base
 usa 2124 KB, sobre su límite 1904.40 KB; Rust optimizado
 usa 144 KB y cumple por tiempo.

Sean `I` y `Z` los bytes de entrada/salida y `B` los búferes fijos.
C++ y Go sencillos procesan flujos con espacio auxiliar `O(B)`. Java
retiene salida (`O(Z+B)`); Python sencillo retiene tokens y respuestas
(`O(I+T+Z)`); Rust sencillo retiene entrada (`O(I+B)`). C++/Go rápidos
usan tablas y búferes fijos; Rust rápido usa búferes acotados y tokens
internos para los números cortos prometidos: `O(B)`. Python rápido
retiene como máximo un bloque de tokens y salida: `O(B)` con las
longitudes numéricas prometidas. En la descripción anterior `Q = T`.
Con tokens de longitud arbitraria S, el token pendiente de Python y
el espacio spill de Rust añadirían `O(S)`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1292_math.cpp](1292_math.cpp) | G++ 13.2 x64 | math | O(T * 14 * digits) | AC | 0.046 s | 136 KB | 11284589 |
| [1292_math.go](1292_math.go) | Go 1.14 x64 | math | O(T * 14 * digits) | AC | 0.015 s | 1452 KB | 11284591 |
| [1292_math.java](1292_math.java) | Java 1.8 | math | O(T * 14 * digits) | AC | 0.109 s | 4740 KB | 11284593 |
| [1292_math.py](1292_math.py) | Python 3.12 x64 | math | O(T * 14 * digits) | AC | 0.265 s | 7972 KB | 11284592 |
| [1292_math.rs](1292_math.rs) | Rust 1.75 x64 | math | O(T * 14 * digits) | AC | 0.001 s | 2124 KB | 11284596 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1292_math_optimized.cpp](1292_math_optimized.cpp) | G++ 13.2 x64 | math | O(T · 14 · digits) | AC | 0.015 s | 84 KB | 11310876 |
| [1292_math_optimized.go](1292_math_optimized.go) | Go 1.14 x64 | math | O(T · 14 · digits) | AC | 0.015 s | 808 KB | 11345743 |
| [1292_math_optimized.py](1292_math_optimized.py) | PyPy 3.10 x64 | math | O(Q) under fixed K bounds; O(B) space | AC | 0.125 s | 3344 KB | 11325483 |
| [1292_math_implementation_optimized.rs](1292_math_implementation_optimized.rs) | Rust 1.75 x64 | math, implementation | O(T * 14 * digits) | AC | 0.015 s | 144 KB | 11331118 |
