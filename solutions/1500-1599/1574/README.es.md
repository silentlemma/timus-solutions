# 1574. Rotaciones que equilibran una secuencia de paréntesis

[Timus 1574](https://acm.timus.ru/problem.aspx?space=1&num=1574) · dificultad 353 · strings

Problema original de Alexander Toropov, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una cadena no vacía de paréntesis, de longitud 1 ≤ n ≤ 100000, cuente sus cortes cíclicos que producen una secuencia correcta: igual número total de aperturas y cierres, y ningún prefijo con más cierres. Los cortes de 0 a n−1 cuentan por separado aunque produzcan cadenas idénticas.

Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

La línea de paréntesis.

## Salida

El número de esos desplazamientos.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
)((())
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
(())(())
```

Salida:

```
2
```

### Ejemplo 3

Entrada:

```
(()())
```

Salida:

```
1
```

## Solución

Sea p(j) el balance de los primeros j caracteres y p(0)=0. Si p(n)≠0 ninguna rotación sirve. Suponga p(n)=0 y corte tras i caracteres, 0≤i<n. Un prefijo rotado de longitud t tiene balance p(i+t)−p(i) si t≤n−i. Al atravesar el final original pasa a p(n)−p(i)+p(i+t−n)=p(i+t−n)−p(i). Cambia el índice del prefijo original tras envolver, pero todos se comparan con p(i). Por tanto todos los balances rotados son no negativos exactamente cuando p(i) es mínimo global.

Cuente mínimos entre p(0),…,p(n−1), o entre p(1),…,p(n): p(0)=p(n) representa el mismo corte y se incluye una sola vez. Mínimo y multiplicidad se mantienen en O(n). C++/Go/Java sencillos ya lo hacen en línea, reteniendo O(n) cadena y O(1) estado numérico; Python y Rust sencillos materializan O(n) prefijos. Los distintos con búfer procesan en flujo sin array de n celdas, con bloques Java de 16384 bytes y Python de 4096 bytes.

- una línea como `(())(())` da la misma línea correcta con dos
  desplazamientos distintos, y ambos cuentan (el segundo ejemplo);
- el desplazamiento por cero también cuenta (el tercer ejemplo);
- una línea desequilibrada solo tiene la respuesta 0, aunque algún
  desplazamiento mantenga todos los balances no negativos
  (pruebas 04, 05).

## Soluciones optimizadas

Las versiones en C++, Go y Rust cuentan las apariciones del saldo mínimo de los prefijos mientras leen la entrada. Al aparecer un saldo menor, el contador vuelve a uno. Se cuentan los prefijos de longitudes de 1 a n. Cuando el saldo total es cero, el prefijo completo sustituye al vacío, ya que los dos representan el mismo corte cíclico. C++ usa entrada estándar con búfer, Go lee bloques de tamaño fijo y Rust usa el búfer de la entrada estándar. El tiempo es O(n) y el espacio adicional es O(1).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — mismo tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.
- **Java** — mismo tiempo, menos memoria.
- **Python** — mismo tiempo, menos memoria.

## Notas por lenguaje

C++ lee bloques de 16 KiB. Las versiones optimizadas de Java y Python también procesan bloques sin guardar la línea completa ni un arreglo de prefijos. Python vacía la salida antes de terminar de inmediato. Un balance final no nulo impide cualquier corte válido.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1574_strings.cpp](1574_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.046 s | 484 KB | 11344196 |
| [1574_strings.go](1574_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1768 KB | 11344198 |
| [1574_strings.java](1574_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1180 KB | 11344202 |
| [1574_strings.py](1574_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 5140 KB | 11344204 |
| [1574_strings.rs](1574_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 2052 KB | 11344209 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1574_strings_optimized.cpp](1574_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 92 KB | 11326997 |
| [1574_strings_optimized.go](1574_strings_optimized.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 824 KB | 11310380 |
| [1574_strings_optimized.rs](1574_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 208 KB | 11310379 |
| [1574_strings_optimized.java](1574_strings_optimized.java) | Java 1.8 | strings | O(N) time; O(1) auxiliary space | AC | 0.109 s | 560 KB | 11327330 |
| [1574_strings_optimized.py](1574_strings_optimized.py) | Python 3.12 x64 | strings | O(N) time; O(B) buffer space | AC | 0.093 s | 660 KB | 11344211 |
