# 1138. Mayor cadena de sueldos con aumentos porcentuales enteros

[Timus 1138](https://acm.timus.ru/problem.aspx?space=1&num=1138) · dificultad 204 · dp

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El primer sueldo de un programador fue exactamente `s`, cada sueldo
siguiente es un entero positivo mayor que el anterior en un número entero
de por ciento, y el último es como mucho `n`, con `1 ≤ n, s ≤ 10000`. Halla
el mayor número posible de trabajos, contando el primero.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Dos enteros n y s separados por un espacio en una línea.

## Salida

Imprime el máximo número de empleos, o cero si s > n.

## Evaluación

Se compara un solo token entero, ignorando los espacios en blanco que lo rodean.

## Ejemplos

### Ejemplo 1

Entrada:

```
18 3
```

Salida:

```
5
```

## Solución

Sea `jobs[a]` la mayor cantidad de trabajos desde `s` hasta el salario `a`.
Una subida a `b>a` es válida si `100(b−a)` es divisible por `a`. Las cuatro
versiones didácticas nativas prueban cada salario entero mayor y, solo
si `100*(b-a) % a == 0`, actualizan `jobs[b]=max(jobs[b],jobs[a]+1)`. Solo se inicializa `jobs[s]=1`. Los salarios
crecen estrictamente: el orden ascendente es topológico y la inducción
demuestra la DP del camino máximo. Tiempo `O(n²)`, espacio `O(n)`.

El Python didáctico aceptado enumera porcentajes enteros positivos:
para cada `a` alcanzable prueba `p≤floor(100(n−a)/a)` y pasa a `a+a*p/100`
solo si `a*p % 100 == 0`. Cada sucesor válido corresponde a un único
porcentaje, así que conserva la prueba sin necesitar el argumento del mcd.
Son `O(P n log n)` comprobaciones, `P=100`, y `O(n)` espacio; no es el barrido
cuadrático de parejas. Está aceptado con PyPy 3.10. La versión Python
anterior de parejas excedió el tiempo y no se publica.

Si `s>n`, devolver cero; en caso contrario contar el primer trabajo. Las
subidas son positivas y se omiten estados inalcanzables. Los productos
no superan un millón y hay como máximo 10000 trabajos: bastan 32 bits.

## Soluciones optimizadas

Sean P=100 y g=mcd(a,P). La prueba a | P(b−a) equivale a a | Pb. Al cancelar g queda (a/g) | (b−a) porque a/g y P/g son coprimos. Se recorren b=a+a/g, a+2a/g, … hasta n. Son exactamente los sucesores válidos de a, así que se conserva la misma DP.

De a salen como máximo Pn/a transiciones. Al sumar la cota armónica e incluir el algoritmo de Euclides se obtiene O(P n log n + n log P) tiempo para P fijo. Java precalcula P valores del mcd en total, uno por cada residuo módulo P y los reutiliza porque mcd(a,P)=mcd(a mod P,P). El espacio es O(n+P).

## Notas por lenguaje

Las cinco versiones optimizadas registran tiempos menores. C++, Go, Java y Python también reducen la memoria medida. Rust consume algo más. El cambio de PyPy a CPython impide aislar el efecto del algoritmo en Python.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1138_bruteforce_dp.cpp](1138_bruteforce_dp.cpp) | G++ 13.2 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.125 s | 212 KB | 11341584 |
| [1138_bruteforce_dp.go](1138_bruteforce_dp.go) | Go 1.14 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.546 s | 1140 KB | 11308263 |
| [1138_bruteforce_dp.java](1138_bruteforce_dp.java) | Java 1.8 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.296 s | 460 KB | 11308265 |
| [1138_bruteforce_dp.py](1138_bruteforce_dp.py) | PyPy 3.10 x64 | bruteforce, dp | O(P n log n) time; O(n) space, P=100 | AC | 0.140 s | 1988 KB | 11309354 |
| [1138_bruteforce_dp.rs](1138_bruteforce_dp.rs) | Rust 1.75 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.234 s | 236 KB | 11308269 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1138_dp_optimized.cpp](1138_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.015 s | 208 KB | 11341599 |
| [1138_dp_optimized.go](1138_dp_optimized.go) | Go 1.14 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.031 s | 1120 KB | 11341601 |
| [1138_dp_optimized.java](1138_dp_optimized.java) | Java 1.8 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.093 s | 448 KB | 11308275 |
| [1138_dp_optimized.py](1138_dp_optimized.py) | Python 3.12 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.093 s | 468 KB | 11341602 |
| [1138_dp_optimized.rs](1138_dp_optimized.rs) | Rust 1.75 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.046 s | 252 KB | 11341604 |
