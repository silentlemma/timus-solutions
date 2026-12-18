# 2024. Elegir grupos completos de colores

[Timus 2024](https://acm.timus.ru/problem.aspx?space=1&num=2024) · dificultad 339 · sorting, combinatorics

Problema original de Nikita Sivukhin, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada posición de una cadena representa un objeto distinto; su letra
minúscula indica su color. Elige un subconjunto con como máximo `k`
colores distintos. Calcula el tamaño máximo y cuántos subconjuntos
alcanzan ese tamaño. Dos subconjuntos difieren si algún índice pertenece
solo a uno. Cambiar el orden o elegir nombres de colores ausentes no
crea otro subconjunto de objetos.

Restricciones: `1 ≤ n ≤ 100000`, `1 ≤ k ≤ 26`, colores de `a` a `z`.
Tiempo: 1 segundo. Memoria: 64 MB. El número de subconjuntos es un
entero exacto, sin módulo.

## Entrada

La primera línea contiene la cadena de colores de longitud `n`; `n` no
se da aparte. La segunda contiene `k`.

## Salida

Dos enteros separados por un espacio: el tamaño máximo y el número de
subconjuntos que alcanzan ese tamaño.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
qxyqxz
1
```

```
2 2
```

```
zzxyxzy
2
```

```
5 2
```

## Solución

Cuenta las frecuencias de los 26 colores, incluidos los ceros, y
ordénalas de mayor a menor. El tamaño máximo es la suma de las primeras
`k`. Sea `b` la frecuencia en la posición `k` de este orden.

Si `b = 0`, aparecen menos de `k` colores. Se pueden tomar todos los
objetos y existe un único subconjunto así. Elegir distintos colores
ausentes no cambia los índices.

En otro caso, sean `g` las frecuencias estrictamente mayores que `b` y
`t` las iguales a `b`. Son obligatorios los `g` grupos mayores y hay que
elegir `r = k-g` de los `t` grupos empatados en la frontera. Por tanto,
el número de opciones es `C(t,r)`.

¿Por qué bastan grupos completos? Si un color ya está elegido y falta
algún objeto de ese color, añadirlo mejora el tamaño sin aumentar el
número de colores. El conjunto anterior no podía ser óptimo. Si todavía
cabe otro color, añadir cualquier grupo positivo restante también mejora
el tamaño. Así, se eligen los `k` grupos positivos más frecuentes, o
todos cuando hay menos de `k`.

Cambiar un grupo elegido menor por otro mayor no elegido aumenta
estrictamente el tamaño. Luego todos los grupos por encima de `b` son
obligatorios, los inferiores quedan fuera y solo varían los grupos de
igual frecuencia positiva en la frontera. Cualquier elección de `r`
grupos empatados tiene el mismo tamaño. Como son no vacíos, elecciones
distintas cambian los índices de objetos. Fijados los colores, todos sus
objetos deben incluirse, sin opciones adicionales dentro de un grupo.

Para calcular el coeficiente, toma `q = min(r,t-r)`, inicia `ways = 1` y
aplica `ways = ways * (t-i+1) / i` para `i = 1..q`. Cada resultado es
`C(t,i)`, por lo que la división es exacta. Multiplica con enteros
amplios, sin factoriales: el máximo final es `C(26,13) = 10400600`, pero
`26!` no cabe en 64 bits.

El primer ejemplo tiene frecuencias q=2, x=2, y=1, z=1. Con un color se toma el grupo completo q o x, de tamaño 2, por lo que hay dos subconjuntos óptimos. El segundo tiene z=3, x=2, y=2: todos los objetos z son obligatorios y el segundo grupo puede ser x o y, tamaño 5 de dos maneras.

Para un alfabeto de tamaño `σ`, el tiempo es `O(n + σ log σ)` y las
frecuencias ocupan `O(σ)`. Aquí `σ = 26`, así que el tiempo es `O(n)`.
Los programas guardan la cadena: su memoria adicional total es `O(n +
σ)`, es decir, `O(n)` con este alfabeto fijo. Una alternativa es una
mochila sobre grupos completos con límite de colores, con `O(σk)`
trabajo después del recuento, útil como comprobación independiente.

Trampas:

- Se limita el número de colores distintos, no el número de objetos.
- Los objetos de un mismo color tienen índices distintos, pero el grupo
  elegido es completo.
- Cuenta subconjuntos, no permutaciones. Las frecuencias cero no añaden
  opciones.
- Resuelve los empates en la frontera, incluidos `k = 1` y `k = 26`.
- No uses factoriales ni coma flotante para este recuento exacto.

## Soluciones optimizadas

C++ y Rust cuentan las frecuencias mientras leen la palabra, sin guardarla. Ordenan los 26 contadores y buscan el tramo igual al umbral. La misma recurrencia multiplicativa del binomial cuenta las selecciones entre los colores empatados. El producto intermedio no supera 26·C(26, 13) y cabe en 32 bits.

Java reutiliza el sencillo apto [2024_sorting_combinatorics.java](2024_sorting_combinatorics.java), #11328363 (0.093 s / 1224 KB), con puestos guardados tiempo 1/61 y memoria 4/61: ambas métricas cumplen la regla ordinaria compartida. Go usa [2024_combinatorics_parsing_optimized.go](2024_combinatorics_parsing_optimized.go), #11329328 (0.015 s / 1468 KB). Su único rival del Go 1.14 exacto #10788003 (0.015 s / 1540 KB) da límites obligatorios 0.031 s y 1771.00 KB, ambos cumplidos. Go sencillo #11292833 (0.046 s / 1772 KB) excede ambos y permanece didáctico. Python usa [2024_sorting_combinatorics_optimized.py](2024_sorting_combinatorics_optimized.py), #11328620 (0.078 s / 876 KB). Seis rivales del CPython 3.12 exacto seleccionan el tercero #11152194 (0.078 s / 1068 KB), límite temporal 0.093 s. Nuestra memoria bajo 1024 KB se exime; Python sencillo #11292836 (0.109 s / 776 KB) excede el tiempo. Los puestos de familia no sustituyen estas comparaciones obligatorias de muestra pequeña. Se conservan todas las bases significativas, sin duplicar fuentes aptos.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2024_sorting_combinatorics_optimized.py`. Se cuenta la letra mediante la operación integrada de cadenas, conservando la fórmula original. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328620 (Python 3.12 x64): **0.078 s / 876 KB**. Comparación archivada: `2024_sorting_combinatorics.py` (Python 3.12 x64) — 0.109 s / 776 KB (#11292836).


`2024_combinatorics_parsing_optimized.go`. Una sola letra se resuelve con máximo y empates y todo el alfabeto con la longitud total. Los demás límites conservan el orden de frecuencias y la cuenta binomial exacta. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

Accepted #11329328 (Go 1.14 x64): **0.015 s / 1468 KB**.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

C++, Go y Rust usan enteros de 64 bits para el coeficiente; Java usa
`long` y Python enteros exactos. Las sumas caben en enteros ordinarios.
Java ordena de menor a mayor y toma las últimas `k` frecuencias; los
demás toman las primeras `k` en orden descendente. Go usa `fmt.Fscan`
con lectura con búfer, que admite un token de 100000 caracteres sin el
límite predeterminado de Scanner. CPython hace el mismo recorrido
lineal.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2024_sorting_combinatorics.cpp](2024_sorting_combinatorics.cpp) | G++ 13.2 x64 | sorting, combinatorics | O(n) | AC | 0.015 s | 668 KB | 11292830 |
| [2024_sorting_combinatorics.go](2024_sorting_combinatorics.go) | Go 1.14 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 1772 KB | 11292833 |
| [2024_sorting_combinatorics.java](2024_sorting_combinatorics.java) | Java 1.8 | sorting, combinatorics | O(n) | AC | 0.093 s | 1224 KB | 11328363 |
| [2024_sorting_combinatorics.py](2024_sorting_combinatorics.py) | Python 3.12 x64 | sorting, combinatorics | O(n) | AC | 0.109 s | 776 KB | 11292836 |
| [2024_sorting_combinatorics.rs](2024_sorting_combinatorics.rs) | Rust 1.75 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 472 KB | 11292855 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2024_sorting_combinatorics_optimized.cpp](2024_sorting_combinatorics_optimized.cpp) | G++ 13.2 x64 | sorting, combinatorics | O(n) | AC | 0.015 s | 120 KB | 11310461 |
| [2024_sorting_combinatorics_optimized.rs](2024_sorting_combinatorics_optimized.rs) \* | Rust 1.75 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 212 KB | 11310463 |
| [2024_sorting_combinatorics_optimized.py](2024_sorting_combinatorics_optimized.py) | Python 3.12 x64 | sorting, combinatorics | O(n) | AC | 0.078 s | 876 KB | 11328620 |
| [2024_combinatorics_parsing_optimized.go](2024_combinatorics_parsing_optimized.go) | Go 1.14 x64 | combinatorics, parsing | O(n) | AC | 0.015 s | 1468 KB | 11329328 |

\* Accepted. La tabla guardada completa de Rust no tiene rivales elegibles ni tras recurrir a todas las versiones: clasificación numérica desconocida, no fallo medido. Se aplica la aprobación cualitativa existente al optimizado #11310463 frente a C++ #11310461, con fuentes y condición inglesa vinculadas sin cambios. Es la revisión por lotes asistida por modelo con adjudicación manual de observaciones o respuestas inválidas, no una nueva prueba individual independiente. Se conserva el marcador desconocido existente; la aprobación no inventa un puesto numérico.
