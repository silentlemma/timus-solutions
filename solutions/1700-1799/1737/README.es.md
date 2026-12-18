# 1737. Mnemotecnia y palíndromos 3

[Timus 1737](https://acm.timus.ru/problem.aspx?space=1&num=1737) · dificultad 254 · strings

Problema original de Alexander Ipatov, del XIV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Listar en orden alfabético todas las palabras de longitud n sobre las
letras a, b y c que no tienen ninguna subcadena palíndroma de dos o más
letras. Si ocuparían más de 100 000 letras en total, imprimir
`TOO LONG`.

## Entrada

n (1 ≤ n ≤ 20 000).

## Salida

Las palabras, una por línea, o `TOO LONG`.

## Evaluación

El manifiesto usa exact: el ejecutor compara output.rstrip()==expected.rstrip(). Ignora blancos al final de toda la salida; espacios internos, saltos, orden, palabras ausentes y mayúsculas sí importan. Los vocablos van en orden lexicográfico, uno por línea. Los saltos no cuentan en el límite de 100000 letras: n=16666 da 99996 letras y 100002 bytes con seis LF, todavía se lista; n=16667 imprime TOO LONG.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
abcabcab
acbacbac
bacbacba
bcabcabc
cabcabca
cbacbacb
```

## Solución

Un palíndromo de dos o más letras tiene en su centro un palíndromo de
dos o tres letras, así que basta con que no haya dos letras vecinas
iguales ni dos letras iguales a una de distancia. Entonces tres letras
seguidas cualesquiera son a, b y c en algún orden, y cada letra repite
la de tres posiciones atrás: la palabra es uno de los seis órdenes de
a, b y c repetido. Así hay tres palabras para n = 1 y seis para todo n
mayor, y la respuesta es `TOO LONG` cuando 6n > 100 000, es decir, desde
n = 16 667. `O(n)`.

Las versiones básicas construyen hasta seis cadenas de longitud n antes de comprobar el límite. Consumen O(n) tiempo y espacio incluso al superar el límite. La salida optimizada de Python ocupa O(n) bytes solo al imprimir palabras. Los búferes de salida nativos son acotados. Leer los I bytes de entrada de una vez añade O(I) espacio.

Nuestro n=8 repite dos veces cada orden de tres letras y añade sus dos primeras letras. Las seis salidas son distintas, ya ordenadas y suman 48 letras.

Trampas:

- para n = 1 los seis órdenes dan solo tres palabras distintas;
- el límite es sobre la longitud total, no sobre el número de palabras.

## Soluciones optimizadas

Para n ≥ 2 se enumeran las dos primeras letras distintas en orden lexicográfico. La restante completa el período. Para n = 1 se escriben las tres letras por separado. Se comprueba el límite antes de formar las palabras. C++ duplica un prefijo de períodos completos copiando como máximo su longitud actual, sin solapar regiones. El búfer fijo de 100006 bytes contiene toda la salida con sus saltos de línea. Go, Java y Rust repiten bloques de 3072 bytes. Python resta de 3 los dos primeros índices, une seis cadenas de bytes y las escribe de una vez. El tiempo es lineal en los bytes leídos y escritos.

## Notas por lenguaje

C++, Go, Java y Python redujeron el tiempo y la memoria. Rust usó menos memoria en el mismo tiempo. Python vacía el búfer de salida antes de cerrar el proceso independiente mediante os._exit.

Las versiones básicas de Go, Java y Rust enumeran explícitamente los seis períodos, que son todas las permutaciones de abc. Las palabras de la longitud solicitada se construyen durante la ejecución.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1737_strings.cpp](1737_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 232 KB | 11308913 |
| [1737_strings.go](1737_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1448 KB | 11289457 |
| [1737_strings.java](1737_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 3016 KB | 11308916 |
| [1737_strings.py](1737_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 980 KB | 11308917 |
| [1737_strings.rs](1737_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 328 KB | 11289460 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1737_strings_optimized.cpp](1737_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(output size) time; fixed 100006-byte output buffer | AC | 0.015 s | 172 KB | 11327410 |
| [1737_strings_optimized.go](1737_strings_optimized.go) | Go 1.14 x64 | strings | O(output size) | AC | 0.015 s | 964 KB | 11308824 |
| [1737_strings_optimized.java](1737_strings_optimized.java) | Java 1.8 | strings | O(output size) | AC | 0.093 s | 388 KB | 11308825 |
| [1737_strings_optimized.rs](1737_strings_optimized.rs) | Rust 1.75 x64 | strings | O(output size) | AC | 0.015 s | 196 KB | 11308826 |
| [1737_strings_implementation_optimized.py](1737_strings_implementation_optimized.py) | Python 3.12 x64 | strings, implementation | O(output size) | AC | 0.062 s | 736 KB | 11329036 |
