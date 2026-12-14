# 1021. Un par de dos listas ordenadas con una suma dada

[Timus 1021](https://acm.timus.ru/problem.aspx?space=1&num=1021) · dificultad 148 · two_pointers, hashing

Problema original de la Segunda Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 7 de octubre de 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan dos listas de enteros: la primera ordenada de forma no decreciente y la
segunda de forma no creciente (`1 ≤ N_i ≤ 50 000` números cada una, cada
número entre -32768 y 32767). Decide si se puede elegir un número de cada
lista de modo que sumen exactamente 10000.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera lista: su tamaño y luego sus números, uno por línea. Después la
segunda lista con el mismo formato.

## Salida

`YES` si existe tal par, `NO` en caso contrario.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
-5
3
9998
3
10
7
2
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
3
1
2
3
3
9000
50
0
```

Salida:

```
NO
```

## Solución

**Dos punteros.** Se pone un puntero `i` al principio de la lista no decreciente
y `j` al principio de la no creciente, así que `up[i]` es el menor número que
queda de la primera lista y `down[j]` el mayor de la segunda. Se compara
`up[i] + down[j]` con 10000:

- igual: el par está encontrado;
- menor: `up[i]` no puede formar parte de ningún par, porque ni siquiera el
  mayor `down[j]` restante alcanza: se avanza `i`;
- mayor: `down[j]` no puede formar parte de ningún par, porque incluso el
  menor `up[i]` restante se pasa: se avanza `j`.

Cuando un puntero sale de su lista, no hay par. Cada paso descarta un
número: `O(N_1 + N_2)`.

Las bases de dos punteros almacenan ambas listas: `O(N_1 + N_2)` posiciones
enteras. C++, Go, Java y Rust optimizados leen la segunda como flujo y
guardan solo `O(N_1)` enteros estrechos más búferes fijos. Python sencillo
guarda datos de entrada/listas y el conjunto de complementos:
`O(N_1 + N_2)` posiciones enteras, más preparación según `I` bytes de
entrada; Rust sencillo también conserva la cadena de entrada. Python de direccionamiento directo usa `O(U)` bytes para `U = 65536` valores de 16 bits con signo,
más la línea actual. Inicializar el mapa da `O(N_1 + N_2 + U)` operaciones
deterministas, sin promedio de tabla hash.

**Hash.** Se meten `10000 - b` para cada `b` de la segunda lista en un
conjunto y se comprueba si algún número de la primera está en él; también
es lineal en promedio y no necesita el orden.

Detalles a tener en cuenta:

- la segunda lista está ordenada al revés: recorre ambas listas desde el
  principio;
- la suma 10000 puede requerir valores extremos, como `32767 + (-22767)`.

## Soluciones optimizadas

La solución optimizada en C++ analiza los números a mano desde un búfer
de 4 KB que se rellena con `fread`, en lugar de `scanf`. Guarda solo la
lista no decreciente, en `int16_t`, que admite cualquier número entre -32768
y 32767, y avanza su puntero mientras lee la lista no creciente, de modo
que la segunda lista nunca se guarda: versión optimizada de C++.

La solución optimizada en Go analiza los números byte a byte desde un
`bufio.Reader` en lugar de `fmt.Fscan`. Guarda solo la lista no decreciente,
en `int16`, que admite cualquier número entre -32768 y 32767, y avanza
su puntero mientras lee la lista no creciente, de modo que la segunda
lista nunca se guarda: versión optimizada de Go.

La solución optimizada en Java analiza los números a mano desde un búfer
de 4 KB que se rellena desde `System.in`, en lugar de `StreamTokenizer`.
Guarda solo la lista no decreciente, en `short`, que admite cualquier número
entre -32768 y 32767, y avanza su puntero mientras lee la lista
decreciente, de modo que la segunda lista nunca se guarda:
versión optimizada de Java.

La alternativa básica de direccionamiento directo en Python aprovecha que cada número va en su
propia línea y convierte cada línea según llega, en lugar de partir toda
la entrada en una lista. En vez de un conjunto, marca los números de la
primera lista en un `bytearray` de 65536 celdas, una por cada valor
posible entre -32768 y 32767. Para cada `b` de la segunda lista
comprueba primero que `10000 - b` está en ese intervalo y solo entonces
lo busca allí: versión básica Python de direccionamiento directo.

La solución optimizada en Rust analiza los números a mano desde un búfer
de 4 KB que se rellena desde la entrada estándar, en lugar de leer toda
la entrada en un `String`. Guarda solo la lista no decreciente, en `i16`, que
admite cualquier número entre -32768 y 32767, y avanza su puntero
mientras lee la lista no creciente, de modo que la segunda lista nunca se
guarda: versión optimizada de Rust.

### Mejora medida

Las parejas de las tablas describen costes observados de programas completos. Los detalles anteriores explican las diferencias reales de almacenamiento y algoritmo; se conservan las bases útiles.

- versión optimizada de C++: reducción de tiempo +80.77%;
  reducción de memoria +63.89%; base: versión básica de C++.

- versión optimizada de Go: reducción de tiempo +50.00%;
  reducción de memoria +57.25%; base: versión básica de Go.

- versión optimizada de Java: reducción de tiempo +37.60%;
  reducción de memoria +45.58%; base: versión básica de Java.

- versión básica Python de direccionamiento directo: reducción de tiempo -39.74%; reducción de
  memoria +95.36%; base: versión básica de Python.

- versión optimizada de Rust: reducción de tiempo +67.39%;
  reducción de memoria +86.55%; base: versión básica de Rust.

## Notas por lenguaje

Python de direccionamiento directo es una alternativa básica distinta de la intersección de conjuntos: usa el dominio de 65536 valores para pertenencia determinista y lee un valor por línea. Su pareja CPython es más lenta pero usa mucha menos memoria que la base de conjuntos. Explica el almacenamiento por dominio y aporta la evidencia admisible de poca memoria; no se etiqueta optimizada. Las filas nativas optimizadas conservan sus mejoras de dos punteros en flujo.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1021_two_pointers.cpp](1021_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(N1 + N2) | AC | 0.078 s | 576 KB | 11278250 |
| [1021_two_pointers.go](1021_two_pointers.go) | Go 1.14 x64 | two_pointers | O(N1 + N2) | AC | 0.062 s | 2620 KB | 11278252 |
| [1021_two_pointers.java](1021_two_pointers.java) | Java 1.8 | two_pointers | O(N1 + N2) | AC | 0.125 s | 904 KB | 11278257 |
| [1021_hashing.py](1021_hashing.py) | Python 3.12 x64 | hashing | O(N1 + N2) on average | AC | 0.078 s | 10700 KB | 11278255 |
| [1021_two_pointers.rs](1021_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(N1 + N2) | AC | 0.046 s | 2112 KB | 11278259 |
| [1021_hashing_implementation.py](1021_hashing_implementation.py) | Python 3.12 x64 | hashing, implementation | O(N1 + N2 + U), U = 65536 | AC | 0.109 s | 496 KB | 11304537 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1021_two_pointers_optimized.cpp](1021_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(N1 + N2) | AC | 0.015 s | 208 KB | 11304533 |
| [1021_two_pointers_optimized.go](1021_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(N1 + N2) | AC | 0.031 s | 1120 KB | 11304534 |
| [1021_two_pointers_optimized.java](1021_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(N1 + N2) | AC | 0.078 s | 492 KB | 11304535 |
| [1021_two_pointers_optimized.rs](1021_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(N1 + N2) | AC | 0.015 s | 284 KB | 11304536 |
