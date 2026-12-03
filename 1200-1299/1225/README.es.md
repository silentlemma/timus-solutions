# 1225. Filas de franjas blancas, azules y rojas

[Timus 1225](https://acm.timus.ru/problem.aspx?space=1&num=1225) · dificultad 35 · dp

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `1225_math.py` — #11336122, 0.062 s / 660 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Una fila de `N ≤ 45` franjas se hace con franjas blancas, azules y rojas.
Dos franjas vecinas no comparten color, y una franja azul debe estar
entre una blanca y una roja. Hay que contar las filas posibles.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero positivo `1 ≤ N ≤ 45`, el número de franjas.

## Salida

El número de filas.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
16
```

## Solución

Una franja azul necesita vecinas a ambos lados, así que una fila nunca
acaba en azul; acaba en blanco o en rojo. Sea `f(n)` el número de filas
válidas de longitud `n`. Antes de una última franja blanca hay o una
roja, que cierra una fila válida de longitud `n − 1` acabada en rojo, o
una azul precedida de una roja, que cierra una fila válida de longitud
`n − 2` acabada en rojo; lo mismo vale para el rojo con los colores
cambiados. Por simetría, la mitad de las filas de cada longitud acaba en
rojo, así que `f(n) = f(n − 1) + f(n − 2)` con `f(1) = f(2) = 2`: el
doble de los números de Fibonacci. `O(N)`.

Las recurrencias retienen dos acumuladores enteros, `O(1)` entradas aritméticas. Para N≤45 el máximo 2269806340 cabe en tipos de 64 bits y los enteros Python también están acotados. Hacen O(N) sumas más lectura/búferes y formato. Rust conserva una línea; Python y Go optimizado retienen bytes de entrada: añadir O(I) espacio para I bytes, sin llamar constante a todo lector. El Python de función generadora usa O(N) bits de numerador/división/resultado, hasta 2945 bits de numerador aquí; una división no es trabajo constante para N arbitrario.

Detalles a tener en cuenta:

- una sola franja puede ser blanca o roja pero no azul, así que
  `f(1) = 2`;
- para `N = 45` la cuenta es 2.269.806.340, más de lo que cabe en enteros
  de 32 bits con signo.

La fórmula se comprobó por fuerza bruta con todas las coloraciones de
hasta 12 franjas, y cada `N` de 1 a 45 se comparó con una solución
escrita aparte.

## Soluciones optimizadas

`1225_math.py`. Alternativa exacta por función generadora: 2·Fib(N) banderas. B=2^64 permite extraer coeficiente N−1 de 1/(1−x−x²) como floor(B^(N+1)/(B²−B−1)) mod B y duplicar. Para 1≤N≤45 coeficientes caben en dígito B y cola positiva menor que uno no acarrea. Sin flotantes ni respuestas incrustadas. Una división de enteros O(N) bits, numerador hasta 2945 bits; no costo constante para N ilimitado. Conserva recurrencia didáctica.

**Mediciones históricas.** El fuente exacto de entonces `1225_math.py`, CPython 3.12 #11327782, registra 0.062 s / 644 KB. Puestos guardados 2026-11-20: tiempo 5/366, memoria 329/366. Cumple solo tiempo bajo 1024 KB sin meta separada ni asterisco. La recurrencia sencilla de entonces #11283712 es 0.093 s / 372 KB: la matemática seleccionada registra menos tiempo y más memoria. La recurrencia distinta conservada `1225_dp_optimized.py` tiene su propio PyPy 3.10 #11324831 de 0.140 s / 224 KB; no es comprobante del algoritmo matemático ni se combina su memoria con tiempo CPython.

**Mediciones históricas.** - `1225_math.py`: 0.062 s / 644 KB; base didáctica conservada `1225_dp.py` (Python 3.12 x64): 0.093 s / 372 KB.

La solución optimizada en Java analiza el número byte a byte desde
`System.in` en lugar de usar `Scanner`: 0.093 s en lugar de 0.125 s y
316 KB en lugar de 1576 KB.

`1225_dp_optimized.py` conserva recurrencia de dos acumuladores y O(N) sumas, lee bytes y vacía stdout antes de os._exit(0). PyPy 0.140 s / 224 KB frente a CPython base 0.093 s / 372 KB es una observación entre intérpretes/ejecuciones, no experimento aislado que pruebe ahorro causado por exit o parsing. Se conservan fuente y recurrencia sencilla; terminar no garantiza aceleración portátil ni cambia complejidad.

Frente a `1225_dp.py`: tiempo 0.093 s → 0.14 s; memoria 372 KB → 224 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1225_dp_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por lectura decimal del único entero de entrada y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328525 (Go 1.14 x64): **0.015 s / 920 KB**. Comparación archivada: `1225_dp.go` (Go 1.14 x64) — 0.031 s / 1072 KB (#11283711).

El Go optimizado existente ya está verificado por su Accepted #11330987: 0.015 s / 924 KB. Esos bytes incluyen la capacidad de salida con nombre y la recurrencia iterativa; no queda un reenvío Go pendiente.

## Notas por lenguaje

**Mediciones históricas.** Los [criterios compartidos](../../RATING_CRITERIA.md) y caché exacta confirman C++ sencillo, ambos Go, Java optimizado, CPython matemático y Rust sencillo. Java/Python sencillos quedan didácticos sin estrella; PyPy distinto falla tiempo y mantiene marca. Bajo 1024 KB solo cuenta tiempo; Go sencillo con 1072 KB requiere ambas. Go/Rust usan referencias exactas aplicables. Los puestos PyPy previos 363/366 tiempo y 2/366 memoria son históricos, no meta de entonces separada de primer puesto o 30%.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1225_dp.cpp](1225_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 128 KB | 11283710 |
| [1225_dp.go](1225_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1072 KB | 11283711 |
| [1225_dp.java](1225_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 1576 KB | 11283713 |
| [1225_dp.py](1225_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.093 s | 372 KB | 11283712 |
| [1225_dp.rs](1225_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 216 KB | 11283714 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1225_dp_optimized.java](1225_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 316 KB | 11303728 |
| [1225_dp_optimized.py](1225_dp_optimized.py) \* | PyPy 3.10 x64 | dp | O(N) | AC | 0.14 s | 224 KB | 11324831 |
| [1225_math.py](1225_math.py) | Python 3.12 x64 | math | One O(N)-bit integer division; O(N) bits | AC | 0.062 s | 660 KB | 11336122 |
| [1225_dp_optimized.go](1225_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.015 s | 924 KB | 11330987 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
