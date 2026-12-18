# 1406. El número siguiente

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
113
```

Salida:

```
122
```

### Ejemplo 2

Entrada:

```
0050
```

Salida:

```
0104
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

La aprobación cualitativa anterior de `1406_greedy_optimized.go` se ha revalidado individualmente frente a `1406_greedy_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

C++ y Go recorren de derecha a izquierda manteniendo la suma de cifras del sufijo. Incrementan la primera cifra menor que nueve con suma positiva a su derecha y distribuyen el resto desde el extremo derecho para minimizar el sufijo. Ambas versiones modifican las cifras de entrada en el mismo búfer, con espacio adicional constante. Go lee y guarda las cifras en matrices fijas de bytes, sin tokens de Scanner. Accede directamente a los descriptores estándar, reintenta llamadas interrumpidas y completa escrituras parciales.

El conjunto rápido válido reutiliza las bases C++ y Python y usa Java y Rust optimizados. Las bases Java y Rust se conservan para enseñanza, sin afirmar que cumplan el umbral actual. Cumplen C++ tiempo 1/45, Python 3/24 y Java optimizada 7/24; Java sencilla incumple ambas métricas 13/24. Rust tiene un rival exacto y límite efectivo de tiempo 0.031 s: optimizado 0.015 s cumple, sencillo 0.062 s no. Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB. No se necesitan copias idénticas.

`1406_greedy_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1406_greedy.java`: tiempo 0.125 s → 0.109 s; memoria 1576 KB → 548 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1406_greedy_implementation_parsing_optimized.rs`. Se usan lecturas nativas acotadas y un búfer de salida pequeño en pila, evitando los flujos globales de Rust. La entrada C vuelve tras escribir todo. En Windows se usa modo binario para conservar CRLF y bytes de control; no cambian las decisiones matemáticas.

Accepted #11329159 (Rust 1.75 x64): **0.015 s / 84 KB**. Comparación archivada: `1406_greedy.rs` (Rust 1.75 x64) — 0.062 s / 200 KB (#11286053).

## Notas por lenguaje

Las bases conservan O(K) cifras/entrada/salida y O(1) estado aritmético adicional. Python guarda lista de cifras y salida unida, Java arreglo char, Rust búfer de cifras y entrada completa. Las optimizadas también conservan O(K) búferes de entrada/salida (arreglos fijos bajo K≤2000); la edición in situ sólo necesita O(1) estado extra. Todas tardan O(K).

Las entradas generadas de 2000 cifras ahora tienen suficientes ceros iniciales para N≤10^1000. El generador sin sucesor usa anchura 1000: una entrada no nula de 2000 cifras con ceros iniciales siempre tiene sitio para otro número mayor con la misma suma. Un caso separado de 2000 cifras usa N=10^1000 y permite una respuesta superior al límite de entrada. La prueba histórica de 2000 números aleatorios sigue siendo histórica.

Go no tiene rivales elegibles: su clasificación numérica es desconocida, no un fallo medido; el asterisco conserva ese significado. La revisión previa de lote asistida por modelo para `1406_greedy_optimized.go` estaba vinculada al enunciado anterior. Restaurar los límites numéricos cambia esa vinculación; hace falta revalidación antes de reutilizar la aprobación en el auditor.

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
| [1406_greedy_optimized.go](1406_greedy_optimized.go) \* | Go 1.14 x64 | greedy | O(K) | AC | 0.015 s | 328 KB | 11311213 |
| [1406_greedy_optimized.java](1406_greedy_optimized.java) | Java 1.8 | greedy | O(K) | AC | 0.109 s | 548 KB | 11324800 |
| [1406_greedy_implementation_parsing_optimized.rs](1406_greedy_implementation_parsing_optimized.rs) | Rust 1.75 x64 | greedy, implementation, parsing | O(K) | AC | 0.015 s | 84 KB | 11329159 |

\* Accepted; Go no tiene rivales elegibles y su clasificación numérica es desconocida.
