# 1196. Cuántas fechas de la lista de un estudiante tiene también el profesor

[Timus 1196](https://acm.timus.ru/problem.aspx?space=1&num=1196) · dificultad 52 · binary_search, hashing

Problema original del folclore, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un profesor tiene una lista ordenada de `1 ≤ N ≤ 15000` años, y un
estudiante escribe `1 ≤ M ≤ 10⁶` años en cualquier orden; ambas listas
pueden repetir años, cada uno de 1 a `10⁹`. Hay que contar las entradas
de la lista del estudiante que también aparecen en la del profesor.

Límite de tiempo: 1.5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y los años del profesor, uno por línea, y luego `M` y los del
estudiante.

## Salida

El número de entradas que coinciden.

## Evaluación

Las pruebas comparan exactamente el token entero de respuesta e ignoran blancos y saltos de línea entre tokens. No exigen un formato particular de blancos alrededor.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
1400
1700
2001
6
1700
1400
1700
1600
2001
1999
```

Salida:

```
4
```

## Solución

La lista del profesor ya viene ordenada, así que cada año del estudiante
se busca por bisección; cada coincidencia cuenta, incluidas las
repeticiones del lado del estudiante, mientras que las repeticiones del
lado del profesor no cambian nada. `O(N + M log(N + 1))`. Hay hasta 1 015 002 enteros incluidos ambos recuentos.
El análisis con búfer cambia el coste de entrada; los tiempos del programa
completo no separan la lectura de las búsquedas.

Las búsquedas cuestan O(N+M log(N+1)) más O(I) lectura. C++/Go/Java conservan O(N) años y lectores acotados. Rust guarda String y vector docente, O(I+N). Ambos Python procesan consultas en flujo y usan O(U+L) para U años distintos y línea máxima L; O(N+M) hash es esperado, no garantía contra colisiones.

Detalles a tener en cuenta:

- un año que el estudiante escribe dos veces cuenta dos veces;
- la entrada tiene alrededor de un millón de líneas, así que una lectura lenta
  línea a línea puede pasarse de tiempo en algunos lenguajes.

Las respuestas se compararon con una solución escrita aparte, que usa un
conjunto hash, en todas las pruebas.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

C++ optimizado analiza a mano hasta 1 015 002 tokens enteros desde bloques de 64 KB leídos con `fread`, en lugar de llamar a `scanf` para cada token. La búsqueda binaria no cambia.

Go usa parser de 4 KB, años int32 y búsqueda binaria propia. Python convierte una fecha por línea y cuenta las conocidas con map. Rust se cubre con la fuente legible que conserva String de entrada y vector del profesor.

## Notas por lenguaje

- Python guarda los años del profesor en un conjunto; los demás lenguajes
  buscan por bisección en el arreglo ordenado.
- Python lee los años del estudiante línea a línea. Partir toda la
  entrada de una vez deja vivas a la vez un millón de cadenas pequeñas,
  unos 62 MB, y esa versión superó el límite de 64 MB en la prueba 8.

La versión optimizada en Java analiza los años directamente desde bytes almacenados en un búfer y busca en el arreglo ordenado de valores primitivos, sin boxing.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1196_binary_search.cpp](1196_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.687 s | 256 KB | 11283484 |
| [1196_binary_search.go](1196_binary_search.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.171 s | 5576 KB | 11283485 |
| [1196_binary_search.java](1196_binary_search.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.328 s | 592 KB | 11303453 |
| [1196_binary_search.rs](1196_binary_search.rs) | Rust 1.75 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.031 s | 9300 KB | 11283493 |
| [1196_hashing.py](1196_hashing.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.687 s | 1456 KB | 11283490 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1196_binary_search_optimized.cpp](1196_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.046 s | 248 KB | 11335527 |
| [1196_binary_search_optimized.go](1196_binary_search_optimized.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.062 s | 996 KB | 11303718 |
| [1196_hashing_optimized.py](1196_hashing_optimized.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.343 s | 1324 KB | 11303721 |
| [1196_binary_search_optimized.java](1196_binary_search_optimized.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.218 s | 456 KB | 11331037 |
