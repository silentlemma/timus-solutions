# 1076. Clasificar la basura en contenedores moviendo lo mínimo

[Timus 1076](https://acm.timus.ru/problem.aspx?space=1&num=1076) · dificultad 713 · matching

Problema original de Jivko Ganev.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N` contenedores (`1 ≤ N ≤ 150`), y el contenedor `i` tiene `a[i][j]`
unidades (`0 ≤ a[i][j] ≤ 100`) de cada uno de los `N` tipos de basura `j`.
Hay que clasificar la basura para que cada tipo quede solo en su propio
contenedor. Mover una unidad entre dos contenedores distintos cuesta 1.
Halla el menor coste total. Cada contenedor tiene capacidad ilimitada.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas con `N` cantidades cada una: la línea `i` describe
el contenedor `i`.

## Salida

El menor coste total.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
62 41 86 94
73 58 11 12
69 93 89 88
81 40 69 13
```

Salida:

```
650
```

## Solución

Al final cada tipo tiene su propio contenedor, así que el estado final es
una asignación uno a uno de tipos a contenedores. Si el tipo `j` va al
contenedor `i`, las `a[i][j]` unidades que ya están allí se quedan y todas
las demás unidades del tipo `j` se mueven una vez. Así que el coste es la
cantidad total menos la suma de `a[i][j]` sobre los pares asignados, y la
tarea es un emparejamiento perfecto de peso máximo entre contenedores y
tipos: el problema de asignación.

El algoritmo húngaro lo resuelve en `O(N^3)`. Esta es la versión con
potenciales `u` para las filas y `v` para las columnas: las filas se
añaden una a una, y para cada una se hace crecer, columna a columna, un
camino de aumento más corto en costes reducidos, moviendo los potenciales
en cada paso según la menor holgura `delta`. Con costes `−a[i][j]` el
mínimo es `−v[0]`, y la respuesta es el total más ese mínimo.

La matriz guarda O(N^2) elementos; potenciales, propietarios, padres,
holguras y árbol alternante actual necesitan O(N) palabras adicionales.
No se retienen todos los temporales de cada aumento. Las matrices de
bytes reducen constantes, no la cota cuadrática. C++ optimizado reserva
capacidad fija para N máximo 150; los demás dimensionan con N. Texto
y tokens de entrada retenidos se cuentan aparte.

Detalles a tener en cuenta:

- tomar primero la mayor cantidad es incorrecto: con las filas `10 9 0`,
  `9 0 0` y `0 0 1` la elección voraz deja en su sitio 11 unidades, y la
  mejor asignación 19;
- probar todas las permutaciones es impensable con `N = 150`, y un flujo
  de coste mínimo general es más lento de lo necesario en Python.

Las respuestas se comprobaron con un flujo de coste mínimo con caminos más
cortos por SPFA, y para `N ≤ 7` con todas las asignaciones.

## Notas por lenguaje

- Los cinco lenguajes implementan el mismo algoritmo húngaro, con
  potenciales numerados desde 1 y los arreglos `owner` y `way`.
- Java lee la matriz con `StreamTokenizer`, mucho más rápido que
  `Scanner` para 22 500 números.

## Soluciones optimizadas

Se guardan las entradas en bytes y se asignan primero columnas libres en los máximos de cada fila. El algoritmo húngaro amplía el emparejamiento desde las filas restantes y recorre las columnas fuera del árbol alternante actual.

El envío 11317809 en Python tardó 0.14 s y usó 2208 KB. La versión sencilla tardó 0.546 s y usó 2524 KB.

El envío 11317819 en C++ tardó 0.046 s y usó 140 KB. La versión sencilla tardó 0.015 s y usó 236 KB.

El envío 11317826 en Go tardó 0.031 s y usó 960 KB. La versión sencilla tardó 0.031 s y usó 1592 KB.

El envío 11317838 en Rust tardó 0.015 s y usó 360 KB. La versión sencilla tardó 0.062 s y usó 800 KB.

El envío 11317844 en Java tardó 0.125 s y usó 484 KB. La versión sencilla tardó 0.125 s y usó 780 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322109 · Go 1.14 x64 №11322110 · Java 1.8 №11322111 · Python 3.12 x64 №11322113 · Rust 1.75 x64 №11322114.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1076_matching.cpp](1076_matching.cpp) | G++ 13.2 x64 | matching | O(N^3) | AC | 0.015 s | 236 KB | 11322109 |
| [1076_matching.go](1076_matching.go) | Go 1.14 x64 | matching | O(N^3) | AC | 0.031 s | 1592 KB | 11322110 |
| [1076_matching.java](1076_matching.java) | Java 1.8 | matching | O(N^3) | AC | 0.125 s | 780 KB | 11322111 |
| [1076_matching.py](1076_matching.py) | Python 3.12 x64 | matching | O(N^3) | AC | 0.546 s | 2524 KB | 11322113 |
| [1076_matching.rs](1076_matching.rs) | Rust 1.75 x64 | matching | O(N^3) | AC | 0.062 s | 800 KB | 11322114 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1076_matching_optimized.py](1076_matching_optimized.py) | Python 3.12 x64 | matching | O(N^3) | AC | 0.14 s | 2208 KB | 11317809 |
| [1076_matching_optimized.cpp](1076_matching_optimized.cpp) \* | G++ 13.2 x64 | matching | O(N^3) | AC | 0.046 s | 140 KB | 11317819 |
| [1076_matching_optimized.go](1076_matching_optimized.go) | Go 1.14 x64 | matching | O(N^3) | AC | 0.031 s | 960 KB | 11317826 |
| [1076_matching_optimized.rs](1076_matching_optimized.rs) | Rust 1.75 x64 | matching | O(N^3) | AC | 0.015 s | 360 KB | 11317838 |
| [1076_matching_optimized.java](1076_matching_optimized.java) | Java 1.8 | matching | O(N^3) | AC | 0.125 s | 484 KB | 11317844 |

\* C++ optimizado tiene Accepted pero no cumple el umbral temporal
actual en la caché. Ahorrar memoria no lo admite: bajo 1 MiB solo se
compara tiempo. La base C++ legible ya cumple. El marcador se refiere
al fuente optimizado, sin exigir quitar la versión didáctica.
