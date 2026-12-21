# 1406. El siguiente número con la misma suma de cifras

[Timus 1406](https://acm.timus.ru/problem.aspx?space=1&num=1406) · dificultad 344 · greedy

Problema original de Alexander Ipatov, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se da un número N de K cifras, K ≤ 2000, quizá con ceros a la
izquierda. Hay que imprimir el menor número de K cifras mayor que N con
la misma suma de cifras, también con ceros a la izquierda, o -1 si no
existe.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una cadena decimal para N, con 1≤K≤2000 cifras incluidos ceros iniciales, y 0≤N≤10^1000. El límite numérico sólo afecta a la entrada; la siguiente respuesta de K cifras puede superar 10^1000.

## Salida

El número siguiente, o -1.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
248
```

Salida:

```
257
```

### Ejemplo 2

Entrada:

```
0030
```

Salida:

```
0102
```

## Solución

Un número mayor con la misma suma coincide con N hasta cierta posición,
tiene ahí una cifra mayor, y las cifras siguientes devuelven lo que esa
cifra tomó. El número siguiente cambia la posición más tardía posible y
sube su cifra exactamente en uno, así que se busca la cifra más a la
derecha menor que 9 con suma positiva tras ella. Se sube en uno y se
rehace la cola con esa suma menos uno en su forma más pequeña: primero
ceros y la suma empujada al final, nueves desde la derecha. Si ninguna
cifra sirve, la respuesta es -1. `O(K)`.

Detalles a tener en cuenta:

- los ceros a la izquierda forman parte del número y deben conservarse
  (ejemplo 2 y prueba 09);
- 0, 9 y números como 1000 no tienen siguiente (pruebas 05 a 07, y
  prueba generada 3, el mayor número de su suma);
- el número tiene hasta 2000 cifras, mucho más que los tipos enteros de
  ancho fijo; `int` de Python admite precisión arbitraria, pero hay que
  conservar la longitud para mantener los ceros iniciales (prueba 09).

Las respuestas se compararon con contar número a número en 2 000
números aleatorios de hasta cinco cifras.

## Soluciones optimizadas

C++ y Go recorren de derecha a izquierda manteniendo la suma de cifras del sufijo. Incrementan la primera cifra menor que nueve con suma positiva a su derecha y distribuyen el resto desde el extremo derecho para minimizar el sufijo. Ambas versiones modifican las cifras de entrada en el mismo búfer, con espacio adicional constante. Go lee y guarda las cifras en matrices fijas de bytes, sin tokens de Scanner. Accede directamente a los descriptores estándar, reintenta llamadas interrumpidas y completa escrituras parciales.

Java lee las cifras con búfer. Rust lee por bloques, modifica el búfer de cifras y completa todas las escrituras antes de volver del punto de entrada de C.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Todas las versiones tardan O(K) y usan O(1) de estado aritmético aparte de los dígitos y los búferes de entrada y salida. En las versiones básicas, Python guarda una lista y la salida unida, Java usa un arreglo de caracteres y Rust conserva la entrada y los dígitos. C++ y Go optimizados reservan arreglos fijos para hasta 2000 cifras. Java optimizado amplía el búfer del número y después modifica un arreglo de caracteres. Rust optimizado lee bloques fijos en un vector de bytes que crece y añade el salto de línea. Con el formato indicado, los búferes dinámicos ocupan O(K).

Las entradas generadas de 2000 cifras ahora tienen suficientes ceros iniciales para N≤10^1000. El generador sin sucesor usa anchura 1000: una entrada no nula de 2000 cifras con ceros iniciales siempre tiene sitio para otro número mayor con la misma suma. Un caso separado de 2000 cifras usa N=10^1000 y permite una respuesta superior al límite de entrada. La prueba histórica de 2000 números aleatorios sigue siendo histórica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1406_greedy.cpp](1406_greedy.cpp) | G++ 13.2 x64 | greedy | O(K) | AC | 0.015 s | 376 KB | 11286049 |
| [1406_greedy.go](1406_greedy.go) | Go 1.14 x64 | greedy | O(K) | AC | 0.031 s | 1088 KB | 11286050 |
| [1406_greedy.java](1406_greedy.java) | Java 1.8 | greedy | O(K) | AC | 0.125 s | 1576 KB | 11286052 |
| [1406_greedy.py](1406_greedy.py) | Python 3.12 x64 | greedy | O(K) | AC | 0.093 s | 552 KB | 11286051 |
| [1406_greedy.rs](1406_greedy.rs) | Rust 1.75 x64 | greedy | O(K) | AC | 0.062 s | 200 KB | 11286053 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1406_greedy_optimized.cpp](1406_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(K) | AC | 0.015 s | 96 KB | 11310623 |
| [1406_greedy_optimized.go](1406_greedy_optimized.go) | Go 1.14 x64 | greedy | O(K) | AC | 0.015 s | 328 KB | 11311213 |
| [1406_greedy_optimized.java](1406_greedy_optimized.java) | Java 1.8 | greedy | O(K) | AC | 0.109 s | 548 KB | 11324800 |
| [1406_greedy_implementation_parsing_optimized.rs](1406_greedy_implementation_parsing_optimized.rs) | Rust 1.75 x64 | greedy, implementation, parsing | O(K) | AC | 0.015 s | 84 KB | 11329159 |
