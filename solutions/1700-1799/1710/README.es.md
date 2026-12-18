# 1710. ¡Borís, te equivocas!

[Timus 1710](https://acm.timus.ru/problem.aspx?space=1&num=1710) · dificultad 649 · geometry

Problema original de Alexander Ipatov (preparado por Vladimir Yakovlev), del XIII Campeonato de los Urales de Programación Competitiva, 4 de abril de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1 segundo. Memoria: 64 MB.

Borís afirma que dos triángulos son congruentes si coinciden AB, BC y
el ángulo en A, es decir, dos lados y el ángulo opuesto a uno de ellos.
Dado un triángulo ABC, imprimir YES si todo triángulo que coincide con
él de esa forma le es congruente. Si no, imprimir NO y un triángulo
A₂B₂C₂ así que no le sea congruente.

## Entrada

Los puntos A, B y C, uno por línea: coordenadas enteras de valor
absoluto hasta 100, no alineados.

## Salida

YES, o NO y los tres puntos de un contraejemplo con la mayor precisión.
Sus coordenadas deben quedar dentro de 1000 y no puede ser degenerado.
Se acepta cualquier contraejemplo.

## Evaluación

Manifiesto `judging: checker`: YES coincide con referencia y es único token; NO exige seis coordenadas finitas. Comprueba |coordenada|≤1000+10⁻⁶, errores absolutos≤10⁻⁶ en dos lados y ángulo A (radianes), área doble≥10⁻⁶ y diferencia del tercer lado≥10⁻⁶. Acepta traslación, rotación y reflexión; referencia solo aporta YES/NO, sin recalcular existencia. Rechaza NaN e infinitos antes de geometría. Regresiones permanentes: `python tests/checker.py --self-test`. Pruebas independientes usan raíces racionales exactas de círculo/recta y validan triángulos. Son tolerancias locales, no cifras adicionales del enunciado original. Ejemplos propios.

## Ejemplos

### Ejemplo 1

Entrada:

```
0 0
-3 2
5 0
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
0 0
3 4
4 0
```

Salida:

```
NO
0 0
3 4
2 0
```

## Solución

Se mantienen A, B y la dirección del rayo de A hacia C. Todo triángulo
que coincide puede moverse a esa posición, con C₂ sobre el rayo a
distancia |BC| de B. Un punto a distancia t sobre el rayo sirve cuando
t² − 2 t·(AB·u) + |AB|² − |BC|² = 0, con u el vector unitario a lo
largo de AC. Una raíz es |AC|. La otra es t′ = 2(AB·AC)/|AC| − |AC|,
pues las raíces suman 2(AB·u).

Existe un triángulo distinto justo cuando t′ > 0 y t′ ≠ |AC|. En
enteros: 2(AB·AC) > |AC|² y AB·AC ≠ |AC|². Entonces
C₂ = A + (C − A)·(2(AB·AC) − |AC|²)/|AC|². Queda sobre el rayo a menos
de 2|AB| de A, muy dentro de 1000, y el triángulo ABC₂ tiene los mismos
AB, BC y ángulo A pero otro lado AC. `O(1)`.

Trampas:

- cuando AB·AC = |AC|² la circunferencia alrededor de B toca el rayo,
  así que la otra raíz es el propio C y la respuesta es YES (test 07).
  Una prueba en coma flotante imprime fácilmente C otra vez como punto
  «distinto»;
- un ángulo obtuso o recto en A da t′ ≤ 0: YES (ejemplo 1, test 04);
- Java debe imprimir con una configuración regional fija, porque
  algunas imprimen una coma decimal.

La decisión geométrica exacta no depende del redondeo de salida.

## Soluciones optimizadas

Las versiones optimizadas leen coordenadas enteras e imprimen A y B directamente como enteros. Solo el punto reflejado requiere decimales.

Python 3.12 x64, envío 11319471. Tiempo 0,078 → 0,109 s, memoria 456 → 436 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322295 · Go 1.14 x64 №11321873 · Java 1.8 №11321949 · Rust 1.75 x64 №11321952 · Python 3.12 x64 №11322296.

Java 1.8, envío 11321999. Tiempo 0,125 → 0,093 s, memoria 1780 → 480 KB.

G++ 13.2 x64, envío 11322000. Tiempo 0,031 → 0,015 s, memoria 124 → 124 KB.

Rust obtiene las coordenadas con numeradores y denominadores enteros y formatea el resultado en un búfer fijo. Rust 1.75 x64, envío 11323313. Tiempo 0,046 → 0,046 s, memoria 260 → 60 KB.

## Notas por lenguaje

Decisiones con productos escalares y longitudes cuadradas enteros; solo se redondea salida. Diferencias≤200: |dot|≤80000, squared≤80000, |other|≤240000, |dx·other|≤48000000, seguro en 32 bits C++/Java rápidos. Distancia alternativa<2|AB|≤400√2, coordenadas absolutas<100+400√2<666<1000. Cálculo/espacio geométrico O(1); lectura completa tarda O(I); Python/Rust con lectura completa retienen O(I) bytes físicos. Salida fija O(1).

Java sencilla usa Scanner/Locale.US, rápida parser entero con búfer y double append independiente de locale. C++/Python rápidos imprimen A/B enteros y C₂ con 12 decimales. Rust rápido lee bloques 128 bytes y redondea racionales con `i128` para multiplicar por 10¹², que podría desbordar i64; búfer 96 bytes supera salida máxima menor 60 bytes. Menor memoria Accepted no implica otro algoritmo.

[Criterios actuales](../../RATING_CRITERIA.md): C++ rápido pasa tiempo 1/31; sencillo 25/31 no necesita pasar velocidad. Go 0.031 s /1084 KB cumple límites 0.046 s /1573.20 KB del único rival exacto #11185285 (0.031 s /1368 KB). Java sencilla cumple ambos top 10 puestos 9/13 y 10/13; rápida 480 KB solo tiempo 2/13. CPython 7 rivales exactos, tercero #11150446 (0.078 s /1016 KB), límite 0.093 s; base 0.078 s /456 KB cubre Python, rápida distinta 0.109 s /436 KB falla y conserva asterisco. Ambas Rust bajo 1024 KB pasan tiempo 2/2 con fallback documentado a Rust 1.45 del mismo lenguaje; sin rivales Rust 1.75 no aplica regla de cohorte exacta pequeña. Pares de mediciones y versiones sencillas intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1710_geometry.cpp](1710_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.031 s | 124 KB | 11322295 |
| [1710_geometry.go](1710_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1084 KB | 11321873 |
| [1710_geometry.java](1710_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1780 KB | 11321949 |
| [1710_geometry.py](1710_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 456 KB | 11322296 |
| [1710_geometry.rs](1710_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 260 KB | 11321952 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1710_geometry_optimized.py](1710_geometry_optimized.py) \* | Python 3.12 x64 | geometry | O(1) | AC | 0.109 s | 436 KB | 11319471 |
| [1710_geometry_optimized.java](1710_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.093 s | 480 KB | 11321999 |
| [1710_geometry_optimized.cpp](1710_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 124 KB | 11322000 |
| [1710_geometry_optimized.rs](1710_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 60 KB | 11323313 |

\* Las versiones marcadas aún pueden mejorar su clasificación.
