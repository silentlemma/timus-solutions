# 1033. El área visible de las paredes de un laberinto

[Timus 1033](https://acm.timus.ru/problem.aspx?space=1&num=1033) · dificultad 237 · bfs, bitmask, dfs, graphs

Problema original de Vladimir Pinaev, del III Campeonato Universitario por Equipos de Programación de los Urales, 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un laberinto es una cuadrícula `N × N` (`3 ≤ N ≤ 33`) de celdas de 3 × 3
metros: `.` es vacía y `#` es un bloque macizo. El laberinto está rodeado
por un muro exterior, salvo en las celdas superior izquierda e inferior
derecha, que son las dos entradas (siempre vacías). Las paredes miden 3
metros de alto. Un visitante camina entre celdas vacías que comparten un
lado; los bloques que se tocan por una esquina no dejan hueco. Halla el área
total de las superficies de pared que un visitante puede ver desde las
partes del laberinto alcanzables desde las entradas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas de `N` caracteres `.` y `#`.

## Salida

El área de pared visible en metros cuadrados.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
....
.##.
.#..
....
```

Salida:

```
180
```

### Ejemplo 2

Entrada:

```
3
...
...
...
```

Salida:

```
72
```

## Solución

Una cara visible es un lado de una casilla vacía alcanzable desde una
entrada que mira a un bloque o al borde exterior. Se recorre por cuatro
vecinos desde ambas entradas, marcando al insertar para no duplicar una
componente compartida. Se cuenta cada lado hacia `#` o fuera del tablero;
no se cuentan lados hacia otra casilla vacía.

Así se enumeran exactamente las caras visibles: cada una tiene una única
casilla vacía incidente y esta debe ser alcanzable. Distintas caras de un
mismo bloque cuentan por separado; las salas cerradas quedan excluidas.
Se restan los cuatro lados exteriores de las dos esquinas de entrada,
que son aberturas, y se multiplica por 9: anchura 3 m y altura 3 m.

Las bases C++, Go, Java y Rust usan cola de casillas; Python usa pila.
El orden no cambia el conjunto ni la cuenta. Cada casilla vacía se inserta a lo sumo una vez y tiene cuatro vecinos: `O(N²)` tiempo y espacio. Solo los lados
compartidos permiten pasar; el contacto diagonal no. Las entradas pueden
estar desconectadas.

## Soluciones optimizadas

Los C++/Java/Python de máscaras agrupan operaciones horizontales en palabras de anchura acotada; el Python previo conserva todos los tokens y sigue usando almacenamiento cuadrático. Se preservan los BFS/DFS por casilla para enseñar.

Rust inunda máscaras sin asignaciones dinámicas. Marca ambas entradas, cierra horizontalmente la fila cambiada dentro de casillas abiertas y propaga bits nuevos a filas vecinas. Un bitmap evita duplicar filas; cola circular fija y contador explícito permiten las N filas simultáneamente. Cada planificación y expansión horizontal se carga a una casilla nueva: `O(N²)` operaciones de palabra. N≤33 cabe en 64 bits. Contar las cuatro direcciones de pared con popcount, incluir el borde externo y restar cuatro caras de entrada antes de multiplicar por nueve. La unión de componentes se cuenta una vez. Solo retiene máscaras, índices y 128 bytes de entrada. POSIX read/write manejan buffers acotados directamente sin stdio ni formateador; el decimal se convierte en un array fijo. Lecturas, desplazamientos e índices respetan la cota.

C++, Java y Python mantienen máscaras de celdas abiertas, descubiertas y pendientes por fila. Un bit de actividad programa la fila. Los bits pendientes se desplazan a ambos lados y se copian verticalmente. Se conservan solo celdas abiertas sin descubrir, se marcan enseguida y se añaden a la frontera destino. Cada evento consume al menos una celda nueva, luego hay a lo sumo N² eventos. Rust completa la expansión horizontal antes de propagar a las filas vecinas.

## Notas por lenguaje

La versión C++ de máscaras reserva tres arreglos de `MAX_SIDE = 33`
palabras de 64 bits y una fila de `MAX_SIDE + 1` caracteres: espacio
`O(MAX_SIDE)`. Java guarda tres arreglos de `N` palabras y un bloque fijo
de 4096 bytes: `O(N)` palabras más búfer fijo. Cada fila cabe en una palabra
de 64 bits porque `N ≤ 33`. El tiempo sigue siendo `O(N²)`; Python conserva
la entrada completa y por ello su espacio total sigue siendo `O(N²)`.

Las máscaras ahorran memoria en C++, Java y Rust. Java también tarda menos. En la tabla Python es más rápido pero usa más memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1033_bfs.cpp](1033_bfs.cpp) | G++ 13.2 x64 | bfs | O(N^2) time and total space | AC | 0.001 s | 416 KB | 11278438 |
| [1033_bfs.go](1033_bfs.go) | Go 1.14 x64 | bfs | O(N^2) time and total space | AC | 0.015 s | 1124 KB | 11278439 |
| [1033_bfs.java](1033_bfs.java) | Java 1.8 | bfs | O(N^2) time and total space | AC | 0.125 s | 1644 KB | 11278443 |
| [1033_dfs.py](1033_dfs.py) | Python 3.12 x64 | dfs | O(N^2) time and total space | AC | 0.078 s | 452 KB | 11278441 |
| [1033_bfs.rs](1033_bfs.rs) | Rust 1.75 x64 | bfs | O(N^2) time and total space | AC | 0.015 s | 228 KB | 11278445 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1033_graphs_bitmask_optimized.cpp](1033_graphs_bitmask_optimized.cpp) | G++ 13.2 x64 | graphs, bitmask | O(N^2) time; O(MAX_SIDE) storage, MAX_SIDE=33 | AC | 0.015 s | 116 KB | 11341974 |
| [1033_graphs_bitmask_optimized.java](1033_graphs_bitmask_optimized.java) | Java 1.8 | graphs, bitmask | O(N^2) time; O(N) masks + fixed input buffer | AC | 0.078 s | 376 KB | 11308630 |
| [1033_graphs_bitmask_optimized.py](1033_graphs_bitmask_optimized.py) | Python 3.12 x64 | graphs, bitmask | O(N^2) time and total space | AC | 0.046 s | 576 KB | 11308634 |
| [1033_graphs_bitmask_optimized.rs](1033_graphs_bitmask_optimized.rs) | Rust 1.75 x64 | graphs, bitmask | O(N^2) time; O(N) masks/buffer | AC | 0.015 s | 140 KB | 11309560 |
