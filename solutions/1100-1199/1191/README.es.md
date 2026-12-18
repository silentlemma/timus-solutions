# 1191. ¿Pueden coincidir dos llegadas ante una puerta periódica?

[Timus 1191](https://acm.timus.ru/problem.aspx?space=1&num=1191) · dificultad 249 · dp, math

Problema original de Leonid Volkov, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos señales entran en una serie de N puertas con L minutos de diferencia. La puerta i deja pasar las señales en espera cada Ki minutos y su fase se elige independientemente. Cada señal sale en la primera apertura a partir de su llegada. Ambas tardan lo mismo en alcanzar la puerta siguiente. ¿Puede llegar la segunda a alguna puerta mientras la primera sigue esperando allí?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene L y N separados por un espacio. La segunda contiene N intervalos K₁, …, Kₙ separados por espacios. Todos son enteros positivos menores que 100.

## Salida

Escribe YES si las señales pueden coincidir y NO en caso contrario.

## Evaluación

Se compara una sola palabra en mayúsculas.

## Ejemplos

### Ejemplo 1

Entrada:

```
12 3
5 2 2
```

Salida:

```
NO
```

### Ejemplo 2

Entrada:

```
9 3
4 3 7
```

Salida:

```
YES
```

## Solución

Sean g la diferencia de llegada y K el período. Si g < K, basta elegir una espera w con g < w < K. Si g ≥ K, toda espera 0 ≤ w < K termina antes de la segunda llegada. La diferencia siguiente es K·ceil((g−w)/K), pues el viaje dura lo mismo. Sea g = qK+r, con 0 ≤ r < K. La diferencia es al menos qK y se consigue qK con w = (r+K)/2 sin empates.

Desde L se aplica f(g) = K·floor(g/K) en cada puerta. Cero indica un encuentro posible y se conserva. Cada función es no decreciente y el mínimo es alcanzable. Por inducción el recorrido mantiene la menor diferencia alcanzable hasta que sea posible coincidir. Si g = K se conserva K y el período uno mantiene toda diferencia entera. En el segundo ejemplo los mínimos son 9 → 8 → 6 → 0.

El recorrido directo tarda O(N). C++, Go y Java leen los intervalos sobre la marcha. Las versiones básicas de Rust y Python guardan O(N) datos de entrada. En el recorrido directo la diferencia nunca aumenta y todos los divisores son positivos.

PyPy empieza con el umbral 1 para que el resultado final de la recurrencia de diferencias mínimas sea positivo. Como f(g) ≥ t equivale a g ≥ K·ceil(t/K), se sustituye t por esta cota para cada período en orden inverso. El umbral nunca decrece. Si supera L, algún horario permite coincidir aunque otros puedan mantener separadas las señales. En caso contrario ningún horario lo permite. Extraer los períodos del final de la lista requiere tiempo total O(N) y espacio O(N).

## Soluciones optimizadas

Mantiene gap-=gap%interval hacia delante y YES inmediato al llegar a cero. El Java actual sustituye Scanner y decodificación por un analizador entero acotado de 1024 bytes. Aritmética, orden y retorno temprano no cambian. Tiempo O(N), espacio auxiliar O(1) y búfer fijo; no es el algoritmo inverso de Python.

Conserva solo la separación actual y la redondea hacia abajo a un múltiplo de cada intervalo siguiente. Cuando llega a cero, las operaciones posteriores no pueden alterarla y se imprime de inmediato. Tiempo máximo O(N), espacio auxiliar O(1). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

## Notas por lenguaje

El recorrido directo en CPython fue más rápido y el inverso en PyPy usó menos memoria. Ilustran dos recurrencias en intérpretes distintos. Java mejoró ambas medidas. Rust redujo la memoria con el mismo tiempo. Su evaluación es cualitativa por falta de envíos comparables en Rust.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1191_math.cpp](1191_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 124 KB | 11283443 |
| [1191_math.go](1191_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1060 KB | 11283445 |
| [1191_math.java](1191_math.java) | Java 1.8 | math | O(N) | AC | 0.125 s | 1636 KB | 11283449 |
| [1191_math.py](1191_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 352 KB | 11283447 |
| [1191_math.rs](1191_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 212 KB | 11283451 |
| [1191_dp.py](1191_dp.py) | PyPy 3.10 x64 | dp | O(N) time, O(N) input integers | AC | 0.109 s | 236 KB | 11309781 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1191_math_optimized.java](1191_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.078 s | 340 KB | 11326955 |
| [1191_math_optimized.rs](1191_math_optimized.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 52 KB | 11325089 |
