# 1003. Primera respuesta de paridad contradictoria

[Timus 1003](https://acm.timus.ru/problem.aspx?space=1&num=1003) · dificultad 385 · dsu, hashing

Problema original de la Olimpiada Centroeuropea de Informática 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay una secuencia desconocida de `L` bits (`L ≤ 10^9`). Llegan en orden
`q ≤ 5000` afirmaciones; la afirmación `i` dice que la cantidad de unos entre
los bits `l..r` (numerados desde 1, `l ≤ r`) es par o impar.

Encuentra el mayor `X` tal que alguna secuencia de bits cumple las primeras
`X` afirmaciones. Si todas pueden cumplirse a la vez, `X = q`.

La entrada contiene varias pruebas de este tipo.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Las pruebas van una tras otra. Una prueba es una línea con `L`, una línea con
`q` y `q` líneas `l r even` o `l r odd`. Una línea `-1` termina la entrada.

## Salida

Para cada prueba, una línea con `X`.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
3
1 2 odd
3 4 even
1 4 even
-1
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
8
4
1 8 even
1 4 odd
5 8 odd
2 3 even
3
2
1 3 odd
1 3 even
-1
```

Salida:

```
4
1
```

## Solución

Sea `P(k)` la paridad de la cantidad de unos entre los primeros `k` bits, con
`P(0) = 0`. Una afirmación sobre `l..r` dice `P(l-1) xor P(r) = 0` (par) o `1`
(impar). Y al revés, cualquier valor de `P` con `P(0) = 0` proviene de
exactamente una secuencia de bits. Por eso las afirmaciones son compatibles
exactamente cuando el sistema de ecuaciones `P(a) xor P(b) = w` tiene
solución.

Se procesan las afirmaciones en orden con una estructura de conjuntos
disjuntos sobre las posiciones de prefijos que guarda, para cada nodo, la
paridad respecto a su padre. `find` devuelve la raíz y la paridad del nodo
respecto a ella. Para una ecuación nueva: si ambos extremos están en el mismo
conjunto, la ecuación debe coincidir con las paridades ya conocidas; si no, se
unen los conjuntos con la paridad correcta en la arista nueva. La primera
ecuación que no coincide da `X`.

Las posiciones llegan hasta `10^9`, pero aparecen como mucho `2q`; tablas hash les asignan IDs consecutivos. Con compresión de caminos y unión por rango, las versiones hash tardan `O(q · α(q))` esperado por prueba; Python didáctico omite rangos y tarda `O(q log q)` esperado. Se suponen operaciones hash de tiempo constante esperado, sin garantía para el peor caso de colisiones. DSU, mapas y preguntas almacenadas usan `O(q)` espacio auxiliar por prueba. Python básico y Rust analizan números y palabras de paridad con bloques fijos de 4096 bytes; imprimen por caso o mediante un búfer de salida acotado. No conservan la entrada ni la salida agregadas. Los lectores de líneas de Java y Python optimizado retienen además la línea actual. El tiempo total incluye los bytes de entrada y salida procesados.

El manifiesto contiene quince casos, incluidos dieciséis tests consecutivos con el máximo de preguntas para comprobar recargas y reinicio del estado. El generador de flujo admite un mayor número de tests para regresiones de memoria separadas; el repositorio no almacena esos datos grandes.

Detalles a tener en cuenta:

- las ecuaciones relacionan los prefijos `l-1` y `r`, no `l` y `r`;
- después de la primera contradicción hay que seguir leyendo el resto de la
  prueba;
- una prueba puede no tener ninguna afirmación.

## Soluciones optimizadas

C++ optimizado lee un caso, ordena y elimina duplicados de todas las posiciones de prefijo y localiza sus índices por búsqueda binaria. Un enlace de 16 bits guarda `2 * parent + edge parity`; como máximo `2q` nodos caben en esa representación. La unión por rango limita la profundidad de la compresión recursiva. Ordenar y buscar índices requiere O(q log q) tiempo y O(q) espacio.

Python optimizado asigna índices bajo demanda mediante una tabla hash. Combina padre y paridad de arista en enteros ordinarios de una lista, con rangos separados en un bytearray. La división iterativa del camino conecta un nodo con su abuelo, combina paridades y avanza al padre original. Python básico guarda las preguntas del caso y una ruta explícita durante la compresión; la versión optimizada evita ambas listas, consume tokens de líneas de forma perezosa y lee todas las afirmaciones después de la primera contradicción. El trabajo esperado de DSU y hash es O(q alpha(q)) por caso, con O(q) estado más la línea actual y el procesamiento de entrada y salida.

Las bases legibles de C++, Go, Java y Rust ya proporcionan cobertura admisible. Python básico conserva valor didáctico pero incumple su umbral de tiempo; su fuente optimizada separada aporta cobertura. Se aplican los [criterios compartidos](../../../docs/RATING_CRITERIA.md) a cada compilador y fuente exactos. Solo las tablas contienen identificadores Accepted actuales y mediciones emparejadas.

El envío C++ optimizado seleccionado empata el tiempo registrado de su base y usa menos memoria. Python optimizado mejora ambas mediciones. Estas observaciones emparejadas incluyen ruido del juez y no aíslan el efecto de un único cambio de implementación.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- **C++**: `std::unordered_map<int, int>` para los identificadores; un `find`
  recursivo está bien, los árboles son poco profundos con unión por rango.
- **Go**: `map[int]int` y un `find` recursivo con compresión de caminos.
- **Python**: un `find` iterativo que comprime el camino y recalcula las
  paridades de sus nodos.
- **Java**: arreglos de tamaño `2q` por prueba, `HashMap<Integer, Integer>`
  para los identificadores, `find` iterativo.
- **Rust**: `HashMap<i64, usize>` con `entry.or_insert_with` para crear
  nodos; `find` iterativo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1003_dsu_hashing.cpp](1003_dsu_hashing.cpp) | G++ 13.2 x64 | dsu, hashing | O(q·α(q)) expected per test | AC | 0.015 s | 632 KB | 11277428 |
| [1003_dsu_hashing.go](1003_dsu_hashing.go) | Go 1.14 x64 | dsu, hashing | O(q·α(q)) expected per test | AC | 0.046 s | 3420 KB | 11277429 |
| [1003_dsu_hashing.java](1003_dsu_hashing.java) | Java 1.8 | dsu, hashing | O(q·α(q)) expected per test | AC | 0.109 s | 4788 KB | 11277431 |
| [1003_dsu_hashing.py](1003_dsu_hashing.py) | Python 3.12 x64 | dsu, hashing | O(q log q) expected per test | AC | 0.109 s | 1980 KB | 11345913 |
| [1003_dsu_hashing.rs](1003_dsu_hashing.rs) | Rust 1.75 x64 | dsu, hashing | O(q·α(q)) expected per test | AC | 0.015 s | 496 KB | 11345914 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1003_dsu_sorting_optimized.cpp](1003_dsu_sorting_optimized.cpp) | G++ 13.2 x64 | dsu, sorting | O(q log q) per test | AC | 0.015 s | 184 KB | 11331144 |
| [1003_dsu_hashing_optimized.py](1003_dsu_hashing_optimized.py) | Python 3.12 x64 | dsu, hashing | O(q·α(q)) expected per test | AC | 0.078 s | 1072 KB | 11345896 |
