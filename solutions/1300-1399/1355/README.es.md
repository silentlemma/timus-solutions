# 1355. La cadena más larga de múltiplos sucesivos

[Timus 1355](https://acm.timus.ru/problem.aspx?space=1&num=1355) · dificultad 212 · number_theory

Problema original de Aleksandr Bikbaev, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las tabernas se numeran con enteros positivos, y desde la taberna n solo
se puede ir a una taberna cuyo número sea múltiplo de n. Un paseo
empieza en la taberna a y debe acabar en la taberna b, con una jarra de
cerveza en cada taberna del camino, a y b incluidas. Para cada uno de
T ≤ 20 pares con 1 ≤ a, b ≤ 10⁹, hay que imprimir el mayor número de
jarras, o 0 si no se puede llegar a b.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero T (0 ≤ T ≤ 20). Cada una de las T líneas siguientes contiene dos enteros a y b (1 ≤ a, b ≤ 10⁹).

## Salida

T líneas con las respuestas.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
8 26
5 40
7 567
6 6
9 18
```

Salida:

```
0
4
5
1
2
```

## Solución

Cada número del paseo divide al siguiente, así que solo se llega a b si
a divide a b. Entonces cada paso multiplica el número por un factor
mayor que 1, y el producto de todos los factores es q = b / a. Para
visitar tantas tabernas como sea posible, cada factor debe ser un primo,
de modo que el número de pasos es Ω(q), la cantidad de factores primos
de q contados con repetición. La respuesta es 1 + Ω(q), contando la
propia taberna a.

La división por tanteo hasta √q ≤ 31 623 da Ω(q). `O(T · √Q)`.

Detalles a tener en cuenta:

- con a = b se bebe una jarra, no cero (ejemplo);
- si b es menor que a o no es múltiplo suyo, la respuesta es 0
  (prueba 04);
- T puede ser 0, y entonces no se imprimen respuestas (prueba 02);
- Tanto q = 2²⁹ como q = 3·2²⁸ alcanzan el máximo de 29 pasos y 30 jarras (prueba 03). Un paso más exigiría q ≥ 2³⁰ > 10⁹.

## Soluciones optimizadas

Python calcula el MCD de q y el producto de los primos hasta 1000. Cada divisor primo pequeño aparece una vez en ese MCD. Se factoriza y se quitan de q todas las copias de cada divisor. Quedan como máximo dos factores primos, pues 1000³ ya alcanza el límite. Un resto de uno no suma nada. Entre 2 y 10⁶ el resto es primo. Por encima, un compuesto tiene un divisor primo entre 1001 y 31622. El MCD con el segundo producto distingue uno de dos factores.

## Notas por lenguaje

Sea Q el mayor cociente entero, o 1 si no hay ninguno. La división por tanteo cuesta O(T√Q). Con los productos fijos obtenidos por el generador de criba en Python del mismo directorio basta probar hasta P = 1000 al factorizar el MCD libre de cuadrados. Contar repeticiones cuesta O(log Q) por par. Python ganó tiempo a costa de memoria. Rust mantuvo la división por tanteo con E/S por bytes y espacio de trabajo constante, reduciendo memoria a igual tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1355_number_theory.cpp](1355_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 132 KB | 11285268 |
| [1355_number_theory.go](1355_number_theory.go) | Go 1.14 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 1100 KB | 11285270 |
| [1355_number_theory.java](1355_number_theory.java) | Java 1.8 | number_theory | O(T·√Q) | AC | 0.078 s | 448 KB | 11285272 |
| [1355_number_theory.py](1355_number_theory.py) | Python 3.12 x64 | number_theory | O(T·√Q) | AC | 0.109 s | 392 KB | 11285271 |
| [1355_number_theory.rs](1355_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 212 KB | 11285273 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1355_number_theory_math_optimized.py](1355_number_theory_math_optimized.py) | Python 3.12 x64 | number_theory, math | O(T*(P+log Q)) bounded arithmetic, P=1000 | AC | 0.078 s | 576 KB | 11341772 |
| [1355_number_theory_optimized.rs](1355_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T·√Q) time, O(1) space | AC | 0.015 s | 44 KB | 11325504 |
