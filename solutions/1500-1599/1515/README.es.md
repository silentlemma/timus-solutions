# 1515. La menor suma positiva que no se puede formar con los billetes

[Timus 1515](https://acm.timus.ru/problem.aspx?space=1&num=1515) · dificultad 215 · greedy

Problema original de Ilya Grebnov, Nikita Rybak y Dmitry Kovalioff, de Timus Top Coders: Third Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay un billete de cada uno de N valores (1 ≤ N ≤ 100), dados en orden
creciente, cada uno de 1 a 10⁶. Hay que hallar el menor valor positivo
que no es la suma de algunos de esos billetes; un solo billete cuenta
como suma.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N. La segunda contiene N denominaciones enteras en orden estrictamente creciente.

## Salida

El menor entero positivo que no puede pagarse con un subconjunto de los billetes.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
1 2 5 6 9 20
```

Salida:

```
4
```

## Solución

Se recorren los valores en orden creciente guardando reach, el mayor
número tal que toda suma de 1 a reach se puede pagar. Si el siguiente
valor d es como mucho reach + 1, también se puede pagar toda suma hasta
reach + d: las sumas hasta reach como antes, y las mayores como d más
una suma hasta reach. Si d > reach + 1, entonces reach + 1 no se puede
pagar: los valores tomados suman solo reach, y cualquier otro valor ya
es mayor que reach + 1 por sí solo. La respuesta es reach + 1. La entrada ya está ordenada, por lo que no hace falta volver a ordenarla.
El tiempo es `O(N)` y el algoritmo mantiene `O(1)` de estado adicional.
C++, Go y Java leen los valores en flujo; Python y Rust también guardan
la entrada, usando `O(N)` de memoria.

Detalles a tener en cuenta:

- el orden creciente dado es esencial para la prueba voraz; no hace falta
  ordenar de nuevo (pruebas 05, 06 con N = 100);
- sin un billete de 1 la respuesta es 1 (pruebas 03, 06);
- la respuesta puede superar todos los valores, hasta la suma de todos
  más uno (pruebas 04, 05, gen2);
- el primer hueco termina el recorrido y ningún valor posterior lo
  llena: con 1 y 3 falta la suma 2 (prueba 07).

## Soluciones optimizadas

Go lee toda la entrada en un bloque de bytes y decodifica cada valor cuando se necesita. El cálculo se detiene en el primer hueco, aunque toda la entrada ya esté en memoria. Para I bytes cuesta O(I + N) tiempo y O(I) espacio de entrada. El estado voraz solo necesita la suma acumulada.

## Notas por lenguaje

El resultado no supera 100·10⁶ + 1 y cabe en un entero de 32 bits con signo. La variante Go redujo tiempo y memoria. El recorrido en flujo necesita espacio adicional constante. Guardar todos los valores o tokens ocupa O(N) con denominaciones acotadas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1515_greedy.cpp](1515_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 112 KB | 11307976 |
| [1515_greedy.go](1515_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 1072 KB | 11307979 |
| [1515_greedy.java](1515_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.078 s | 420 KB | 11307981 |
| [1515_greedy.py](1515_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.093 s | 352 KB | 11307983 |
| [1515_greedy.rs](1515_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 220 KB | 11307984 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1515_greedy_parsing_optimized.go](1515_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(N) | AC | 0.015 s | 936 KB | 11328888 |
