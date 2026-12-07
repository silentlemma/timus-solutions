# 1079. El mayor término de la sucesión de Stern hasta n

[Timus 1079](https://acm.timus.ru/problem.aspx?space=1&num=1079) · dificultad 112 · dp

Problema original de Emil Kelevedzhiev, del Torneo de Informática del Festival Matemático de Invierno, Varna 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La sucesión es `a₀ = 0`, `a₁ = 1`, `a₂ᵢ = aᵢ` y `a₂ᵢ₊₁ = aᵢ + aᵢ₊₁` para
`i ≥ 1`. Para cada `n` dado (`1 ≤ n ≤ 99 999`) imprime el mayor de
`a₀, a₁, …, aₙ`.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Hasta diez líneas con `n` y luego una línea con 0.

## Salida

El máximo para cada `n`, uno por línea.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
17
0
```

Salida:

```
3
5
```

## Solución

Cada término solo usa términos de índice menor, así que una pasada de 2 a
99 999 llena toda la tabla, y un máximo acumulado
`best[i] = max(best[i − 1], aᵢ)` responde todas las consultas de una vez.
`O(N)` para la tabla, `O(1)` por consulta.

Sea Nmax el índice máximo admitido. El DP didáctico guarda O(Nmax)
términos y máximos prefijos; el compacto aún usa O(Nmax) celdas aunque
retenga la mitad de términos. Java/Python por teoría de números usan
O(log Nmax) coeficientes Fibonacci (19 aquí) y O(1) palabras aritméticas
por consulta. Texto de entrada y respuestas retenidos se cuentan aparte.

Es la sucesión diatómica de Stern. Algunos récords son números de Fibonacci,
alcanzados en los índices enteros `n = (2^k ± 1)/3`; el mayor valor hasta 99 999 es
2584, así que los enteros de 32 bits sobran.

Detalles a tener en cuenta:

- las consultas llegan en cualquier orden y terminan con 0, que no es una
  consulta;
- la fórmula para índices impares usa `aᵢ₊₁`, cuyo índice sigue siendo
  menor que `2i + 1`, así que el orden de la pasada es correcto.

Los casos guardados y generados ejercitan orden de consultas, límites y terminador cero; la referencia C++ legible produce las respuestas generadas. Además, `tests/check_prefix.py` carga la función Python logarítmica real y compara las 99999 consultas positivas permitidas con una DP independiente de la recurrencia definitoria. Una comprobación Java 8 ligada al código exacto verificó su función logarítmica en el mismo dominio completo. Estas llamadas directas son independientes de la batería del formato completo de E/S.

## Soluciones optimizadas

versión optimizada en Java. Sustituye DP del prefijo por recorrido de los bits de n de mayor a menor en la secuencia de Stern. Vecinos (a,b) pasan a (a,a+b) con cero o (a+b,b) con uno. Coeficientes Fibonacci dan máximo de bits libres en cada prefijo menor; incluye prefijo exacto final. Límite de 17 bits requiere diecinueve Fibonacci, sin tabla de respuestas. O(log N) operaciones por consulta, O(log Nmax) precomputación pequeña y búferes de 4096 bytes; conserva DP anteriores.

En ambas versiones logarítmicas, (a,b) son valores Stern vecinos del prefijo binario actual. Ante un bit uno de n, la rama menor cero parte de (a,a+b) y permite cualquier elección de los r bits restantes. Su máximo es a si r=0; en otro caso F[r+1]·(a+b)+F[r]·a, con F[0]=0 y F[1]=1. Para r>0, un último uno toma la suma del par; conservar el componente mayor en cada paso previo maximiza esa suma. Desde a≤a+b se obtienen los coeficientes Fibonacci. El prefijo real pasa a (a+b,b) con uno o (a,a+b) con cero; se incluye su extremo exacto al final. Así se cubren todos los prefijos ≤n, incluidos ceros iniciales. Por ejemplo, para n=20 una rama menor tiene padre (1,2), r=2 y máximo 2·3+1·1=7.

versión optimizada en Python. Un algoritmo numérico separado calcula cada máximo prefijo de Stern en O(log n), sin DP de 100000 entradas. Sigue el par Stern adyacente por el prefijo binario de n. En cada bit uno, la rama cero menor queda libre: su máximo es la combinación del par con pesos Fibonacci. La rama uno restante hace a+=b; cero hace b+=a. Incluye el extremo final. Bastan 19 Fibonacci generados por recurrencia para n<=99999, no una tabla de respuestas; entrada/salida de consultas aparte. Conserva DP original y comprimido.

La solución optimizada en C++ guarda los términos solo hasta el índice
50 000, porque la fórmula para un índice hasta 99 999 no mira más allá,
y almacena los términos y los máximos acumulados en enteros de 16 bits,
que bastan porque ningún término hasta 99 999 supera 2584:
{versión optimizada en C++}.

La solución optimizada en Go guarda los términos solo hasta el índice
50 000, porque la fórmula para un índice hasta 99 999 no mira más allá,
almacena los términos y los máximos acumulados en `uint16`, que basta
porque ningún término hasta 99 999 supera 2584, y lee las consultas byte
a byte en lugar de usar `fmt.Fscan`: {versión optimizada en Go}.

La solución optimizada en Java guarda los términos solo hasta el índice
50 000, porque la fórmula para un índice hasta 99 999 no mira más allá,
almacena los términos y los máximos acumulados en arreglos `char` de
16 bits, que bastan porque ningún término hasta 99 999 supera 2584, y
analiza las consultas a mano desde un `BufferedInputStream` en lugar de
usar `Scanner`: {versión optimizada en Java}.

La solución optimizada en Python guarda los términos solo hasta el
índice 50 000, porque la fórmula para un índice hasta 99 999 no mira más
allá, y almacena los términos y los máximos acumulados en objetos
`array` de enteros de 16 bits en lugar de listas de enteros de Python;
16 bits bastan porque ningún término hasta 99 999 supera 2584:
{versión optimizada en Python}.

La solución optimizada en Rust guarda los términos solo hasta el índice
50 000, porque la fórmula para un índice hasta 99 999 no mira más allá,
y almacena los términos y los máximos acumulados como `u16` en lugar de
`u32`; 16 bits bastan porque ningún término hasta 99 999 supera 2584:
{versión optimizada en Rust}.

## Notas por lenguaje

- Los DP didácticos y compactos crean sus dos vectores antes de leer
  consultas. Java/Python separados de teoría de números solo preparan
  coeficientes Fibonacci y recorren el prefijo binario de cada consulta,
  sin construir las dos tablas DP de tamaño prefijo.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1079_dp.cpp](1079_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 960 KB | 11278996 |
| [1079_dp.go](1079_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 2764 KB | 11278997 |
| [1079_dp.java](1079_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 2364 KB | 11278999 |
| [1079_dp.py](1079_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.125 s | 3280 KB | 11278998 |
| [1079_dp.rs](1079_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 1004 KB | 11279000 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1079_dp_optimized.cpp](1079_dp_optimized.cpp) \* | G++ 13.2 x64 | dp | O(N) | AC | 0.031 s | 416 KB | 11304025 |
| [1079_dp_optimized.go](1079_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1224 KB | 11304026 |
| [1079_dp_optimized.java](1079_dp_optimized.java) \* | Java 1.8 | dp | O(N) | AC | 0.109 s | 728 KB | 11304027 |
| [1079_number_theory.java](1079_number_theory.java) | Java 1.8 | number_theory | O(log N) per query; O(log Nmax) precomputation | AC | 0.093 s | 408 KB | 11327743 |
| [1079_number_theory.py](1079_number_theory.py) | Python 3.12 x64 | number_theory | O(log n) per query; O(log max n) algorithm state | AC | 0.062 s | 456 KB | 11326678 |
| [1079_dp_optimized.py](1079_dp_optimized.py) \* | Python 3.12 x64 | dp | O(N) | AC | 0.140 s | 772 KB | 11304028 |
| [1079_dp_optimized.rs](1079_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.031 s | 520 KB | 11304337 |

\* Aceptada; aún no cumple el objetivo de clasificación. Puede optimizarse más.
