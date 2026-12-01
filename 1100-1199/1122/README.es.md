# 1122. El menor número de jugadas para dejar un tablero de 4 × 4 de un solo color

[Timus 1122](https://acm.timus.ru/problem.aspx?space=1&num=1122) · dificultad 251 · bitmask

Problema original de Leonid Volkov, Oleg Kats y Alexander Somov, del USU Open Collegiate Programming Contest, octubre de 2001, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un tablero de `4 × 4` tiene fichas de dos caras con el lado blanco (`W`)
o negro (`B`) hacia arriba. Una jugada elige una casilla y voltea las
fichas marcadas por un patrón fijo de `3 × 3` centrado en ella; el patrón
puede ser cualquiera, no necesita ser simétrico, y las partes que caen
fuera del tablero se ignoran. Halla el menor número de jugadas que deja
las 16 fichas del mismo color, o imprime `Impossible`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Cuatro líneas del tablero y luego tres líneas del patrón (`1` voltea,
`0` no).

## Salida

El menor número de jugadas, o `Impossible`.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
BBWW
BWWW
WWBW
WWWB
100
011
010
```

Salida:

```
2
```

## Solución

Como máscaras de bits, una jugada hace un XOR del tablero con una máscara
fija de su casilla. El XOR es conmutativo y una jugada repetida en la
misma casilla se anula, así que cualquier secuencia de jugadas equivale a
un conjunto de casillas, cada una usada una vez. Solo hay `2^16`
conjuntos: se calcula el volteo combinado de cada conjunto a partir del
conjunto sin su casilla más baja, `flips[s] = flips[s − baja] ^ move[baja]`,
y se toma el menor conjunto cuyo volteo es igual al tablero (todo blanco)
o al tablero con todos los bits invertidos (todo negro). `O(2^16)`.

Las bases exhaustivas guardan un efecto por cada uno de los 2^16
subconjuntos y 16 máscaras: O(2^16) palabras auxiliares. Recorrerlos
en orden no evita esa tabla. La entrada son siete líneas cortas y
la salida un token acotado. Mitad-en-mitad retiene hasta 2^8 efectos
izquierdos de coste mínimo y recorre la derecha en Gray con escalares:
O(2^8) entradas más 16 máscaras, contando el contenedor hash. El tablero
fijo 4x4 hace numéricamente constantes estas cotas.

Detalles a tener en cuenta:

- cualquiera de los dos colores vale como meta, así que hay que probar
  ambos objetivos;
- el patrón se centra en la casilla elegida y se recorta en los bordes,
  así que cerca del borde el mismo patrón voltea menos fichas;
- algunos patrones nunca alcanzan ciertas casillas (por ejemplo, una sola
  esquina del patrón nunca llega a la última fila y columna), lo que hace
  imposibles muchos tableros.

Las respuestas se comprobaron con una búsqueda en anchura sobre los
`2^16` estados del tablero, de jugada en jugada, en todas las pruebas y 40
partidas aleatorias.

## Soluciones optimizadas

Se dividen los 16 movimientos en dos grupos de ocho. Cada mitad se
enumera en orden de Gray: cambiar un movimiento actualiza su efecto XOR.
Para cada efecto izquierdo se guarda el menor número de movimientos.
Dado un efecto derecho `r` y un objetivo `t`, se busca `t XOR r` a la
izquierda, probando ambos colores finales. Cada subconjunto tiene una
única división; conservar la representación izquierda más barata no
elimina una respuesta óptima, incluso con movimientos dependientes.
Se recorren dos listas de `2^8` subconjuntos en lugar de `2^16`. Con tablas
hash, tiempo esperado y espacio `O(2^8)`; el tiempo en el peor caso de la
tabla puede ser cuadrático en su número de entradas.

Las cinco implementaciones distintas ahorran al menos un 30% de memoria
frente a sus bases Accepted inalteradas: C++ 57,0%, Go 31,1%, Java 73,9%,
Python 76,1% y Rust 43,5%. El tiempo se mantiene o mejora; un tick no se
considera una aceleración fiable. C++, Java y Python cumplen la meta en
la instantánea del 1 de noviembre de 2026. Las muestras filtradas de Go
y Rust no contienen otros autores y no demuestran una ventaja competitiva.
La enumeración base y la búsqueda por mitades también se contrastaron
con algoritmos independientes sobre el espacio de estados.

## Notas por lenguaje

Las cinco bases enumeran los 2^16 subconjuntos; Python usa bit_length
y bin(...).count("1"). Las cinco rápidas guardan un mapa de efectos
izquierdos y lo consultan al recorrer la mitad derecha, sin dos tablas
completas. Java además sustituye Scanner de la base por un lector
propio de 4096 bytes: también cambia E/S, además del algoritmo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1122_bitmask.cpp](1122_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^16) | AC | 0.015 s | 428 KB | 11279286 |
| [1122_bitmask.go](1122_bitmask.go) | Go 1.14 x64 | bitmask | O(2^16) | AC | 0.031 s | 1608 KB | 11279289 |
| [1122_bitmask.java](1122_bitmask.java) | Java 1.8 | bitmask | O(2^16) | AC | 0.109 s | 1852 KB | 11279292 |
| [1122_bitmask.py](1122_bitmask.py) | Python 3.12 x64 | bitmask | O(2^16) | AC | 0.109 s | 3192 KB | 11279291 |
| [1122_bitmask.rs](1122_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^16) | AC | 0.031 s | 736 KB | 11279293 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1122_bitmask_meet_in_middle.cpp](1122_bitmask_meet_in_middle.cpp) | G++ 13.2 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 184 KB | 11308016 |
| [1122_bitmask_meet_in_middle.go](1122_bitmask_meet_in_middle.go) | Go 1.14 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.031 s | 1108 KB | 11308019 |
| [1122_bitmask_meet_in_middle.java](1122_bitmask_meet_in_middle.java) | Java 1.8 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.093 s | 484 KB | 11308020 |
| [1122_bitmask_meet_in_middle.py](1122_bitmask_meet_in_middle.py) | Python 3.12 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.078 s | 764 KB | 11308012 |
| [1122_bitmask_meet_in_middle.rs](1122_bitmask_meet_in_middle.rs) | Rust 1.75 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 416 KB | 11308021 |
