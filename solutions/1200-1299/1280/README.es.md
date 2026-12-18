# 1280. Verificar precedencias mediante posiciones de la permutación inversa

[Timus 1280](https://acm.timus.ru/problem.aspx?space=1&num=1280) · dificultad 140 · graphs

Problema original de Sergey Volchenkov, Vladimir Pinaev y Michael Kopachev, del cuarto de final de la región central de Rusia del ACM ICPC 2003–2004, Rybinsk, 15–16 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay 1 ≤ N ≤ 1000 asignaturas y 0 ≤ M ≤ 100 000 reglas "s u": la
asignatura s debe estudiarse antes que la u. ¿Es el orden dado de las N
asignaturas compatible con todas las reglas?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y M, las M reglas y luego el orden de las N asignaturas. Las
asignaturas se numeran de 1 a N. Ambos extremos de cada regla están en
`1..N`, y el orden dado es una permutación garantizada de esos `N` números.

## Salida

`YES` o `NO`.

## Comprobación

Como en `tests.json`, se comparan tokens: exactamente un `YES` o `NO`,
respetando mayúsculas, según se cumplan todos los requisitos. Los espacios
alrededor no importan; se rechazan tokens adicionales.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 4
1 3
2 3
3 4
1 4
2 1 3 4
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
4 4
1 3
2 3
3 4
1 4
4 2 3 1
```

Salida:

```
NO
```

## Solución

Guardamos las M reglas. Construimos la permutación inversa `place[order[i]] = i`, posición de cada materia en el orden propuesto. Una regla s→u se cumple exactamente si `place[s] < place[u]`; devolvemos YES si todas cumplen. Es necesario y suficiente porque el requisito consiste precisamente en esas relaciones de precedencia.

Sea I la entrada en bytes y B la capacidad acotada del búfer. Tiempo básico O(I+N+M). C++/Go/Java con búfer guardan O(N+M+B) espacio; Python/Rust de entrada completa añaden O(I) texto/tokens, total O(I+N+M). Con tokens de ancho acotado y formato normal, tiempo O(N+M).

Comprobar la permutación propuesta también detecta ciclos: todo ciclo dirigido contiene una regla que no apunta estrictamente hacia delante. En otro caso, las desigualdades estrictas de posiciones alrededor del ciclo se contradirían. Un bucle tiene posiciones iguales y también se rechaza. No hace falta otra ordenación topológica.

Detalles a tener en cuenta:

- basta incumplir una regla para responder `NO`; el plan de la prueba 02
  incumple tres reglas: 1 → 3, 3 → 4 y 1 → 4;
- una regla puede ir de una asignatura a sí misma, y ningún orden la
  cumple (prueba 04);
- las reglas pueden repetirse (prueba 07);
- sin reglas cualquier orden vale (prueba 06).

## Soluciones optimizadas

La solución optimizada en C++ analiza los números a mano desde un búfer
de 4 KB en lugar de `scanf` y guarda las reglas como una matriz de bits,
una fila `std::bitset` por asignatura, en lugar de dos arreglos de `int`
para hasta 100 000 reglas. Con `N ≤ 1000` la matriz ocupa unos 125 KB, y
las reglas repetidas comparten un bit. La comprobación recorre luego los
`N²` pares de asignaturas, como mucho un millón de bits.

La solución optimizada en Go analiza los números byte a byte desde el
`bufio.Reader` en lugar de `fmt.Fscan` y guarda los extremos de las
reglas en dos slices de `uint16`, que admiten números de asignatura
hasta 1000, en lugar de slices de `int` cuatro veces más grandes.

La solución optimizada en Java analiza los números a mano desde un búfer
de 4 KB en lugar de `StreamTokenizer` y guarda las reglas como una
matriz de bits en un arreglo de `long`, `N` filas de `⌈N / 64⌉`
palabras, unos 125 KB con `N ≤ 1000`, en lugar de dos arreglos de `int`
para hasta 100 000 reglas. La comprobación recorre luego los `N²` pares
de asignaturas.

La solución optimizada en Python lee la entrada en trozos de 8 KB y
convierte los tokens trozo a trozo en lugar de partir toda la entrada de
una vez, y guarda los extremos de las reglas en un `array("H")` de
números sin signo de 16 bits, que admiten números de asignatura hasta
1000, en lugar de una lista de tuplas.

La solución optimizada en Rust analiza los números a mano desde un búfer
de 4 KB en lugar de leer toda la entrada en un `String`, y guarda las
reglas como pares `(u16, u16)`, que admiten números de asignatura hasta
1000, en lugar de pares `(usize, usize)` cuatro veces más grandes.

Go, Python y Rust optimizados conservan los extremos, posiciones y
búferes acotados: espacio `O(N + M + B)` y tiempo `O(I + N + M)`.
Python retiene solo los tokens de un bloque de 8 KB y el token sin
terminar, no toda la entrada. La matriz C++ tiene capacidad fija
`W = 1000`: `(W+1)` filas de `ceil((W+1)/64)` palabras de 64 bits,
unos 125 KiB incluso con `N` pequeño, más posiciones y búferes
`O(W+B)`. Java reserva `N·ceil(N/64)` palabras de 64 bits más
`O(N+B)` de posiciones y búferes. Ambas matrices comprueban todas
las parejas en `O(I + M + N²)`; las reglas repetidas comparten un bit.

### Mejora medida

Las comparaciones usan las parejas seleccionadas de las tablas.
La auditoría guardada admite todos los fuentes optimizados por los
[criterios compartidos](../../RATING_CRITERIA.md): C++, Java y Rust usan
ranking ordinario solo por tiempo, al estar por debajo de 1024 KB; Go
y Python usan la referencia del grupo pequeño del mismo compilador
en tiempo y memoria. Se conservan las versiones sencillas significativas,
incluidos C++ y Python base cuyos envíos no cumplen el criterio rápido.

- versión optimizada de C++: reducción de tiempo +86.24%; reducción de
  memoria +76.23%; base: versión básica de C++.

- versión optimizada de Go: reducción de tiempo +75.20%; reducción de
  memoria +61.24%; base: versión básica de Go.

- versión optimizada de Java: reducción de tiempo +0.00%; reducción de
  memoria +57.10%; base: versión básica de Java.

- versión optimizada de Python: reducción de tiempo +0.00%; reducción de
  memoria +92.63%; base: versión básica de Python.

- versión optimizada de Rust: reducción de tiempo +0.00%; reducción de
  memoria +84.16%; base: versión básica de Rust.

## Notas por lenguaje

- Todos los lenguajes guardan los lugares en un arreglo y comprueban con
  él cada regla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1280_graphs.cpp](1280_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + N + M) | AC | 0.109 s | 976 KB | 11284403 |
| [1280_graphs.go](1280_graphs.go) | Go 1.14 x64 | graphs | O(I + N + M) | AC | 0.125 s | 3416 KB | 11284414 |
| [1280_graphs.java](1280_graphs.java) | Java 1.8 | graphs | O(I + N + M) | AC | 0.140 s | 1324 KB | 11284421 |
| [1280_graphs.py](1280_graphs.py) | Python 3.12 x64 | graphs | O(I + N + M) | AC | 0.171 s | 24372 KB | 11284417 |
| [1280_graphs.rs](1280_graphs.rs) | Rust 1.75 x64 | graphs | O(I + N + M) | AC | 0.015 s | 3688 KB | 11284425 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1280_graphs_optimized.cpp](1280_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + N² + M) | AC | 0.015 s | 232 KB | 11304469 |
| [1280_graphs_optimized.go](1280_graphs_optimized.go) | Go 1.14 x64 | graphs | O(I + N + M) | AC | 0.031 s | 1324 KB | 11304470 |
| [1280_graphs_optimized.java](1280_graphs_optimized.java) | Java 1.8 | graphs | O(I + N² + M) | AC | 0.140 s | 568 KB | 11304471 |
| [1280_graphs_optimized.py](1280_graphs_optimized.py) | Python 3.12 x64 | graphs | O(I + N + M) | AC | 0.171 s | 1796 KB | 11304472 |
| [1280_graphs_optimized.rs](1280_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + N + M) | AC | 0.015 s | 584 KB | 11304473 |
