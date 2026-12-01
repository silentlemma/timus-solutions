# 1066. El extremo más bajo de una guirnalda que cuelga

[Timus 1066](https://acm.timus.ru/problem.aspx?space=1&num=1066) · dificultad 583 · math

Problema original del concurso regional ACM ICPC del noreste de Europa 2000–2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Una guirnalda de `N` lámparas (`3 ≤ N ≤ 1000`) cuelga de sus extremos.
Cada lámpara interior cuelga 1 milímetro por debajo de la altura media de
sus dos vecinas: `H(i) = (H(i−1) + H(i+1)) / 2 − 1`. La primera lámpara
está a altura `A` (`10 ≤ A ≤ 1000`, un número real). Ninguna lámpara puede
quedar bajo el suelo, aunque algunas pueden tocarlo (`H(i) ≥ 0`). Halla la
menor altura posible `B` de la última lámpara.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y `A` en una línea.

## Salida

`B`, con al menos dos cifras tras el punto decimal.

## Evaluación

El verificador local exige tokens numéricos finitos y acepta
abs(actual−expected) ≤ 0.011·max(1, abs(expected)). Es tolerancia absoluta
cerca de cero y relativa para magnitudes mayores que uno; no un límite
absoluto uniforme de 0.011. Esta es la comparación local configurada.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 15
```

Salida:

```
9.75
```

### Ejemplo 2

Entrada:

```
692 532.81
```

Salida:

```
446113.34
```

## Solución

La regla equivale a `H(i+1) = 2·H(i) − H(i−1) + 2`: la segunda diferencia
de las alturas siempre vale 2. Así que la segunda altura `x` fija toda la
guirnalda:

`H(i) = A + (i−1)·(x − A) + (i−1)·(i−2)`.

La última altura crece con `x` (su coeficiente `N − 1` es positivo), así
que la respuesta sale del menor `x` que deja todas las lámparas a altura 0
o más. Para la lámpara `k + 1` la condición `H(k+1) ≥ 0` significa
`x ≥ A − A/k − (k − 1)`, y `x` es la mayor de estas cotas para
`k = 1 … N−1` (la cota para `k = 1` es `x ≥ 0`). Luego `B = H(N)`. `O(N)`.

Detalles a tener en cuenta:

- la lámpara que toca el suelo no siempre está en el medio: la cota es
  máxima donde `A/k + k` es mínimo, cerca de `k = √A`, y cuando eso queda
  más allá del final de la guirnalda es la propia última lámpara la que
  toca el suelo y `B = 0`;
- `B` crece como `N^2` y llega a unos `10^6`, que un `double` guarda con
  holgura;
- una búsqueda binaria sobre la segunda altura también funciona, pero la
  fórmula no necesita iteraciones de búsqueda ni tolerancia.

Las respuestas se comprobaron con fracciones exactas: la recurrencia
avanzada desde la segunda altura elegida deja todas las lámparas a altura
0 o más, y una de ellas exactamente en 0.

## Notas por lenguaje

- Python halla la segunda altura con un solo `max` sobre un generador.
- Java lee `A` con `Locale.US`, así que el punto decimal se acepta sea
  cual sea la configuración regional del sistema.

## Soluciones optimizadas

Java halla la lámpara que toca el suelo mediante el mínimo entero de A/k + k cerca de la raíz cuadrada de A. Luego calcula directamente la altura final. El envío 11317218 tardó 0,093 s y usó 508 KB frente a 0,109 s y 1992 KB en la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321845 · Python 3.12 x64 №11321849 · Rust 1.75 x64 №11321850 · Go 1.14 x64 №11322191 · Java 1.8 №11322192.

Python identifica en tiempo constante la lámpara que toca el suelo al comparar los dos índices enteros cercanos a la raíz cuadrada de la primera altura. Python 3.12 x64, envío 11322406. Tiempo 0,062 → 0,078 s, memoria 452 → 404 KB.

Go localiza el mínimo de la restricción de altura cerca de la raíz cuadrada de la primera altura y calcula la última con la fórmula factorizada. Go 1.14 x64, envío 11322851. Tiempo 0,031 → 0,031 s, memoria 1100 → 300 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1066_math_parsing_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Sea I el número de bytes procesados. Java/Python/Go optimizados hacen
O(1) trabajo matemático de precisión fija tras analizar entrada, pero
leer/analizar toma O(I) tiempo y su línea/entrada completa retenida usa
O(I) espacio. Go con solo cambio de parser aún recorre N lámparas:
tiempo total O(N+I), espacio de entrada O(I). Aritmética constante no
hace constante el programa completo respecto a la longitud de entrada.

Accepted #11328659 (Go 1.14 x64): **0.015 s / 936 KB**. Comparación archivada: `1066_math.go` (Go 1.14 x64) — 0.031 s / 1100 KB (#11322191).

La revisión actual de 1066_math_parsing_optimized.go solo nombra el ancho
invariable de conversión de 64 bits y la precisión flotante por defecto
de seis cifras. Accepted #11328659 (0.015 s / 936 KB) pertenece a la
revisión anterior; este cambio de constantes espera su propio Accepted
del fuente exacto. Se conservan algoritmo matemático y versión simple.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1066_math.cpp](1066_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.001 s | 140 KB | 11321845 |
| [1066_math.go](1066_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.031 s | 1100 KB | 11322191 |
| [1066_math.java](1066_math.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 1992 KB | 11322192 |
| [1066_math.py](1066_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 452 KB | 11321849 |
| [1066_math.rs](1066_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 268 KB | 11321850 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1066_math_optimized.java](1066_math_optimized.java) | Java 1.8 | math | O(I) total time/input space; O(1) arithmetic | AC | 0.093 s | 508 KB | 11317218 |
| [1066_math_optimized.py](1066_math_optimized.py) | Python 3.12 x64 | math | O(I) total time/input space; O(1) arithmetic | AC | 0.078 s | 404 KB | 11322406 |
| [1066_math_optimized.go](1066_math_optimized.go) | Go 1.14 x64 | math | O(I) total time/input space; O(1) arithmetic | AC | 0.031 s | 300 KB | 11322851 |
| [1066_math_parsing_optimized.go](1066_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(N+I) time; O(I) input space | AC | 0.015 s | 940 KB | 11331036 |
