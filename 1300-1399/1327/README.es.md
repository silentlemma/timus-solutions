# 1327. Contar los días impares

[Timus 1327](https://acm.timus.ru/problem.aspx?space=1&num=1327) · dificultad 47 · math

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un ordenador pierde un fusible cada día laborable impar: el día 1,
luego el día 3, el día 5 y así sucesivamente. Hay que contar los
fusibles perdidos del día A al día B, ambos incluidos,
1 ≤ A ≤ B ≤ 10 000.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros A en la primera línea y B en la segunda, 1 ≤ A ≤ B ≤ 10000.

## Salida

El número de fusibles.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
9
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
20
30
```

Salida:

```
5
```

## Solución

Los días 1 a x contienen ⌊(x + 1) / 2⌋ días impares. Los días impares
de A a B son los que hay hasta B menos los que hay hasta A − 1, lo que
da ⌊(B + 1) / 2⌋ − ⌊A / 2⌋. `O(1)`.

Detalles a tener en cuenta:

- un intervalo de un solo día da 1 si el día es impar y 0 si es par
  (pruebas 03 y 04);
- los dos extremos cuentan cuando son impares (pruebas 01 y 07).

## Soluciones optimizadas

La solución optimizada en Java analiza los dos números byte a byte desde
`System.in` en lugar de usar `Scanner`: 0.078 s en lugar de 0.109 s y
304 KB en lugar de 1624 KB.

`1327_math_optimized.py`. Conserva la diferencia de prefijos de días impares, (B+1)//2-A//2. Analiza ambos extremos acotados como tokens de bytes en vez de dos llamadas de entrada de texto. La aritmética ocupa O(1) tiempo y espacio auxiliar. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1327_math.py`: tiempo 0.062 s → 0.125 s; memoria 404 KB → 208 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1327_parsing_optimized.go`. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11329104 (Go 1.14 x64): **0.015 s / 796 KB**. Comparación archivada: `1327_math.go` (Go 1.14 x64) — 0.031 s / 1060 KB (#11284982).

## Notas por lenguaje

La instantánea guardada del 18 de noviembre de 2026 es evidencia
histórica, no una tabla en vivo. Se aplican los
[criterios comunes](../../RATING_CRITERIA.md): top diez o top 15%
en todas las métricas necesarias. Con menos de 1024 KB sólo cuenta
el tiempo; de lo contrario cuentan tiempo y memoria. No hay una
exigencia separada de primer puesto ni admisión por mejora del 30%.
Se excluyen rivales más rápidos que 0.015 s, sin elevar su tiempo
a ese suelo; resultados iguales comparten puesto.

Con 1–10 rivales en la versión exacta se elige la referencia
min(3, número de rivales), sustituyendo la prueba de puestos. El
margen temporal es el mayor entre 15% y un tick mostrado; el de
memoria, cuando sea obligatorio, es 15%. Go tiene dos rivales y
Rust uno, con límite efectivo de 0.031 s. Go sencillo, 1060 KB,
también cumple su límite de 1108.60 KB; Go optimizado y Rust sólo
comparan tiempo.

`1327_math_optimized.py` se conserva en PyPy 3.10: puesto temporal
90/102 y de memoria 1/102. Sus 208 KB activan sólo tiempo; 90 supera
tanto diez como el corte top 15% de 16, por lo que conserva el asterisco.
La base CPython 3.12 ya cumple con puesto temporal 1/102. Java
optimizado cumple con puesto temporal 5/548 y 304 KB. Los registros
Python `0.062 s / 404 KB` y `0.125 s / 208 KB` proceden de intérpretes
distintos y Accepted de sus respectivos códigos exactos: no aíslan
el efecto de os._exit ni prueban una aceleración portátil.

`1327_parsing_optimized.go` comparte `integerScratchBytes = 24` entre sus dos búferes decimales. Es una elección de nombres, no una exigencia del lint actual. Su Accepted del código actual es #11330988 (0.031 s / 784 KB). El anterior #11329104 corresponde a los bytes previos y es histórico; la versión actual ya no espera verificación. Se conservan algoritmos y comentarios sustantivos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1327_math.cpp](1327_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11284981 |
| [1327_math.go](1327_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11284982 |
| [1327_math.java](1327_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1624 KB | 11284984 |
| [1327_math.py](1327_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 404 KB | 11284983 |
| [1327_math.rs](1327_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 236 KB | 11284985 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1327_math_optimized.java](1327_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 304 KB | 11303741 |
| [1327_math_optimized.py](1327_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 208 KB | 11324836 |
| [1327_parsing_optimized.go](1327_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.031 s | 784 KB | 11330988 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
