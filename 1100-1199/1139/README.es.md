# 1139. Contar las manzanas que sobrevuela un vuelo en diagonal sobre una cuadrícula de calles

[Timus 1139](https://acm.timus.ru/problem.aspx?space=1&num=1139) · dificultad 78 · number_theory

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1139_number_theory_optimized.java` — #11335810, 0.093 s / 336 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

`N` avenidas y `M` calles, `1 < N, M < 32000`, dividen una ciudad en
manzanas cuadradas. Un helicóptero vuela en línea recta de la esquina
suroeste a la noreste. Cuenta las manzanas que sobrevuela; una manzana es
el interior abierto de su cuadrado, así que tocar una esquina no cuenta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y `M`.

## Salida

El número de manzanas.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 7
```

Salida:

```
8
```

### Ejemplo 2

Entrada:

```
4 4
```

Salida:

```
3
```

## Solución

Las manzanas forman una cuadrícula de `a × b`, con `a = N − 1` y
`b = M − 1`, y el vuelo es su diagonal. Entra primero en una
manzana, y cada vez que cruza una línea de la cuadrícula entra en una
manzana nueva. Cruza las `a − 1` líneas verticales interiores y las
`b − 1` horizontales interiores, pero en una esquina interior cruza una de
cada tipo a la vez y entra en una sola manzana nueva. La diagonal pasa
por los puntos `(k·a/g, k·b/g)`, así que encuentra exactamente `g − 1`
esquinas interiores, con `g = gcd(a, b)`. En total
`1 + (a − 1) + (b − 1) − (g − 1) = a + b − gcd(a, b)`.

Euclides por restos requiere O(1+log min(a,b)) operaciones sobre palabras acotadas. La fila C++ usa `std::gcd` de libstdc++ en G++ 13.2: el mcd binario resta operandos impares y elimina potencias de dos mediante desplazamientos, con cota O(1+log max(a,b)) en operaciones de palabra. Por ejemplo, a=1 y b=2^k-1 requieren k rondas de resta mientras a sigue valiendo uno. Los operandos tienen anchura acotada bajo los límites de entrada.

La fórmula mantiene un número constante de palabras enteras acotadas.
C++/Go/Python usan estado numérico constante para gcd; Java/Rust
simples lo llaman recursivamente, con O(log min(a,b)) marcos, sin
asumir eliminación de recursión de cola. Las optimizadas iterativas
quitan esa pila. Rust simple retiene I bytes de entrada y Python la
línea; Python optimizado lee toda la entrada bruta, con pico O(I)
de lectura/split. Leer I bytes añade O(I) tiempo. La E/S nativa
optimizada directa usa estado acotado; el resultado es un entero acotado.

Detalles a tener en cuenta:

- la entrada cuenta líneas, no manzanas: hay que restar uno a cada una;
- en una cuadrícula cuadrada la diagonal pasa por todas las esquinas de
  su camino y cruza solo `a` manzanas;
- con una sola fila o columna, el vuelo cruza todas sus manzanas.

Las respuestas se compararon con un recuento columna a columna de las
manzanas bajo la diagonal, con redondeos exactos hacia abajo y hacia
arriba, para todos los `N, M ≤ 40` y en todas las pruebas.

## Soluciones optimizadas

`1139_number_theory_optimized.py`. Conserva a+b-gcd(a,b), con a=N-1,b=M-1. Calcula el mcd mediante el bucle iterativo de Euclides. Mantiene la corrección por esquinas, con O(log min(N,M)) pasos enteros acotados y estado auxiliar O(1); no es otro algoritmo geométrico. Incluye el bucle en lugar de importar math.gcd y analiza dos tokens de bytes. La mejora medida es de memoria del juez, sin afirmar que el bucle Python sea más rápido que la biblioteca nativa. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1139_number_theory.py`: tiempo 0.078 s → 0.125 s; memoria 400 KB → 220 KB.

`1139_number_theory_optimized.rs`. Conserva a+b-gcd(a,b), con a=N-1,b=M-1. Calcula el mcd mediante el bucle iterativo de Euclides. Mantiene la corrección por esquinas, con O(log min(N,M)) pasos enteros acotados y estado auxiliar O(1); no es otro algoritmo geométrico. El bucle reemplaza el mcd recursivo y la E/S numérica directa elimina el String de entrada retenido. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1139_number_theory.rs`: tiempo 0.015 s → 0.031 s; memoria 248 KB → 56 KB.

**Mediciones históricas anteriores al reenvío de comentarios.** Java optimizado conserva la fórmula, cambia Scanner por lectura
byte a byte System.in.read y gcd recursivo por un bucle. Los pares
Accepted exactos son base 0.109 s / 1592 KB y optimizado
0.093 s / 360 KB: reducción registrada de un tick, no el mismo
tiempo registrado ni aceleración garantizada.

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

`1139_number_theory_optimized.py`: puesto de tiempo 47/57 y de memoria 1/57 en esta muestra comparable. Instantánea histórica del 18 de noviembre de 2026.

`1139_number_theory_optimized.rs`: la caché exacta actual tiene
rivales elegibles y confirma puesto temporal ordinario con 56 KB.
La reducción de memoria es medida pareada, no exención de admisión.
Rust/C++/Python simples cumplen solo tiempo bajo 1 MiB; Go simple
ambas métricas pequeñas. Java simple falla y queda cubierto por
su optimizado apto por tiempo. PyPy alternativo falla tiempo y
conserva asterisco; la base CPython cubre Python.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1139_number_theory.cpp](1139_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(1 + log max(N, M)) | AC | 0.015 s | 128 KB | 11279432 |
| [1139_number_theory.go](1139_number_theory.go) | Go 1.14 x64 | number_theory | O(log min(N, M)) | AC | 0.015 s | 1060 KB | 11279433 |
| [1139_number_theory.java](1139_number_theory.java) | Java 1.8 | number_theory | O(log min(N, M)) | AC | 0.109 s | 1592 KB | 11279436 |
| [1139_number_theory.py](1139_number_theory.py) | Python 3.12 x64 | number_theory | O(log min(N, M)) | AC | 0.078 s | 400 KB | 11279435 |
| [1139_number_theory.rs](1139_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log min(N, M)) | AC | 0.015 s | 248 KB | 11279438 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1139_number_theory_optimized.java](1139_number_theory_optimized.java) | Java 1.8 | number_theory | O(log min(N, M)) | AC | 0.093 s | 336 KB | 11335810 |
| [1139_number_theory_optimized.py](1139_number_theory_optimized.py) \* | PyPy 3.10 x64 | number_theory | O(log min(N,M)) | AC | 0.125 s | 220 KB | 11324847 |
| [1139_number_theory_optimized.rs](1139_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(log min(N,M)) | AC | 0.031 s | 56 KB | 11324856 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
