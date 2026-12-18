# 1500. Permisos de paso

[Timus 1500](https://acm.timus.ru/problem.aspx?space=1&num=1500) · dificultad 641 · bitmask

Problema original de Magaz Asanov, Alexander Mironenko, Anton Botov y Evgeny Krokhalev, del cuarto de final de Ekaterimburgo del XXXI ACM ICPC, 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una ciudad tiene N cruces (2 ≤ N ≤ 30) unidos por M tramos de calle,
cada uno de una de K categorías (1 ≤ K ≤ 20); dos cruces pueden estar
unidos por calles de varias categorías. Un permiso de una categoría
deja circular por todas sus calles. Hay que hallar el menor número de
permisos que permiten ir del cruce 0 al cruce 1 y dar sus categorías.

Límite de tiempo: 2.5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene enteros K, N y M. Cada una de las siguientes M líneas da enteros u, v y c de una carretera no dirigida: 0 <= u,v < N y 0 <= c < K. No se repite una categoría para la misma pareja no ordenada; categorías distintas pueden unirla. Se garantiza conexión entre 0 y 1 al usar todas las categorías, por lo que siempre existe un conjunto factible.

## Salida

El número de permisos y luego las categorías. Se acepta cualquier
conjunto mínimo.

## Comprobación

El verificador exige el mínimo de la referencia y exactamente esa cantidad de categorías enteras distintas en 0..K-1. Recorre las carreteras no dirigidas de esas categorías y exige llegar de 0 a 1. Acepta cualquier conjunto mínimo factible sin imponer el orden de referencia; rechaza categorías extra, duplicadas o fuera de rango.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 5 6
0 2 0
0 2 1
2 1 3
0 3 2
3 4 2
4 1 2
```

Salida:

```
1
2
```

## Solución

Enumere conjuntos de categorías por cardinalidad creciente y compruebe conexión de 0 a 1. El primero factible es mínimo porque ya se agotaron las cardinalidades menores.

La prueba de un conjunto debe ser rápida. Para cada cruce u y categoría
c se guarda la máscara de los cruces unidos a u por una calle de
categoría c. Los vecinos de u bajo un conjunto entero son la unión de
esas máscaras; está precalculada para cada subconjunto de las diez
categorías bajas y de las diez altas, así que bastan dos consultas. Una
búsqueda desde el cruce 0 hace crecer la máscara de cruces alcanzados y
se detiene en cuanto contiene el cruce 1. `O(I + N(K+T) + 2^K(N+K))`.

Se cuentan también enumeración y memoria. Sean I los bytes de entrada, a=min(K,10), b=K-a y T=2^a+2^b. Las tablas sencillas requieren O(NT+NK) palabras y preprocesamiento tras leer. C++/Go/Java/Rust sencillos recorren los 2^K en cada cardinalidad: O(K·2^K) operaciones; Python forma máscaras de combinaciones, también hasta O(K·2^K). Cada prueba de conexión visita hasta N vértices. Una cota total segura es O(I+N(K+T)+2^K(N+K)), con O(N(K+T)+K) estado; lectores completos añaden O(I), Python sencillo también O(M) enteros/referencias de carreteras. Con N<=30,K<=20 cada máscara cabe en una palabra.

Rust, Java y Python optimizados, como Go, usan cuatro grupos de cinco bits (128 entradas por vértice) y prueban primero las categorías obligatorias. Con Q opcionales hay hasta 2^Q pruebas y O(K·2^Q) sobrecoste conservador de combinación/recursión, más O(KN) pruebas previas. Java usa tabla int plana y entrada de bytes; Rust tablas uint32 de capacidad fija 30 y elección recursiva de bits; Python listas anidadas, entrada por líneas y combinaciones itertools de bits opcionales. C++ optimizado usa tablas pequeñas sin reducción obligatoria y genera directamente sucesores de cardinalidad fija. Reducen memoria, no el peor caso exponencial; estado O(128N+K), con capacidad de 30 filas reservada por C++/Go/Rust. Entrada se cuenta aparte.

Detalles a tener en cuenta:

- la ruta más corta no siempre es la más barata: una ruta larga por una
  categoría gana a una corta por dos (prueba 04);
- un par de cruces puede tener calles de varias categorías, y basta con
  cualquiera de ellas (pruebas 01, 03);
- cuando la respuesta necesita las 20 categorías se prueban casi todos
  los conjuntos, así que cada prueba debe reducirse a unas pocas
  consultas a tablas (gen2).

## Notas por lenguaje

- Python se ejecuta con PyPy: la cadena que necesita las 20 categorías
  tarda unos 1,25 s con CPython y unos 0,14 s con PyPy.

## Soluciones optimizadas

La versión optimizada en C++ divide las categorías de vías en cuatro grupos de cinco. Una tabla guarda los vecinos de cada cruce para cualquier subconjunto de un grupo. Cuatro consultas permiten reunirlos. Las máscaras se enumeran por número creciente de categorías hasta encontrar la primera que conecta la casa y el trabajo. Las métricas corresponden al envío 11317075.

Go precalcula los vecinos de cuatro grupos de categorías e identifica aquellas cuya eliminación desconecta los extremos. Después enumera solo combinaciones de categorías opcionales.

El envío 11318111 en Rust tardó 0.031 s y usó 472 KB. La versión sencilla tardó 0.171 s y usó 664 KB.

Una categoría es obligatoria si eliminarla del conjunto completo desconecta los extremos. Una vez fijadas esas categorías, enumerar por número de categorías opcionales sigue dando el mínimo.

El envío 11318116 en Java tardó 0.109 s y usó 428 KB. La versión sencilla tardó 0.312 s y usó 6096 KB.

El envío 11318122 en PyPy tardó 0.25 s y usó 3572 KB. La versión sencilla tardó 0.75 s y usó 4452 KB.

**Envíos de las versiones optimizadas en Timus**

`1500_bitmask_optimized.go` (Go 1.14 x64) №11317225.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322153 · Go 1.14 x64 №11322156 · Java 1.8 №11322157 · Rust 1.75 x64 №11322158 · PyPy 3.10 x64 №11322159.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1500_bitmask.cpp](1500_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.125 s | 560 KB | 11322153 |
| [1500_bitmask.go](1500_bitmask.go) | Go 1.14 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.187 s | 1616 KB | 11322156 |
| [1500_bitmask.java](1500_bitmask.java) | Java 1.8 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.312 s | 6096 KB | 11322157 |
| [1500_bitmask.py](1500_bitmask.py) | PyPy 3.10 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.75 s | 4452 KB | 11322159 |
| [1500_bitmask.rs](1500_bitmask.rs) | Rust 1.75 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.171 s | 664 KB | 11322158 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1500_bitmask_optimized.cpp](1500_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.062 s | 128 KB | 11317075 |
| [1500_bitmask_optimized.go](1500_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.031 s | 1388 KB | 11317225 |
| [1500_bitmask_optimized.rs](1500_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.031 s | 472 KB | 11318111 |
| [1500_bitmask_optimized.java](1500_bitmask_optimized.java) | Java 1.8 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.109 s | 428 KB | 11318116 |
| [1500_bitmask_optimized.py](1500_bitmask_optimized.py) | PyPy 3.10 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.25 s | 3572 KB | 11318122 |
