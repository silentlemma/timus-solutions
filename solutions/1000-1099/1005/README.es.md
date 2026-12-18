# 1005. Repartir pesos en dos montones

[Timus 1005](https://acm.timus.ru/problem.aspx?space=1&num=1005) · dificultad 78 · dp, bitmask, bruteforce, meet_in_middle

Problema original del Campeonato de la Universidad Estatal de los Urales 1997.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados `n` enteros positivos `w1, ..., wn` (`1 ≤ n ≤ 20`, `1 ≤ wi ≤ 100 000`),
repártelos en dos grupos de modo que la diferencia entre las sumas de los
grupos sea la menor posible. Imprime esa diferencia. Un grupo puede quedar
vacío.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número `n` y luego los `n` pesos, separados por espacios en blanco.

## Salida

Un entero: la menor diferencia posible.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
2 5 11 17
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
1
100000
```

Salida:

```
100000
```

## Solución

Si un grupo pesa `s`, el otro pesa `total - s` y la diferencia es
`|total - 2s|`. Así que hay que encontrar la suma de un subconjunto
`s ≤ total / 2` más cercana a `total / 2`.

**Sumas de subconjuntos (dp).** `reach[s]` indica si algunos pesos suman
exactamente `s`; se empieza con `reach[0]` y se agregan los pesos uno a uno,
recorriendo `s` de mayor a menor para que cada peso se use como mucho una vez.
Solo importan las sumas hasta `total / 2 ≤ 1 000 000`, así que son como mucho
`20 · 10^6` pasos y memoria `O(total)`. La respuesta sale del mayor `s`
alcanzable con `s ≤ total / 2`.

**Bitset (dp, bitmask).** La misma tabla cabe en un único entero cuyo bit `s`
es `reach[s]`: agregar un peso `x` es `reach |= reach << x`. En Python, con sus
enteros de precisión arbitraria, esto trabaja con palabras de máquina enteras
a la vez y es mucho más rápido que un bucle sobre `s`. Sea `S = total` y
`b` el número de bits por dígito interno del entero grande, sin suponer 64.
El desplazamiento y OR recorren `O(ceil(S / b))` dígitos: en total hay
`O(n·ceil(S/b))` operaciones sobre dígitos. La fuente conserva bits hasta
la suma completa `S` y solo al final enmascara hasta `S / 2`. El espacio
auxiliar es `O(n + ceil(S/b))` dígitos/palabras, incluidos pesos y enteros
temporales. La DP booleana usa tiempo `O(n·S)` y `O(n + S)` palabras.

Detalles a tener en cuenta:

- el total llega a `2 · 10^6`: `int` alcanza, pero una tabla de todas las sumas
  hasta `total` desperdicia memoria; basta con `total / 2`;
- `n = 1`: la respuesta es el único peso.

Encuentro a mitad (Go, Java, Python, Rust): divide pesos en mitades de hasta10 y ordena hasta1024 sumas por mitad. Recorre una lista hacia arriba y otra hacia abajo. Bajo la mitad total descarta la suma izquierda: valores derechos menores no mejoran esa pareja. Encima, descarta simétricamente la derecha. La prueba acota parejas descartadas, no exige mejora monótona de diferencias sucesivas. Para en total mod2, cota inferior absoluta. Ordenación y barrido usan tiempo usual O(n*2^(n/2)) y espacio O(2^(n/2)). Go y Java analizan búferes directamente; abajo figura la cota general conservadora de ordenación Java.

Para listas de tamaño K = 2^ceil(n/2), el análisis habitual basado en ordenar da O(K log K) tiempo y O(K) memoria. Java 8 Arrays.sort(int[]) usa quicksort de dos pivotes para enteros primitivos: O(K log K) describe su rendimiento habitual, mientras que O(K²) es una cota superior general conservadora. No se afirma que estas listas estructuradas de sumas alcancen el caso cuadrático.

Las implementaciones de encuentro a mitad en Java y Rust son alternativas básicas útiles de menor memoria, pero sus tiempos registrados superan los de sus DP. Go y Python optimizados usan también encuentro a mitad, sustituyendo la dependencia del peso total por almacenamiento de listas de sumas.

## Soluciones optimizadas

Todos los subconjuntos (C++): con n<=20, el orden Gray cambia un solo peso y actualiza la suma en O(1). Por simetría de complementos se fija el último peso en la otra pila, reduciendo a la mitad la enumeración. Tiempo O(2^(n-1)), espacio O(n) para pesos, sin tabla de sumas.

Las implementaciones de encuentro a mitad en Java y Rust son alternativas básicas útiles de menor memoria, pero sus tiempos registrados superan los de sus DP. Go y Python optimizados usan también encuentro a mitad, sustituyendo la dependencia del peso total por almacenamiento de listas de sumas.

Comparaciones registradas: C++: igual tiempo con menos memoria; Go: menos tiempo y memoria; Python: igual tiempo con menos memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

- Las implementaciones DP de **C++**, **Go**, **Java** y **Rust** llenan la tabla booleana de sumas, unos `2 · 10^7` pasos. Las variantes básicas Java y Rust adicionales usan encuentro a mitad.
- **Python**: el bitset sobre un entero grande; un doble bucle simple sobre
  pesos y sumas sería demasiado lento.

La implementación Python separada de encuentro a mitad también ordena ambas listas y las recorre en sentidos opuestos. Su aritmética y almacenamiento difieren del bitset entero legible; se conservan ambas.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1005_dp.cpp](1005_dp.cpp) | G++ 13.2 x64 | dp | O(n·S) | AC | 0.015 s | 1124 KB | 11277610 |
| [1005_dp.go](1005_dp.go) | Go 1.14 x64 | dp | O(n·S) | AC | 0.062 s | 2000 KB | 11277623 |
| [1005_dp.java](1005_dp.java) | Java 1.8 | dp | O(n·S) | AC | 0.109 s | 1388 KB | 11303450 |
| [1005_dp.rs](1005_dp.rs) | Rust 1.75 x64 | dp | O(n·S) | AC | 0.031 s | 1144 KB | 11277646 |
| [1005_dp_bitmask.py](1005_dp_bitmask.py) | Python 3.12 x64 | dp, bitmask | O(n·ceil(S/b)) | AC | 0.093 s | 920 KB | 11277630 |
| [1005_meet_in_middle.java](1005_meet_in_middle.java) | Java 1.8 | meet_in_middle | usual O(K log K); conservative O(K²), K=2^ceil(n/2) | AC | 0.125 s | 464 KB | 11335755 |
| [1005_meet_in_middle.rs](1005_meet_in_middle.rs) | Rust 1.75 x64 | meet_in_middle | O(n·2^(n/2)) | AC | 0.062 s | 232 KB | 11335756 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1005_bruteforce_bitmask_optimized.cpp](1005_bruteforce_bitmask_optimized.cpp) | G++ 13.2 x64 | bruteforce, bitmask | O(2^(n-1)) | AC | 0.015 s | 200 KB | 11277615 |
| [1005_meet_in_middle_optimized.go](1005_meet_in_middle_optimized.go) | Go 1.14 x64 | meet_in_middle | O(n·2^(n/2)) | AC | 0.031 s | 916 KB | 11335754 |
| [1005_meet_in_middle_optimized.py](1005_meet_in_middle_optimized.py) | Python 3.12 x64 | meet_in_middle | O(n·2^(n/2)) | AC | 0.093 s | 584 KB | 11335758 |
