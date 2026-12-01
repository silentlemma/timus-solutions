# 1335. La Tesis Blanca

[Timus 1335](https://acm.timus.ru/problem.aspx?space=1&num=1335) · dificultad 182 · math

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado N, 2 ≤ N ≤ 30 000, hay que hallar tres números enteros distintos A,
B y C entre N² y (N + 1)², ambos incluidos, tales que A² + B² sea
divisible por C, o imprimir `No solution` si no los hay. Se acepta
cualquier terna así.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

El número N.

## Salida

A, B y C, o `No solution`.

## Comprobación

El comprobador del repositorio exige tres enteros distintos A,B,C en [N²,(N+1)²] y verifica (A²+B²) mod C=0. Siempre existe una terna; No solution no se acepta.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
```

Salida:

```
8 6 4
```

### Ejemplo 2

Entrada:

```
1000
```

Salida:

```
1000000 1000756 1000976
```

## Solución

Se toma C = N² + 1, A = N² y B = N² + N + 1. Módulo C el primer número
es −1 y el segundo es N, así que A² + B² ≡ 1 + N², que es el propio C,
y la suma es divisible por C. Los tres están entre N² y (N + 1)², ya que
N² + N + 1 < N² + 2N + 1, y son distintos para todo N ≥ 1. Por tanto la
respuesta existe siempre y `No solution` nunca ocurre. `O(1)`.

La terna se encontró listando todas las soluciones con A = N² para N
pequeños y viendo que (N² + N + 1, N² + 1) aparecía siempre.

Detalles a tener en cuenta:

- los números llegan a unos 9 · 10⁸, y sus cuadrados, que solo necesita
  el comprobador, a 8 · 10¹⁷, más de lo que caben en 32 bits;
- los ejemplos muestran otras ternas; se acepta cualquiera correcta.

## Soluciones optimizadas

`1335_math_optimized.java`. Conserva A=N², B=N²+N+1, C=N²+1. Calcula una vez N² en int: N<=30000 limita la salida máxima a 900030001. Búferes de entrada/salida de 1024 bytes y arreglo de dígitos evitan concatenación e impresión long general. Conserva la identidad modular y prueba de valores distintos; aritmética acotada y espacio O(1). Todos los N=2..30000 se comprobaron con identidad independiente de 64 bits.

Java #11327452 registra `0.093 s / 356 KB`, puesto temporal 4/41:
cumple el criterio común de sólo tiempo bajo 1024 KB y no lleva
asterisco. #11307311 `0.109 s / 360 KB` es otro par histórico.
Se conservan las fuentes didácticas.

- `1335_math_optimized.java`: 0.093 s / 356 KB; base didáctica conservada `1335_math.java`: 0.125 s / 1612 KB.

### Mejora medida

Las comparaciones emparejadas describen cambios observados, no una
regla separada de admisión por mejora del 30%. Cada par procede de
un solo Accepted; una reducción negativa significa mayor coste.
Se conservan las bases útiles.

`1335_math_optimized.py`. Conserva A=N², B=N²+N+1, C=N²+1 y calcula N² una vez. Módulo C los dos primeros son -1 y N, así que A²+B² es divisible por C; para N>=2 son distintos y pertenecen al intervalo. Aritmética acotada y espacio O(1). Reutiliza el cuadrado calculado y emite los tres enteros en una llamada. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1335_math.py`: tiempo 0.078 s → 0.125 s; memoria 392 KB → 168 KB.

`1335_math_optimized.rs`. Conserva A=N², B=N²+N+1, C=N²+1 y calcula N² una vez. Módulo C los dos primeros son -1 y N, así que A²+B² es divisible por C; para N>=2 son distintos y pertenecen al intervalo. Aritmética acotada y espacio O(1). Usa i64 con signo y salida numérica directa; N<=30000 mantiene todos los valores muy por debajo del límite de i64. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1335_math.rs`: tiempo 0.046 s → 0.015 s; memoria 244 KB → 56 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1335_math_parsing_optimized.go`. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11328885 (Go 1.14 x64): **0.015 s / 908 KB**. Comparación archivada: `1335_math.go` (Go 1.14 x64) — 0.031 s / 1064 KB (#11285028).

## Notas por lenguaje

Se aplican los [criterios comunes](../../RATING_CRITERIA.md), sin
primer puesto separado ni admisión sólo por mejora. Se excluyen
tiempos rivales inferiores a 0.015 s; los empates comparten puesto.
El grupo pequeño de versión exacta sustituye puestos por referencia,
con tolerancia temporal del 15%/un tick.

PyPy #11324910 `0.125 s / 168 KB` tiene tiempo 18/26: supera diez
y ceil(0.15·26)=4, por lo que conserva el asterisco pese a memoria
1/26. CPython base cumple la tercera referencia entre diez rivales
exactos, límite temporal 0.093 s. Go rápido usa 908 KB y cumple
sólo por tiempo: dos rivales exactos, segunda referencia 0.031 s.
Rust recurre al fallback documentado de versiones antiguas del mismo
lenguaje con un rival; ambas versiones cumplen puestos temporales.
Hay un rival Rust elegible: la mejora medida no es su única admisión.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math.cpp](1335_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285027 |
| [1335_math.go](1335_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1064 KB | 11285028 |
| [1335_math.java](1335_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1612 KB | 11285030 |
| [1335_math.py](1335_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 392 KB | 11285029 |
| [1335_math.rs](1335_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 244 KB | 11285032 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math_optimized.java](1335_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11327452 |
| [1335_math_optimized.py](1335_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 168 KB | 11324910 |
| [1335_math_optimized.rs](1335_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11325094 |
| [1335_math_parsing_optimized.go](1335_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 908 KB | 11328885 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
