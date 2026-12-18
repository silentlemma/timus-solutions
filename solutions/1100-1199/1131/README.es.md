# 1131. Copiar un programa a N ordenadores con K cables, una copia por cable y hora

[Timus 1131](https://acm.timus.ru/problem.aspx?space=1&num=1131) · dificultad 77 · math

Problema original de Stanislav Vasiliev y Alexander Mironenko, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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
palabras numéricas, sin recursión ni arreglos por ordenador. Son cotas del núcleo aritmético; leer I bytes añade O(I) tiempo. Rust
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

El manifiesto contiene doce casos guardados, comparados con sus respuestas esperadas. Declara una referencia C++ básica, pero ningún caso actual selecciona generador. Una simulación por horas con N,K pequeños verifica ambas fases; otra opción es búsqueda binaria del tiempo. Son métodos independientes, no pasos extra del ejecutor incluido.

## Soluciones optimizadas

La alternativa Java analiza ambos números byte a byte desde System.in en vez de Scanner. Conserva duplicación y división redondeada hacia arriba para el resto.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

Comparaciones registradas: Java: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md): puestos top diez/top 15% o referencia pequeña del compilador exacto cuando corresponde; bajo 1 MiB solo tiempo. Se conservan bases significativas sin asteriscos de objetivos de optimización.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python, Rust; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1131_math.cpp](1131_math.cpp) | G++ 13.2 x64 | math | O(log min(N, K)) | AC | 0.001 s | 112 KB | 11335760 |
| [1131_math.go](1131_math.go) | Go 1.14 x64 | math | O(log min(N, K)) | AC | 0.031 s | 1060 KB | 11335738 |
| [1131_math.java](1131_math.java) | Java 1.8 | math | O(log min(N, K)) | AC | 0.14 s | 1564 KB | 11335741 |
| [1131_math.py](1131_math.py) | Python 3.12 x64 | math | O(log min(N, K)) | AC | 0.078 s | 460 KB | 11335747 |
| [1131_math.rs](1131_math.rs) | Rust 1.75 x64 | math | O(log min(N, K)) | AC | 0.015 s | 212 KB | 11335750 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1131_math_optimized.java](1131_math_optimized.java) | Java 1.8 | math | O(log min(N, K)) | AC | 0.093 s | 356 KB | 11335753 |
