# 1129. Pintar puertas verdes por un lado y naranjas por el otro para que cada sala quede equilibrada

[Timus 1129](https://acm.timus.ru/problem.aspx?space=1&num=1129) · dificultad 378 · graphs

Problema original de Magaz Asanov, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un edificio tiene `N ≤ 100` salas unidas por puertas; dos salas pueden
compartir varias puertas. Cada puerta se pinta de verde por un lado y de
naranja por el otro. Pinta las puertas de modo que en cada sala el número
de caras verdes y naranjas difiera como mucho en uno. Imprime
`Impossible` si no se puede.

Límite de tiempo: 0,25 segundos. Límite de memoria: 64 MB.

**Limitación de memoria aceptada.** El enunciado limita el número de habitaciones, pero no establece un límite explícito de puertas ni de multiplicidad de puertas paralelas. Varias implementaciones conservadas almacenan datos proporcionales al número de puertas o a la longitud de una fila, por lo que multiplicidades enormes pueden superar 64 MB. Por ejemplo, dos habitaciones unidas por cinco millones de puertas requieren 80 millones de bytes solo para diez millones de elementos de 64 bits, sin sobrecostes. El archivo conserva expresamente estas versiones con esta limitación, sin inventar una cota oficial de puertas ni garantizar memoria para todo el dominio ilimitado. La matriz de multiplicidades del C++ optimizado evita almacenar datos por puerta; las otras versiones no heredan esa propiedad.

Algunas implementaciones también usan contadores o índices de puertas de 32 bits con signo. Las multiplicidades enormes que exceden esa representación, por ejemplo un grado superior a 2 147 483 647, no están admitidas y pueden causar fallos de conversión, estrechamiento o conteo antes de reservar memoria. También se acepta expresamente este límite de implementación, sin atribuirlo al enunciado original.

## Entrada

La primera línea contiene el entero N (N ≤ 100). Las salas se numeran de 1 a N. Para cada k=1..N, la línea k+1 describe la sala k: un número entero de puertas seguido de esa cantidad de números de salas vecinas, en orden no decreciente.

## Salida

Si no existe un coloreado válido, imprimir `Impossible`. En otro caso, imprimir N líneas por número de sala: la línea k da los colores de las puertas de la sala k en su orden de entrada, `G` para verde e `Y` para naranja. Una sala sin puertas conserva una línea vacía.

## Evaluación

Se acepta cualquier coloreado válido. El comprobador verifica que cada
sala recibe un color por cada puerta listada, que cada sala está
equilibrada con diferencia de como mucho uno y que, para cada par de
salas, las puertas entre ellas son verdes exactamente por un lado. Las
puertas entre las mismas dos salas son indistinguibles, así que cuenta las
marcas verdes por par en vez de emparejar puertas sueltas.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3 2 2 4
3 1 1 3
2 2 4
2 1 3
```

Salida:

```
G Y Y
Y G G
Y G
G Y
```

## Solución

Las salas son vértices y las puertas, aristas. El código sustituye cada
par de puertas paralelas por un bucle en cada sala. Pintar una puerta de verde
en la sala `u` y de naranja en la sala `v` es lo mismo que orientar la
arista de `u` a `v`, así que se pide una orientación en la que cada
vértice tenga grados de salida y de entrada que difieran como mucho en
uno. Esa orientación siempre existe. Se añade un vértice ficticio unido
por una arista extra a cada vértice de grado impar; de esos hay un número
par, así que ahora todos los grados son pares. Cada parte conexa tiene
entonces un circuito euleriano, y al recorrerlo se sale de cada vértice
tantas veces como se entra. Se orienta cada arista en el sentido del
recorrido y se quitan las aristas extra: un vértice pierde como mucho una
arista, así que sus dos cuentas difieren como mucho en uno. Para `D` puertas,
`O(N + D)` esperado con mapas hash, `O(N + D log D)` con el mapa ordenado de C++.

Las cinco bases y Rust optimizado emparejan menciones consecutivas
por pareja no ordenada al recorrer filas, no las k-ésimas menciones
en salas opuestas. Con multiplicidad m entre salas distintas se crean
floor(m/2) bucles en cada una y una arista entre ellas si m es impar.
Cada bucle pinta dos posiciones G/Y y queda equilibrado; la arista
resuelve el resto impar. Se conserva el número de posiciones por sala;
hay exactamente m verdes entre las 2m posiciones de la pareja, como
exige el checker. Puertas paralelas carecen de identidad individual,
por lo que este emparejamiento artificial basta. Las menciones de
autopuertas se emparejan en la misma fila. Java optimizado sí empareja
las mitades opuestas; C++/Python optimizados cancelan multiplicidades
pares y orientan solo el grafo residual.

Detalles a tener en cuenta:

- `Impossible` nunca es la respuesta;
- una puerta aparece en las filas de sus dos salas; las menciones de cada
  par de salas se emparejan consecutivamente en orden de lectura. Las
  puertas entre las mismas salas son intercambiables;
- el circuito se recorre con una pila explícita y un puntero a la
  siguiente arista sin usar de cada vértice, así que cada arista se mira un
  número constante de veces;
- una sala sin puertas imprime una línea vacía.

Las respuestas se comprobaron con el comprobador en todas las pruebas y en
edificios aleatorios con muchas puertas repetidas entre las mismas salas.

## Soluciones optimizadas

C++ y Python cuentan multiplicidades, cancelan parejas de puertas paralelas con orientaciones opuestas y orientan el grafo residual mediante recorridos eulerianos tras añadir aristas ficticias para los grados impares. C++ recorre una matriz de adyacencia con cursores monótonos. Python agrupa vecinos ordenados con groupby y recorre bitsets enteros residuales; expandir colores conserva el orden y equilibra las puertas de una habitación a sí misma. Java ordena claves empaquetadas de pareja no ordenada y posición original, empareja menciones y usa arrays primitivos para parejas, recorrido y colores. Su cota es O(N+D+S(D)), con S(D) el coste de ordenar primitivas en Java 8, incluido el peor caso cuadrático conservador. El nuevo Rust conserva el recorrido explícito y sustituye las colas hash por una tabla densa N por N. Cada pareja tiene como máximo una mención pendiente, así que basta un índice de arista. Emparejar cuesta O(N²+D); recorrido y salida O(N+D). El envío Rust actual empata con la base en tiempo mostrado y usa menos memoria. Cada par de mediciones pertenece a su propio código exacto aceptado.

El punto de entrada C llama directamente al solucionador y vacía explícitamente la salida Rust antes de volver.

## Notas por lenguaje

Se conservan todas las bases legibles. Go básico cubre su familia sin copia adicional. Las fuentes C++, Python y Java separadas reducen almacenamiento o costes de entrada y salida. Rust usa ahora almacenamiento denso de parejas, no solo otro lector genérico. Las cuatro traducciones contienen las mismas mediciones emparejadas ligadas al código en las tablas. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluidas muestras pequeñas del mismo compilador, tick y excepción de memoria estrictamente por debajo de 1024 KB. El checker exige una fila por habitación, también las vacías, y colores opuestos en las dos menciones de una puerta de la habitación a sí misma. Sus regresiones comprueban estas reglas con salidas válidas e inválidas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1129_graphs.cpp](1129_graphs.cpp) | G++ 13.2 x64 | graphs | O(N + D log D) | AC | 0.015 s | 2080 KB | 11331143 |
| [1129_graphs.go](1129_graphs.go) | Go 1.14 x64 | graphs | O(N + D) expected | AC | 0.031 s | 2416 KB | 11331023 |
| [1129_graphs.java](1129_graphs.java) | Java 1.8 | graphs | O(N + D) expected | AC | 0.171 s | 3884 KB | 11331050 |
| [1129_graphs.py](1129_graphs.py) | Python 3.12 x64 | graphs | O(N + D) expected | AC | 0.078 s | 2596 KB | 11331073 |
| [1129_graphs.rs](1129_graphs.rs) | Rust 1.75 x64 | graphs | O(N + D) expected | AC | 0.015 s | 1148 KB | 11331116 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1129_graphs_optimized.cpp](1129_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N² + D) | AC | 0.015 s | 160 KB | 11310449 |
| [1129_graphs_optimized.py](1129_graphs_optimized.py) | Python 3.12 x64 | graphs | O(D+N² ceil(N/w)) time; O(N²+max row degree) space | AC | 0.078 s | 820 KB | 11345798 |
| [1129_graphs_optimized.java](1129_graphs_optimized.java) | Java 1.8 | graphs | O(N+D+S(D)) | AC | 0.109 s | 832 KB | 11325013 |
| [1129_graphs_matrix_optimized.rs](1129_graphs_matrix_optimized.rs) | Rust 1.75 x64 | graphs, matrix | O(N² + D) time; O(N² + D) space | AC | 0.015 s | 604 KB | 11345768 |
