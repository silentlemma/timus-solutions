# 1131. Copiar un programa a N ordenadores con K cables, una copia por cable y hora

[Timus 1131](https://acm.timus.ru/problem.aspx?space=1&num=1131) · dificultad 77 · math

Problema original de Stanislav Vasiliev y Alexander Mironenko, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1131_math.cpp` — #11335760, 0.001 s / 112 KB; `1131_math.go` — #11335738, 0.031 s / 1 060 KB; `1131_math.java` — #11335741, 0.14 s / 1 564 KB; `1131_math.py` — #11335747, 0.078 s / 460 KB; `1131_math.rs` — #11335750, 0.015 s / 212 KB; `1131_math_implementation_optimized.rs` — #11335751, 0.062 s / 168 KB; `1131_math_optimized.java` — #11335753, 0.093 s / 356 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Un programa está en uno de `N` ordenadores. En una hora, un ordenador que
lo tiene puede copiarlo a otro por un cable, y hay `K` cables. Halla el
menor número de horas hasta que los `N` ordenadores tengan el programa,
con `1 ≤ N, K ≤ 10⁹`.

Límite de tiempo: 0,25 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y `K` en una línea.

## Salida

El menor número de horas.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
13 4
```

Salida:

```
5
```

## Solución

En una hora reciben el programa `min(have, K, N − have)` ordenadores
nuevos, donde `have` es el número de ordenadores que ya lo tienen; copiar
lo máximo posible cada hora es claramente lo mejor. Mientras
`have < min(N, K)`, se duplica `have` y se cuenta una hora. Si se alcanza o
supera `N`, todos los ordenadores restantes pueden recibir el programa en
esa hora y el bucle termina; que el contador supere `N` no cambia la
respuesta. Esta fase dura como mucho 30 horas. En caso contrario, cuando
`have ≥ K`, cada hora se añaden hasta `K` ordenadores, así que los
`N − have` restantes necesitan `⌈(N − have) / K⌉` horas más.
`O(log min(N, K))`.

El algoritmo de duplicación solo guarda N, K, have y hours: O(1)
palabras numéricas, sin recursión ni arreglos por ordenador. Python
con bit_length usa también un número constante de enteros acotados.
Son cotas del núcleo aritmético; leer I bytes añade O(I) tiempo. Rust
conserva todo el String y un Vec con dos enteros; Python su línea o
bytes brutos y tokens split, con pico O(I) de entrada, no un estado
por ordenador. Los demás lectores procesan tokens/búferes acotados;
la respuesta es un entero acotado con N,K<=10^9.

Detalles a tener en cuenta:

- con `N = 1` no hacen falta horas;
- con `K = 1` y `N = 10⁹` la respuesta es casi `10⁹`, así que las horas
  tras la duplicación se calculan con una división, no una a una;
- en la última hora pueden recibir el programa menos de `K` ordenadores
  (prueba 11), por lo que la división se redondea hacia arriba;
- el contador puede superar `N` durante la duplicación (prueba 05), pero
  llega como máximo a `2³⁰`; los enteros de 64 bits son seguros, aunque
  bastan los enteros de 32 bits con signo.

Las respuestas se compararon con una búsqueda binaria sobre el número de
horas en todas las pruebas y con una simulación hora a hora para todos los
`N < 200` y `K < 70`.

## Soluciones optimizadas

**Mediciones históricas anteriores al reenvío de comentarios.** La solución optimizada en Java analiza los dos números byte a byte desde
`System.in` en lugar de usar `Scanner`: 0.093 s en lugar de 0.125 s y
344 KB en lugar de 1592 KB.

`1131_math_optimized.py`. Sustituye el bucle de duplicación por d=(min(N,K)-1).bit_length(), techo exacto de log2(min(N,K)), con d=0 para un equipo o cable. Tras d horas el contador de trabajo vale 2^d y min(N,2^d) equipos tienen el programa. Se añaden max(0,ceil((N-2^d)/K)) horas; acotar la cola por cero cubre el exceso del contador sobre N. Calcula el mismo modelo de dos fases sin logaritmos flotantes. Con N,K<=10^9 la entrada cruda y aritmética acotada usan O(1) tiempo y estado. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

**Mediciones históricas anteriores al reenvío de comentarios.** Frente a `1131_math.py`: tiempo 0.078 s → 0.125 s; memoria 424 KB → 196 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1131_math_implementation_optimized.rs`. La entrada C llama al solver
y vacía explícitamente stdout de Rust al volver. También sustituye
el parser genérico por acumulación decimal directa (los negativos se
acumulan con signo). Sigue leyendo el String completo, separando
tokens y reuniendo dos enteros en un Vec. No cambian duplicación ni
división hacia arriba: no es lectura en streaming acotada ni otro
algoritmo matemático. Se conserva la base con entrada ordinaria.

**Mediciones históricas anteriores al reenvío de comentarios.** Accepted #11328944 (Rust 1.75 x64): **0.015 s / 180 KB**. Comparación archivada: `1131_math.rs` (Rust 1.75 x64) — 0.046 s / 216 KB (#11279381).

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

`1131_math_optimized.py`: puesto de tiempo 53/66 y de memoria 1/66 en esta muestra comparable. Instantánea histórica del 18 de noviembre de 2026, no regla actual.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

Los Accepted actuales del código exacto confirman las bases C++, Python
y Rust por tiempo bajo 1 MiB, y Go por ambas métricas de la muestra
pequeña. Java simple no alcanza el objetivo; su versión optimizada
lo cumple por tiempo. La versión PyPy con bit_length y la implementación
alternativa Rust no cumplen sus objetivos de tiempo y conservan sus
asteriscos. Su menor memoria no las exime del criterio de tiempo.
Las bases CPython y Rust ordinaria cubren sus familias sin copias
optimizadas idénticas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1131_math.cpp](1131_math.cpp) | G++ 13.2 x64 | math | O(log min(N, K)) | AC | 0.001 s | 112 KB | 11335760 |
| [1131_math.go](1131_math.go) | Go 1.14 x64 | math | O(log min(N, K)) | AC | 0.031 s | 1 060 KB | 11335738 |
| [1131_math.java](1131_math.java) | Java 1.8 | math | O(log min(N, K)) | AC | 0.14 s | 1 564 KB | 11335741 |
| [1131_math.py](1131_math.py) | Python 3.12 x64 | math | O(log min(N, K)) | AC | 0.078 s | 460 KB | 11335747 |
| [1131_math.rs](1131_math.rs) | Rust 1.75 x64 | math | O(log min(N, K)) | AC | 0.015 s | 212 KB | 11335750 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1131_math_optimized.java](1131_math_optimized.java) | Java 1.8 | math | O(log min(N, K)) | AC | 0.093 s | 356 KB | 11335753 |
| [1131_math_optimized.py](1131_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 196 KB | 11324846 |
| [1131_math_implementation_optimized.rs](1131_math_implementation_optimized.rs) \* | Rust 1.75 x64 | math, implementation | O(log min(N, K)) | AC | 0.062 s | 168 KB | 11335751 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
