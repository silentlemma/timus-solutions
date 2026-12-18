# 1250. Islas dentro del mar sagrado

[Timus 1250](https://acm.timus.ru/problem.aspx?space=1&num=1250) · dificultad 724 · graphs

Problema original de Stanislav Skorb (preparado por Ivan Dashkevich), del Concurso Abierto por Equipos de la Universidad Estatal de los Urales, 15 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un mapa de W × H (W, H ≤ 500) muestra mar `.` y tierra `#`. Las casillas
de mar forman un mismo mar si se tocan por un lado o una esquina; las de
tierra forman una misma isla si se tocan solo por un lado. El mar que
contiene la casilla (X, Y), contada desde la esquina superior izquierda,
es sagrado, y toda la tierra dentro de él también lo es, incluidas las
islas de los mares que hay dentro de sus islas, y así sucesivamente. Hay
que contar las islas sagradas que no tocan el borde del mapa.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros `1 ≤ W,H ≤ 500`, `1 ≤ X ≤ W`, `1 ≤ Y ≤ H`, separados por uno o más espacios. Coordenadas desde 1 en la esquina superior izquierda: X columna, Y fila del mar elegido. Siguen H filas de exactamente W símbolos: `.` mar, `#` tierra.

## Salida

El número de esas islas.

## Evaluación

`tests/tests.json` usa `tokens` exactos: un token decimal del número de islas. Blancos/saltos alrededor se ignoran; tokens extra u otra escritura numeral fallan. Mar usa 8 vecinos, islas 4; tierra que toca el borde se excluye. Los ejemplos propios eligen mar exterior y lago interior del mismo mapa.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 7 1 1
.......
.#####.
.#...#.
.#.#.#.
.#...#.
.#####.
.......
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
7 7 3 3
.......
.#####.
.#...#.
.#.#.#.
.#...#.
.#####.
.......
```

Salida:

```
1
```

## Solución

Se rodea el mapa con un anillo de casillas exteriores. Un mar unido por
esquinas no se puede atravesar con un camino que solo pasa por lados:
donde parece estrecho, dos de sus casillas se tocan por una esquina y
cierran el hueco. Así que la tierra dentro del mar sagrado es justo la
que no alcanza una inundación por lados desde el anillo exterior que
evita el mar sagrado.

El programa halla el mar sagrado con una inundación en las ocho
direcciones desde (X, Y), inunda desde el anillo exterior todas las
casillas que no están en él y cuenta las islas entre las casillas no
alcanzadas, con una inundación por lados por isla. Una isla que toca el
borde siempre se alcanza desde el anillo, así que nunca cuenta. Cada
inundación usa una pila explícita para evitar una recursión profunda en
mapas grandes. `O(W·H)`.

Detalles a tener en cuenta:

- el ejemplo exterior cuenta el anillo y una isla interior; elegir su lago cuenta solo la isla central;
- contacto solo por esquina no une islas (prueba 08);
- se admiten varios espacios de cabecera y luego se consumen W·H símbolos de mapa, no separadores sobrantes.

P son celdas con marco Θ(W·H), I bytes de entrada. Todas guardan O(P) mapa/estado y pila de hasta O(P) índices; estado de un byte no significa memoria total de un byte por celda. C++/Java/Rust sencillos también guardan celdas alcanzadas; Go separa land/sacred/outside/seen y Python varias bytearray y listas de enteros. Python/Rust sencillos/rápidos y Go rápido retienen entrada completa, O(I+P). C++/Go/Java sencillos y Java rápido leen con búfer acotado, O(P). Pilas nativas rápidas usan 32 bits; Python enteros empaquetados en objetos. Marcar antes de apilar limita cada fase a una visita por celda: O(I+P), o O(W·H) con texto compacto.

Los recuentos se compararon con una segunda solución que construye el
árbol de mares e islas, en 1500 mapas pequeños aleatorios.

## Notas por lenguaje

- Python inunda con arreglos de bytes de casillas «aún libres», que la
  inundación va borrando.

La caché exacta admite C++, Java sencillo, Python rápido y ambos Rust según [criterios compartidos](../../RATING_CRITERIA.md). Python sencillo sigue docente, Java rápido falla objetivo numérico. Go no tiene rivales ni tras ampliar compiladores: la marca antigua es clasificación desconocida, no fallo probado. Sin inventar puestos con muestra vacía ni nueva aprobación.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1250_graphs_optimized.go` se ha revalidado individualmente frente a `1250_graphs.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Las inundaciones comparten un byte de estado por casilla. Un borde protector impide salir del mapa, por lo que cada vecina se obtiene con un desplazamiento fijo sin comprobar los límites de fila y columna en cada paso.

Go 1.14 x64, envío 11318425. Tiempo 0,046 → 0,031 s, memoria 6644 → 4280 KB.

Rust 1.75 x64, envío 11318428. Tiempo 0,046 → 0,015 s, memoria 4948 → 1684 KB.

Python 3.12 x64, envío 11318431. Tiempo 0,468 → 0,328 s, memoria 14592 → 6444 KB.

Java 1.8, envío 11318433. Tiempo 0,093 → 0,125 s, memoria 3184 → 1620 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321900 · Go 1.14 x64 №11322182 · Java 1.8 №11322183 · Python 3.12 x64 №11322184 · Rust 1.75 x64 №11322185.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1250_graphs.cpp](1250_graphs.cpp) | G++ 13.2 x64 | graphs | O(W·H) | AC | 0.015 s | 2408 KB | 11321900 |
| [1250_graphs.go](1250_graphs.go) | Go 1.14 x64 | graphs | O(W·H) | AC | 0.046 s | 6644 KB | 11322182 |
| [1250_graphs.java](1250_graphs.java) | Java 1.8 | graphs | O(W·H) | AC | 0.093 s | 3184 KB | 11322183 |
| [1250_graphs.py](1250_graphs.py) | Python 3.12 x64 | graphs | O(W·H) | AC | 0.468 s | 14592 KB | 11322184 |
| [1250_graphs.rs](1250_graphs.rs) | Rust 1.75 x64 | graphs | O(W·H) | AC | 0.046 s | 4948 KB | 11322185 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1250_graphs_optimized.go](1250_graphs_optimized.go) \* | Go 1.14 x64 | graphs | O(W·H) | AC | 0.031 s | 4280 KB | 11318425 |
| [1250_graphs_optimized.rs](1250_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(W·H) | AC | 0.015 s | 1684 KB | 11318428 |
| [1250_graphs_optimized.py](1250_graphs_optimized.py) | Python 3.12 x64 | graphs | O(W·H) | AC | 0.328 s | 6444 KB | 11318431 |
| [1250_graphs_optimized.java](1250_graphs_optimized.java) \* | Java 1.8 | graphs | O(W·H) | AC | 0.125 s | 1620 KB | 11318433 |

\* Las versiones marcadas aún pueden mejorar su clasificación.
