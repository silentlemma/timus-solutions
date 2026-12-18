# 1225. Filas de franjas blancas, azules y rojas

[Timus 1225](https://acm.timus.ru/problem.aspx?space=1&num=1225) · dificultad 35 · dp

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

Las recurrencias retienen dos acumuladores enteros, `O(1)` entradas aritméticas. Para N≤45 el máximo 2269806340 cabe en tipos de 64 bits y los enteros Python también están acotados. Hacen O(N) sumas más lectura/búferes y formato. Rust conserva una línea; Python asigna temporalmente texto o bytes al convertir el entero, mientras Go optimizado conserva su búfer explícito de entrada: añadir O(I) espacio para I bytes, sin llamar constante a todo lector. El Python de función generadora usa O(N) bits de numerador/división/resultado, hasta 2945 bits de numerador aquí; una división no es trabajo constante para N arbitrario.

Detalles a tener en cuenta:

- una sola franja puede ser blanca o roja pero no azul, así que
  `f(1) = 2`;
- para `N = 45` la cuenta es 2.269.806.340, más de lo que cabe en enteros
  de 32 bits con signo.

La fórmula se comprobó por fuerza bruta con todas las coloraciones de
hasta 12 franjas, y cada `N` de 1 a 45 se comparó con una solución
escrita aparte.

## Soluciones optimizadas

**Python: función generadora.** Alternativa exacta por función generadora: 2·Fib(N) banderas. B=2^64 permite extraer coeficiente N−1 de 1/(1−x−x²) como floor(B^(N+1)/(B²−B−1)) mod B y duplicar. Para 1≤N≤45 coeficientes caben en dígito B y cola positiva menor que uno no acarrea. Sin flotantes ni respuestas incrustadas. Una división de enteros O(N) bits, numerador hasta 2945 bits; no costo constante para N ilimitado. Conserva recurrencia didáctica.

La solución optimizada en Java analiza el número byte a byte desde `System.in` en lugar de usar `Scanner`.

**Go.** Se conservan el algoritmo y sus casos límite. Se sustituye fmt por lectura decimal del único entero de entrada y un segmento preasignado con capacidad de 24 bytes para una respuesta decimal y su salto de línea, escrito en una sola operación. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Comparaciones registradas: Java: menos tiempo y memoria; Python: menos tiempo a costa de más memoria; Go: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

La versión Python con función generadora y la recurrencia iterativa son algoritmos distintos. Solo la primera necesita división de enteros grandes; las versiones recurrentes mantienen dos acumuladores. Las optimizaciones de Go y Java conservan la recurrencia y cambian el análisis o la salida.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1225_dp.cpp](1225_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 128 KB | 11283710 |
| [1225_dp.go](1225_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1072 KB | 11283711 |
| [1225_dp.java](1225_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 1576 KB | 11283713 |
| [1225_dp.py](1225_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.093 s | 372 KB | 11283712 |
| [1225_dp.rs](1225_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 216 KB | 11283714 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1225_dp_optimized.java](1225_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 316 KB | 11303728 |
| [1225_math_optimized.py](1225_math_optimized.py) | Python 3.12 x64 | math | One O(N)-bit integer division; O(N) bits | AC | 0.062 s | 660 KB | 11336122 |
| [1225_dp_optimized.go](1225_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.015 s | 924 KB | 11330987 |
