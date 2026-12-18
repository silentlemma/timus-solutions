# 1247. Ningún tramo pesa más que su longitud más N

[Timus 1247](https://acm.timus.ru/problem.aspx?space=1&num=1247) · dificultad 240 · dp, parsing, prefix_sums

Problema original de Alexander Mironenko, del Concurso Individual de la Universidad Estatal de los Urales, 1 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan `S, N` positivos, ambos hasta 30000, y `S` enteros `0 ≤ A_i ≤ 100`, con la GARANTÍA `sum(A_i) = S + N`. Decide si todo segmento contiguo no vacío cumple `A_i + … + A_j ≤ (j − i + 1) + N`. Tiempo: 0,5 segundos. Memoria: 64 MB.

## Entrada

`S N`, seguidos de `S` líneas con un elemento por línea.

## Salida

Imprime `YES` en mayúsculas si todos los segmentos cumplen, o `NO` en otro caso.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 3
2
0
2
1
3
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
4 2
0
3
1
2
```

Salida:

```
NO
```

## Solución

Resta uno a cada valor y define `p_0 = 0`,
`p_i = sum(A_1 − 1, …, A_i − 1)`. La garantía da `p_S = N`.
La condición de un segmento pasa a ser `p_j − p_(i−1) ≤ N`.

Necesidad: cada prefijo es un segmento, luego `p_i ≤ N`; el sufijo que
queda también lo es, por lo que `N − p_i ≤ N` y `p_i ≥ 0`. Suficiencia:
si todos los prefijos están en `[0, N]`, toda diferencia de segmento
es como máximo `N − 0 = N`. Basta comprobar `0 ≤ p_i ≤ N` en flujo.
Un prefijo mayor que `N` ya infringe; uno negativo hace demasiado pesado
el sufijo restante. Se puede terminar con `NO` inmediatamente.
La equivalencia depende de la suma prometida, no de entradas arbitrarias.

Las cinco versiones `prefix_sums` son las bases sencillas preferidas:
tiempo `O(S)` y un solo prefijo, estado algorítmico `O(1)`. Rust retiene
además el texto de entrada. Se conservan intactas todas las fuentes
Accepted anteriores. Su Kadane general mantiene la suma máxima que
termina aquí, `ending = max(0, ending) + A_i − 1`, y compara el máximo
con `N`. También cuesta `O(S)` y no necesita la promesa sobre la suma.

Las alternativas Kadane difieren en espacio total: C++/Go/Java leen tokens acotados en flujo con dos escalares y búferes; Python guarda entrada completa, lista entera y slice O(I+S), Rust cadena/vector O(I+S), con I bytes. Los prefijos preferidos tienen estado escalar, pero Rust retiene O(I) entrada y Python la línea H. Python iterador usa O(H+B) con búferes estándar B, sin guardar la secuencia. Ambos parsers nativos rápidos reservan 4096 bytes.

## Soluciones optimizadas

El criterio de prefijos usa la suma garantizada, pero esa suma no basta. Con S = 4, N = 2 y [0,3,1,2] el primer prefijo vale −1 y el sufijo viola el límite. C++ y Rust usan búferes fijos. Python acumula, resta el índice y divide por N+1 redondeando hacia abajo. El cociente es cero exactamente en [0,N], así que any se detiene en la primera infracción. Tiempo O(S).

## Notas por lenguaje

Rust optimizado analiza números incluso entre bloques de 4096 bytes y emite YES o NO. En las mediciones los lectores especializados de C++ y Rust reducen tiempo y memoria frente a las bases. Los iteradores de Python son más rápidos que ambas bases y usan menos memoria que la programación dinámica con toda la entrada, pero más que el recorrido sencillo por prefijos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums.cpp](1247_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(S) | AC | 0.031 s | 104 KB | 11308243 |
| [1247_prefix_sums.go](1247_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(S) | AC | 0.046 s | 1316 KB | 11308245 |
| [1247_prefix_sums.java](1247_prefix_sums.java) | Java 1.8 | prefix_sums | O(S) | AC | 0.109 s | 444 KB | 11308247 |
| [1247_prefix_sums.py](1247_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(S) | AC | 0.109 s | 328 KB | 11308241 |
| [1247_prefix_sums.rs](1247_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(S) | AC | 0.031 s | 468 KB | 11308248 |
| [1247_dp.cpp](1247_dp.cpp) | G++ 13.2 x64 | dp | O(S) | AC | 0.031 s | 124 KB | 11283945 |
| [1247_dp.go](1247_dp.go) | Go 1.14 x64 | dp | O(S) | AC | 0.031 s | 1348 KB | 11283948 |
| [1247_dp.java](1247_dp.java) | Java 1.8 | dp | O(S) | AC | 0.109 s | 528 KB | 11283951 |
| [1247_dp.py](1247_dp.py) | Python 3.12 x64 | dp | O(S) | AC | 0.093 s | 1312 KB | 11283950 |
| [1247_dp.rs](1247_dp.rs) | Rust 1.75 x64 | dp | O(S) | AC | 0.062 s | 840 KB | 11283953 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums_optimized.cpp](1247_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.015 s | 64 KB | 11309382 |
| [1247_prefix_sums_optimized.py](1247_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.078 s | 416 KB | 11309921 |
| [1247_parsing_optimized.rs](1247_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(S) | AC | 0.015 s | 52 KB | 11329217 |
