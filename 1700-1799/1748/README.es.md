# 1748. El número más complejo

[Timus 1748](https://acm.timus.ru/problem.aspx?space=1&num=1748) · dificultad 268 · number_theory

Problema original de Petr Lezhankin, del concurso de la USATU de Ufá en el campus de entrenamiento de verano de Petrozavodsk, agosto de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La complejidad de un número es su número de divisores. Para cada n
dado, hallar el número más complejo de 1 a n, el menor si hay empate, y
su complejidad.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

t (1 ≤ t ≤ 100) y luego t números n (1 ≤ n ≤ 10¹⁸).

## Salida

Para cada n, el número y su número de divisores.

## Evaluación

Se comparan exactamente 2T tokens: número elegido y cantidad de divisores, en orden. Se ignoran espacios, pero deben coincidir escritura de enteros y cantidad de tokens. Sin tolerancia ni otra respuesta empatada: se exige el menor número.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
2
15
50
500
5000
50000
```

Salida:

```
2 2
12 6
48 10
360 24
2520 48
45360 100
```

## Solución

El número de divisores de p₁^a₁ · p₂^a₂ · … es (a₁ + 1)(a₂ + 1)…, que
solo depende de los exponentes. Poner los exponentes mayores en los
primos menores da el menor número con esos exponentes, así que la
respuesta siempre es de la forma 2^a · 3^b · 5^c · … con a ≥ b ≥ c ≥ …
en primos consecutivos. Hasta 10¹⁸ hay solo unas decenas de miles de
números así, y los exponentes positivos solo pueden usar los primeros 15 primos, hasta 47. Su producto es 614889782588491410≤10¹⁸; multiplicar por el siguiente primo 53 da 32589158477190044730>10¹⁸. Los arrays incluyen 53, pero la comprobación antes de multiplicar nunca lo admite.

Se listan todos con una búsqueda sobre los exponentes, se ordenan y se
recorren hacia arriba guardando el mejor hasta el momento: un número
sustituye al mejor solo con estrictamente más divisores, lo que deja el
menor en los empates. Cada consulta es entonces una búsqueda binaria
del último número de la lista que no pasa de n.
`O(K log K + t log K)` para los K = 32 749 números listados.

Las bases guardan K candidatos, valores ordenados y mejores prefijos: O(K) espacio. C++/Go leen y escriben consultas una a una; Java/Python/Rust conservan además O(T) datos de consultas o salida. La recursión C++/Go/Java/Rust tiene hasta 16 marcos activos con raíz; Python base usa una pila pendiente explícita acotada por K. El espacio temporal de ordenar no supera O(K). Python/Rust de lectura completa añaden I bytes físicos: máximo O(I+K+T). Búferes fijos y sobrecostes de objetos/asignador van aparte. Se supone aritmética acotada para n≤10¹⁸, con división de control antes de multiplicar. Los candidatos enumerados tienen hasta 103680 divisores: contadores compactos de 32 bits bastan; valores de 64 bits. Python mantiene enteros arbitrarios.

Los compactos retienen solo frontera, T consultas, recursión acotada y O(T) salida donde se acumula: espacio algorítmico O(R+T), o O(I+R+T) para Python/Rust de lectura completa. R es el máximo tamaño durante la enumeración, no solo el final. C++/Go/Rust usan vectores de registros tipados; Java arrays long/int separados y Python dos listas de objetos enteros. Crecimiento y movimientos pueden requerir O(R) temporal. C++ reserva un array fijo de 100 consultas, Java un búfer de entrada fijo de 4096 bytes; Go compacto sigue con fmt para leer/escribir. O(CR+T log R) incluye movimientos al insertar; C cuenta también candidatos rechazados. Las parejas de mediciones siguientes son observaciones históricas, no garantías universales de aceleración.

Para n = 100 la respuesta es 60 = 2² · 3 · 5 con 3 · 2 · 2 = 12
divisores.

Trampas:

- multiplicar cerca de 10¹⁸ puede desbordar 64 bits; comprobar el
  límite dividiendo antes de multiplicar;
- en un empate gana el número menor: 2 y 3 tienen dos divisores.

Una criba directa de divisores comprueba independientemente cada cota hasta 50000. Se validan todas las entradas fijas/generadas y tokens esperados actuales; cada fuente pasa la batería completa. Para cotas grandes, la referencia usa enumeración exacta acotada de exponentes. Es evidencia local de corrección, aparte del tiempo Accepted.

## Soluciones optimizadas

Se enumeran exponentes primos no crecientes hasta la mayor cota consultada. Se mantiene la frontera no dominada por valor, con cantidades de divisores estrictamente crecientes. Si el predecesor tiene al menos tantos divisores, el candidato es inútil; si no, se eliminan registros posteriores con cantidad no mayor. Se conservan todos los óptimos y el menor valor en empates. Las consultas buscan en la frontera compacta, sin ordenar todos los candidatos ni duplicar prefijos óptimos.

C cuenta candidatos de exponentes, R el tamaño máximo de frontera y T las consultas; insertar puede desplazar R registros.

- `1748_number_theory_optimized.cpp`: 0.015 s / 168 KB; base `1748_number_theory.cpp`: 0.015 s / 1904 KB; cambio respecto a la base: tiempo -0.0%, memoria -91.2%.
- `1748_number_theory_optimized.go`: 0.031 s / 1136 KB; base `1748_number_theory.go`: 0.031 s / 5404 KB; cambio respecto a la base: tiempo -0.0%, memoria -79.0%.
- `1748_number_theory_optimized.java`: 0.109 s / 488 KB; base `1748_number_theory.java`: 0.187 s / 8084 KB; cambio respecto a la base: tiempo -41.7%, memoria -94.0%.
- `1748_number_theory_optimized.py`: 0.093 s / 536 KB; base `1748_number_theory.py`: 0.187 s / 6476 KB; cambio respecto a la base: tiempo -50.3%, memoria -91.7%.
- `1748_number_theory_optimized.rs`: 0.031 s / 224 KB; base `1748_number_theory.rs`: 0.031 s / 1368 KB; cambio respecto a la base: tiempo -0.0%, memoria -83.6%.

## Notas por lenguaje

Se usan los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% para todas las familias, solo tiempo bajo 1024 KB y referencia en lugar de puestos con 1–10 rivales exactos. Se excluyen tiempos ajenos menores de 0.015 s y se toma el mayor límite relativo o de un tick. No se exige primer puesto a otras familias ni se admiten muestras vacías automáticamente.

Caché actual: C++ tiene 71 rivales; base pasa tiempo 1/72 pero falla memoria 67/72, compacto de 168 KB pasa tiempo 1/72. Java tiene 19: base falla tiempo 12/20 y memoria 19/20; compacto de 488 KB pasa solo tiempo 4/20. CPython tiene seis rivales exactos, no las 11 entradas actuales Python/PyPy. Tercero #11125478 (0.125 s/6360 KB) da límite de tiempo 0.14375 s y, si procede, memoria 7314 KB: base 0.187 s/6476 KB falla tiempo, compacto 0.093 s/536 KB pasa solo tiempo.

Go no tiene rivales actuales, pero sí uno Go 1.3 al ampliar a la misma familia: ambas versiones pasan tiempo/memoria 2/2. Rust también usa un rival Rust 1.45: base pasa ambas 1/2 y compacto de 224 KB solo tiempo 1/2. Son comparaciones numéricas, sin revisiones cualitativas por falta de rivales. Se conservan bases didácticas y cinco compactos distintos; todos los IDs y parejas tiempo/memoria permanecen iguales.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1748_number_theory.cpp](1748_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(K log K + t log K) | AC | 0.015 s | 1904 KB | 11308921 |
| [1748_number_theory.go](1748_number_theory.go) | Go 1.14 x64 | number_theory | O(K log K + t log K) | AC | 0.031 s | 5404 KB | 11289533 |
| [1748_number_theory.java](1748_number_theory.java) | Java 1.8 | number_theory | O(K log K + t log K) | AC | 0.187 s | 8084 KB | 11289536 |
| [1748_number_theory.py](1748_number_theory.py) | Python 3.12 x64 | number_theory | O(K log K + t log K) | AC | 0.187 s | 6476 KB | 11308922 |
| [1748_number_theory.rs](1748_number_theory.rs) | Rust 1.75 x64 | number_theory | O(K log K + t log K) | AC | 0.031 s | 1368 KB | 11289537 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1748_number_theory_optimized.cpp](1748_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(CR+T log R) | AC | 0.015 s | 168 KB | 11309275 |
| [1748_number_theory_optimized.go](1748_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(CR+T log R) | AC | 0.031 s | 1136 KB | 11309278 |
| [1748_number_theory_optimized.java](1748_number_theory_optimized.java) | Java 1.8 | number_theory | O(CR+T log R) | AC | 0.109 s | 488 KB | 11309276 |
| [1748_number_theory_optimized.py](1748_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(CR+T log R) | AC | 0.093 s | 536 KB | 11309274 |
| [1748_number_theory_optimized.rs](1748_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(CR+T log R) | AC | 0.031 s | 224 KB | 11309279 |
