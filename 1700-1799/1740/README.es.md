# 1740. ¡Mejor los renos!

[Timus 1740](https://acm.timus.ru/problem.aspx?space=1&num=1740) · dificultad 138 · math

Problema original de Sergey Pupyrev (preparado por Daniil Ayzenshteyn), del XIV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

El camino al colegio electoral mide l km. Los renos pueden correr como
quieran, siempre que cada tramo de k km tarde exactamente h horas.
Hallar el menor y el mayor tiempo posible para todo el camino.

## Entrada

Los enteros l, k y h (1 ≤ k ≤ l ≤ 1000, 1 ≤ h ≤ 1000).

## Salida

El menor y el mayor tiempo, con un error de a lo sumo 10⁻⁵.

## Evaluación

Las pruebas del repositorio comparan tokens numéricos con |resultado-referencia| <= 1e-5·max(1,|referencia|), rechazan valores no finitos y comparan exactamente los tokens no numéricos.

## Ejemplos

### Ejemplo 1

Entrada:

```
17 6 4
```

Salida:

```
8.00000000 12.00000000
```

## Solución

Sea t(x) el tiempo para llegar al kilómetro x. Cada tramo de k km tarda
h horas, así que t(x + k) = t(x) + h: t crece h cada k km más una parte
que se repite cada k km. Con l = nk + r, el camino entero tarda
nh + t(r), y t(r) está entre t(0) = 0 y t(k) = h. Los renos pueden
gastar casi nada en los primeros r km de cada tramo, o casi todo, así
que las respuestas son nh y, si r > 0, (n + 1)h. `O(1)`.

En nuestro ejemplo 17=2·6+5: dos períodos suman 8 horas y los cinco kilómetros restantes pueden acercarse a 0 o 4 horas; los límites son 8 y 12.

Lo acotado entre 0 y h es el tiempo restante t(r), no la desviación periódica f(x)=t(x)−xh/k. Por ejemplo, repita períodos de dos kilómetros con 1/4 de hora en el primero y 3/4 en el segundo: cualquier tramo de dos kilómetros tarda una hora, pero f(1)=1/4−1/2=−1/4. El cálculo ya era correcto; se corrigieron siete comentarios sin alterar operaciones. Los productos no superan 10^6 y caben en 32 bits; aritmética O(1). Rust sencillo y Python optimizado leen los I bytes físicos completos, Python sencillo lee una línea completa, con O(I) máximo de entrada. Java optimizado usa búfer fijo de 1024 bytes con recargas y Rust optimizado usa entrada C y arreglo fijo de 20 dígitos. Tokens enteros y ocho decimales representan los mismos límites exactos.

Trampas:

- si k divide l, ambos límites coinciden;
- tokens enteros y ocho decimales representan los mismos valores.

## Soluciones optimizadas

`1740_math_optimized.java`. Conserva l=qk+r y los límites enteros exactos qh y (q+[r>0])h. Un búfer de 1024 bytes sustituye Scanner y decodificación. La salida añade ocho ceros decimales literales sin convertir a flotante, preservando los valores. Aritmética y espacio auxiliar O(1); mantiene la base.

Accepted histórico de los bytes Java anteriores: #11326958, Java 1.8, 0.093 s/368 KB. Cohorte guardada de 2026-11-20: tiempo 4/90, memoria 1/90; bajo 1024 KB solo importa tiempo. El lector sustituye java.util.Scanner de la base, no StreamTokenizer. Salida y recargas de 1024 bytes no cambian; el comentario corregido exige un nuevo Accepted exacto antes de certificar estos bytes.

- `1740_math_optimized.java`: 0.093 s / 368 KB; base didáctica conservada `1740_math.java`: 0.14 s / 1792 KB; cambio de tiempo -33.6%; cambio de memoria -79.5%.

La solución optimizada en C++ lee los tres números con `scanf` en lugar
de `std::cin`, así que el programa no lleva la maquinaria de `iostream`;
el cálculo y la salida son los mismos: [1740_math_optimized.cpp](1740_math_optimized.cpp).

### Mejora medida

Son parejas Accepted históricas, no admisión independiente por mejorar 30% ni prueba de aceleración portable. C++ empata tiempo y reduce memoria 72.28%; Java conserva los cambios de abajo. Python compara base CPython 3.12 con compacta PyPy 3.10: 384→188 KB pero 0.078→0.125 s, sin aislar el efecto de os._exit. Los siete archivos con comentarios corregidos esperan Accepted exacto nuevo; las parejas de tabla siguen siendo históricas y no se reasignan a bytes modificados. Se conservan las bases.

- `1740_math_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +72.28%; base: `1740_math.cpp`.

`1740_math_optimized.py`. Conserva l=q*k+r. El mínimo es q*h y el máximo (q+[r!=0])*h. Ambos son enteros: emite tokens enteros en vez de convertir a flotantes y dar ocho decimales. La comprobación numérica acepta esos valores equivalentes. Los productos no superan 10^6; tiempo y estado O(1). Reutiliza divmod para cociente y resto y evita el formato decimal. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. La pareja histórica muestra menor memoria en otro intérprete, no una medición aislada del cambio de salida. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. Se conserva el algoritmo sencillo; los bytes con comentario corregido esperan nuevo Accepted.

Frente a `1740_math.py`: tiempo 0.078 s → 0.125 s; memoria 384 KB → 188 KB.

`1740_math_optimized.rs`. Conserva l=q*k+r. El mínimo es q*h y el máximo (q+[r!=0])*h. Ambos son enteros: emite tokens enteros en vez de convertir a flotantes y dar ocho decimales. La comprobación numérica acepta esos valores equivalentes. Los productos no superan 10^6; tiempo y estado O(1). Usa cociente y resto i64 y escritura manual de enteros en vez de f64 y formato flotante de Rust. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva el algoritmo sencillo; su comentario corregido exige nuevo Accepted.

Frente a `1740_math.rs`: tiempo 0.046 s → 0.015 s; memoria 252 KB → 48 KB.

## Notas por lenguaje

Todas las familias usan los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% en las métricas aplicables; memoria propia menor de 1024 KB implica solo tiempo. Con 1–10 rivales exactos rige la referencia escasa y el mayor límite entre relativo y un tick. Se excluyen tiempos ajenos menores de 0.015 s. No hay primer puesto obligatorio ni admisión por mejorar 30%.

Para las mediciones archivadas, C++ tiene 68 rivales actuales y ambas fuentes pasan tiempo 1/69. Go tiene un rival exacto Go 1.14, #9211950 (0.031 s/1024 KB), con límites 0.046 s/1177.60 KB: la pareja archivada 0.031 s/1092 KB pasa ambos. Java tiene 89: base falla tiempo 57/90 y memoria 67/90; compacta de 368 KB pasa solo tiempo 4/90. CPython/PyPy tiene 28 rivales actuales, se aplican rangos ordinarios: base CPython de 384 KB pasa tiempo 3/29; compacta PyPy de 188 KB falla tiempo 22/29 pese a memoria 1/29, conservando su estrella.

Rust no tiene resultados ajenos elegibles ni ampliando versiones. La compacta intacta conserva Accepted exacto #11325145 (0.015 s/48 KB), pero rango numérico desconocido. La aprobación cualitativa privada anterior cita C++ compacto #11304455. Su comentario cambió, de modo que la vinculación vieja no acredita los bytes actuales del referente. Se conserva la revisión original como historia; la revalidación espera un nuevo Accepted del C++ corregido. La estrella Rust significa desconocimiento, no fallo medido. Los siete fuentes cambiados están comprobados localmente y reservados para la próxima tanda grande. Tablas conservan IDs, compiladores, veredictos y parejas tiempo/memoria anteriores; no se atribuyen nuevos resultados del juez.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math.cpp](1740_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 388 KB | 11333873 |
| [1740_math.go](1740_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11333033 |
| [1740_math.java](1740_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1760 KB | 11333875 |
| [1740_math.py](1740_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 336 KB | 11334373 |
| [1740_math.rs](1740_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 252 KB | 11333948 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math_optimized.cpp](1740_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11333874 |
| [1740_math_optimized.java](1740_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 376 KB | 11333876 |
| [1740_math_optimized.py](1740_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 188 KB | 11324913 |
| [1740_math_optimized.rs](1740_math_optimized.rs) \* | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 48 KB | 11325145 |

\* PyPy incumple la meta temporal archivada; Rust tiene rango desconocido y su revalidación espera Accepted del referente C++ corregido. Se mantienen las marcas.
