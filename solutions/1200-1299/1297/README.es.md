# 1297. El palíndromo más largo y más a la izquierda

[Timus 1297](https://acm.timus.ru/problem.aspx?space=1&num=1297) · dificultad 82 · strings, greedy

Problema original de Evgeny Krokhalev, de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se da una línea de como mucho 1000 letras latinas. Hay que imprimir su
subcadena más larga que se lee igual en ambos sentidos; si hay varias,
la que está más a la izquierda. Mayúsculas y minúsculas son letras
distintas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La línea.

## Salida

La subcadena palíndroma más larga.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`). Deben coincidir
las letras y el caso del palíndromo máximo más a la izquierda; los espacios
alrededor no importan. Una respuesta vacía no contiene tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
Xnoonxabbay
```

Salida:

```
noon
```

## Solución

Todo palíndromo tiene un centro: una letra si su longitud es impar, el
hueco entre dos letras si es par. Una línea no vacía de n letras tiene 2n − 1
centros; una línea vacía tiene cero. Desde cada uno se expande hacia fuera mientras las letras de
ambos lados coincidan. La expansión llega al palíndromo más largo con
ese centro, y los más cortos empiezan más a la derecha, así que nunca
ganan.

El mejor palíndromo es el más largo y, entre iguales, el de menor
inicio. `O(n²)` en el peor caso (una línea de una sola letra), solo
unas 500 000 comparaciones para n = 1000.

La expansión por centros usa `O(1)` índices después de leer el texto. Todas las bases guardan el texto: espacio auxiliar `O(n+B)` con
búferes acotados B y posible copia de respuesta.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: C++/Go/Java/Python/Rust (básicas): `O(n+B)`; Rust (alternativa separada conservada): `O(n+B)`; C++ (alternativa separada conservada): `O(W+B), W=1000`; Python (alternativa separada conservada): `O(n+B)`. n es la longitud del texto, B el almacenamiento acotado de E/S y W la capacidad máxima fija de entrada. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

El algoritmo de Manacher lo haría en `O(n)`, pero con este tamaño no
hace falta.

Detalles a tener en cuenta:

- las letras se comparan tal cual, así que `K` y `k` son distintas
  (pruebas 01, 04 y 10);
- si todas las letras son distintas, la respuesta es la primera letra
  (prueba 03); no tener vecinas iguales descarta los palíndromos de
  longitud par, pero permite los impares, como `aba` (prueba 06);
- los empates se los lleva el palíndromo de más a la izquierda
  (pruebas 05 y 06);
- los palíndromos de longitud par necesitan sus propios centros
  (pruebas 05 y 08).

La programación dinámica por intervalos valida independientemente longitud, mayúsculas y desempate izquierdo en cadenas pequeñas; enumerar subcadenas puede comprobar ese oráculo. El runner usa respuestas guardadas y su base C++ declarada cuando se seleccionan casos generados. Esos métodos no son comprobaciones extra del runner.

## Soluciones optimizadas

La alternativa C++ lee letras con getchar en1000 bytes hasta blanco y escribe el intervalo directamente. Rust lee y escribe bytes sin cadena UTF-8 intermedia. Ambas conservan expansión por centros y almacenamiento del tamaño de entrada.

Hacer crecer el mejor palíndromo (Python): el que acaba en la letra siguiente supera al mejor anterior como mucho en2, pues quitar extremos deja uno que termina una letra antes. Comprueba longitudes best+2 y best+1 comparando porción y reverso. Las operaciones nativas reducen bucles Python, pero mantienen O(n^2) tiempo peor y O(n) espacio máximo.

Comparaciones registradas: Python: menos tiempo a costa de más memoria; C++: igual tiempo con menos memoria; Rust: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

- Las soluciones sencillas leen la línea entera y quitan los espacios
  sobrantes, como un `\r` final, antes de buscar.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Java; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1297_strings.cpp](1297_strings.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 348 KB | 11335782 |
| [1297_strings.go](1297_strings.go) | Go 1.14 x64 | strings | O(n^2) | AC | 0.031 s | 1044 KB | 11335787 |
| [1297_strings.java](1297_strings.java) | Java 1.8 | strings | O(n^2) | AC | 0.109 s | 416 KB | 11335790 |
| [1297_strings.py](1297_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.187 s | 376 KB | 11335794 |
| [1297_strings.rs](1297_strings.rs) | Rust 1.75 x64 | strings | O(n^2) | AC | 0.031 s | 236 KB | 11335797 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1297_greedy_optimized.py](1297_greedy_optimized.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.109 s | 464 KB | 11303737 |
| [1297_strings_optimized.cpp](1297_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 80 KB | 11335799 |
| [1297_strings_optimized.rs](1297_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n^2) | AC | 0.015 s | 192 KB | 11335805 |
