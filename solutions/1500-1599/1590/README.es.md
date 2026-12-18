# 1590. Contar subcadenas distintas

[Timus 1590](https://acm.timus.ru/problem.aspx?space=1&num=1590) · dificultad 186 · strings

Problema original de Alexey Zhevak, de la subregión oriental del NEERC del ACM ICPC 2007–2008, Ekaterimburgo, 27 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una cadena no vacía de `N ≤ 5000` letras latinas minúsculas, cuenta sus subcadenas contiguas distintas y no vacías. Tiempo: 2 segundos. Memoria: 64 MB.

## Entrada

La cadena.

## Salida

El número de subcadenas distintas.

## Evaluación

Se imprime un entero decimal. La comparación exacta normaliza los saltos de línea y elimina el espacio en blanco final. Cuentan los espacios iniciales y los tokens adicionales. Se incluyen bloques repetidos, una palabra de Fibonacci y 5000 letras iguales.

## Ejemplos

### Ejemplo 1

Entrada:

```
abbab
```

Salida:

```
11
```

## Solución

El algoritmo sencillo recomendado ordena todos los sufijos. El que empieza
en `i` tiene `N−i` prefijos no vacíos. Los ya vistos son exactamente los
prefijos compartidos con el sufijo anterior: todos los sufijos con cierto
prefijo ocupan un intervalo continuo en orden lexicográfico. La respuesta
es `N(N+1)/2` menos la suma de LCP entre sufijos adyacentes. El primero
aporta todos sus prefijos. Cada subcadena distinta se cuenta una sola vez.

Las cinco fuentes usan este algoritmo directo. Cada
comparación puede leer `O(N)` caracteres, por lo que el tiempo peor es
`O(N² log N)`. Las vistas C++, slices Go y slices prestados Rust necesitan
`O(N)` espacio auxiliar. Java 8 y Python bytes copian las subcadenas y
necesitan `O(N²)` espacio. Python busca el LCP por búsqueda binaria sobre
igualdad de prefijos, con comparaciones de bytes en C; conserva la cota
temporal. Las cinco implementaciones fueron aceptadas.

## Soluciones optimizadas

El autómata de sufijos agrupa subcadenas con el mismo conjunto de posiciones finales. Un estado v distinto de la raíz representa un único sufijo de su representante más largo por cada longitud desde len(link(v))+1 hasta len(v). La suma de los tamaños de estos intervalos cuenta cada subcadena distinta una vez. Al clonar se divide el intervalo y se copian las transiciones salientes. Con 26 letras, el tiempo total y el espacio son O(N). Hay a lo sumo 2N estados y la respuesta no supera 12 502 500.

## Notas por lenguaje

En C++ y Go la ordenación cumple el objetivo. Los autómatas densos también figuran como alternativas básicas. En C++ la ordenación ahorra memoria a igual tiempo. El autómata de Go tarda menos pero usa más memoria.

Java usa transiciones densas, Python guarda índices de 16 bits y Rust recorre listas dispersas de hasta 26 aristas. Estos autómatas registraron tiempos menores que la ordenación. Java y Python también redujeron la memoria, mientras que Rust usó más. Un único salto del temporizador no demuestra una mejora estable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1590_sorting_strings.cpp](1590_sorting_strings.cpp) | G++ 13.2 x64 | sorting, strings | O(N² log N) | AC | 0.015 s | 508 KB | 11308193 |
| [1590_sorting_strings.go](1590_sorting_strings.go) | Go 1.14 x64 | sorting, strings | O(N² log N) | AC | 0.031 s | 1228 KB | 11341580 |
| [1590_sorting_strings.java](1590_sorting_strings.java) | Java 1.8 | sorting, strings | O(N² log N) | AC | 0.187 s | 28464 KB | 11308195 |
| [1590_sorting_strings.py](1590_sorting_strings.py) | Python 3.12 x64 | sorting, strings | O(N² log N) | AC | 0.109 s | 14664 KB | 11308191 |
| [1590_sorting_strings.rs](1590_sorting_strings.rs) | Rust 1.75 x64 | sorting, strings | O(N² log N) | AC | 0.031 s | 304 KB | 11341581 |
| [1590_strings.cpp](1590_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1428 KB | 11287986 |
| [1590_strings.go](1590_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.015 s | 2328 KB | 11287991 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1590_strings_optimized.java](1590_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.093 s | 2412 KB | 11287997 |
| [1590_strings_optimized.py](1590_strings_optimized.py) | Python 3.12 x64 | strings | O(N) | AC | 0.093 s | 1120 KB | 11326686 |
| [1590_strings_optimized.rs](1590_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 504 KB | 11308189 |
