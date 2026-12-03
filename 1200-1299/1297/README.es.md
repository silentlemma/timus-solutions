# 1297. El palíndromo más largo y más a la izquierda

[Timus 1297](https://acm.timus.ru/problem.aspx?space=1&num=1297) · dificultad 82 · strings, greedy

Problema original de Evgeny Krokhalev, de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1297_strings.cpp` — #11335782, 0.015 s / 348 KB; `1297_strings.go` — #11335787, 0.031 s / 1 044 KB; `1297_strings.java` — #11335790, 0.109 s / 416 KB; `1297_strings.py` — #11335794, 0.187 s / 376 KB; `1297_strings.rs` — #11335797, 0.031 s / 236 KB; `1297_strings_optimized.cpp` — #11335799, 0.015 s / 80 KB; `1297_strings_optimized.java` — #11335801, 0.14 s / 352 KB; `1297_strings_optimized.rs` — #11335805, 0.015 s / 192 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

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

La expansión por centros usa `O(1)` índices después de leer el texto.
Todas las bases guardan el texto: espacio auxiliar `O(n+B)` con
búferes acotados B y posible copia de respuesta. C++, Java y Python
pueden copiar la subcadena; Go y Rust pueden referirse al texto existente.
Rust rápido aún lee toda la entrada en un Vec de bytes, también
`O(n+B)`, no almacenamiento total constante. C++ rápido tiene array
fijo W=1000; Java rápido W+1 bytes y lector1024: espacio real
`O(W+B)`, o `O(n+B)` si la capacidad escala con la entrada. Python
voraz guarda entrada, cortes candidatos y copias invertidas: pico
`O(n+B)`, aunque los índices sean constantes. Comparar cortes puede
costar `O(n)` por posición, dando tiempo peor `O(n²)`.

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

DP independiente por intervalos verifica cada respuesta fija/generada,
incluido caso exacto y desempate izquierdo. Se contrasta por enumeración
directa en cadenas pequeñas exhaustivas y 300 aleatorias con semilla fija;
ambos main Python reales también se ejecutan en el host.

## Soluciones optimizadas

**Mediciones históricas anteriores al reenvío de comentarios.** La solución optimizada en C++ lee las letras una a una con `getchar`, en
lugar de leer la línea entera, en un arreglo fijo para las a lo sumo
1000 letras, hasta el primer espacio en blanco. Escribe la respuesta
directamente desde ese arreglo, sin construir una cadena: 92 KB en lugar
de 364 KB, con el mismo tiempo. La solución optimizada en Rust lee y
escribe las letras como bytes, sin una cadena UTF-8 en medio: 0.015 s en
lugar de 0.046 s y 208 KB en lugar de 244 KB. La búsqueda desde cada
centro es la misma.

**Mediciones históricas anteriores al reenvío de comentarios.** **Hacer crecer el mejor palíndromo** (Python). Un palíndromo que termina
en la letra siguiente es a lo sumo 2 más largo que el mejor hallado: si
se le quitan los extremos, queda un palíndromo que termina una letra
antes. Así que para cada letra solo se comprueban los dos candidatos de
longitud best + 2 y best + 1 que terminan en ella, comparando el trozo
con su inverso, cosa que Python hace en C: 0.109 s en lugar de 0.171 s,
aunque la memoria sube de 452 KB a 464 KB.

## Notas por lenguaje

- Las soluciones sencillas leen la línea entera y quitan los espacios
  sobrantes, como un `\r` final, antes de buscar.

**Mediciones históricas anteriores al reenvío de comentarios.** Expandir desde cada centro en un único arreglo de bytes y escribir directamente el intervalo elegido. El envío aceptado 11303459 tardó 0.093 s y usó 384 KB. La versión sencilla tardó 0.125 s y usó 444 KB.

La auditoría actual del código exacto admite la base Java legible #11335790 (0.109 s / 416 KB) por tiempo. Así cubre las versiones docente y rápida de Java sin otra copia. La alternativa Java con arreglo de bytes #11335801 (0.140 s / 352 KB) incumple tiempo y conserva un asterisco; su menor memoria no exime del criterio de tiempo. Python rápido queda cubierto por el archivo voraz con rebanadas `1297_greedy.py` #11303737. También requiere O(n²) en el peor caso: como máximo dos comprobaciones por posición aún realizan rebanadas e inversiones de tiempo lineal. Las mediciones emparejadas de la tabla confirman que cumple el criterio; `1297_strings.py` sigue como versión docente. Las demás familias también tienen filas de código exacto que cumplen los [criterios comunes](../../RATING_CRITERIA.md).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1297_strings.cpp](1297_strings.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 348 KB | 11335782 |
| [1297_strings.go](1297_strings.go) | Go 1.14 x64 | strings | O(n^2) | AC | 0.031 s | 1 044 KB | 11335787 |
| [1297_strings.java](1297_strings.java) | Java 1.8 | strings | O(n^2) | AC | 0.109 s | 416 KB | 11335790 |
| [1297_strings.py](1297_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.187 s | 376 KB | 11335794 |
| [1297_strings.rs](1297_strings.rs) | Rust 1.75 x64 | strings | O(n^2) | AC | 0.031 s | 236 KB | 11335797 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1297_greedy.py](1297_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.109 s | 464 KB | 11303737 |
| [1297_strings_optimized.cpp](1297_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 80 KB | 11335799 |
| [1297_strings_optimized.rs](1297_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n^2) | AC | 0.015 s | 192 KB | 11335805 |
| [1297_strings_optimized.java](1297_strings_optimized.java) \* | Java 1.8 | strings | O(n^2) | AC | 0.14 s | 352 KB | 11335801 |


\* Accepted; aún no alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse.
