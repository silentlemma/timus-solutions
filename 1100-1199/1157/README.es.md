# 1157. Rectángulos antes y después de añadir baldosas

[Timus 1157](https://acm.timus.ru/problem.aspx?space=1&num=1157) · dificultad 200 · number_theory

Problema original del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Con todos los cuadrados unitarios se forma un rectángulo de lados enteros. Las rotaciones cuentan como la misma forma. Busca el menor L ≤ 10000 tal que L cuadrados permitan N formas y L−K cuadrados permitan M formas, con L−K > 0. Límites de 1 segundo y 64 MB.

## Entrada

M, N, K (1 ≤ M, N ≤ 50, 1 ≤ K ≤ 9999).

## Salida

Imprime el menor L válido, o 0 si no existe dentro del límite.

## Evaluación

Se compara un token entero. Las pruebas incluyen cuadrados, una diferencia de 9999 y un recuento imposible.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 4 5
```

Salida:

```
30
```

## Solución

Cada rectángulo de `x` baldosas corresponde a una pareja no ordenada
de divisores `a × b = x`, `a ≤ b`; girarlo no crea otra forma. Sea `d[x]`
el número de divisores. Emparejando cada divisor con su cociente obtenemos
`shapes[x] = (d[x] + 1) // 2`: en un cuadrado el divisor central se empareja
consigo mismo.

La criba sencilla incrementa `d[x]` en cada múltiplo de cada divisor
`1..B`, con `B = 10000`, contando cada divisor una vez. Recorremos `L`
en orden desde `K + 1` hasta `B` y comprobamos ambos números de formas.
La primera coincidencia es mínima; si no existe, imprimimos `0`.
Empezar en `K + 1` garantiza `L − K ≥ 1`. Esto demuestra el recuento y
la selección de la respuesta. Tiempo `O(B log B)`, espacio auxiliar `O(B)`.
La versión básica de Python admite saltos de línea entre los números y
materializa otra lista de formas; las bases nativas calculan la cantidad
de formas a partir de la tabla de divisores cuando la necesitan.

## Soluciones optimizadas

Para cada lado menor a ≤ √B se visitan a², a²+a y los siguientes múltiplos hasta B. Cada visita representa un único par (a,b) con b ≥ a. Los cuadrados se cuentan una vez. Hay a lo sumo 100 lados menores posibles y basta un byte por contador. Esta criba usa O(B log B) tiempo y O(B) espacio.

## Notas por lenguaje

C++, Java, Python y Rust usan la criba de pares. Go mantiene la criba de divisores y cambia la E/S con formato por lectura de bytes y salida con búfer. C++ y Python ahorraron memoria a igual tiempo. Go, Java y Rust registraron menos tiempo y memoria, aunque un solo salto del temporizador no garantiza una aceleración estable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1157_number_theory.cpp](1157_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(B log B) | AC | 0.015 s | 216 KB | 11281313 |
| [1157_number_theory.go](1157_number_theory.go) | Go 1.14 x64 | number_theory | O(B log B) | AC | 0.031 s | 1172 KB | 11281331 |
| [1157_number_theory.java](1157_number_theory.java) | Java 1.8 | number_theory | O(B log B) | AC | 0.125 s | 1620 KB | 11281380 |
| [1157_number_theory.py](1157_number_theory.py) | Python 3.12 x64 | number_theory | O(B log B) | AC | 0.078 s | 700 KB | 11341613 |
| [1157_number_theory.rs](1157_number_theory.rs) | Rust 1.75 x64 | number_theory | O(B log B) | AC | 0.046 s | 300 KB | 11281448 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1157_number_theory_optimized.cpp](1157_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(B log B) | AC | 0.015 s | 120 KB | 11308304 |
| [1157_number_theory_optimized.java](1157_number_theory_optimized.java) | Java 1.8 | number_theory | O(B log B) | AC | 0.078 s | 420 KB | 11308317 |
| [1157_number_theory_optimized.py](1157_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(B log B) | AC | 0.078 s | 428 KB | 11308301 |
| [1157_number_theory_optimized.rs](1157_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(B log B) | AC | 0.015 s | 224 KB | 11308320 |
| [1157_number_theory_optimized.go](1157_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(B log B) | AC | 0.015 s | 1024 KB | 11331013 |
