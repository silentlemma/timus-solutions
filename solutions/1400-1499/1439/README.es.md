# 1439. Batalla con Quien-Tú-Sabes

[Timus 1439](https://acm.timus.ru/problem.aspx?space=1&num=1439) · dificultad 428 · binary_search

Problema original de Alexander Klepinin y Stanislav Vasiliev, del Décimo Campeonato Universitario de Programación por Equipos de los Urales, 24–25 de marzo de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las salas del Ministerio de Magia están numeradas 1, 2, …, N
(1 ≤ N ≤ 10⁹), y la numeración nunca tiene huecos: cuando se destruye
una sala, todas las de número mayor bajan un número. Hay 1 ≤ M ≤ 10⁵ sucesos
en orden, cada uno «D x» (se destruye la sala que ahora tiene el número
x) o «L x» (Harry mira la puerta que ahora muestra el número x). Se
destruyen como mucho 10⁴ salas. Para cada suceso «L» hay que imprimir
el número que esa sala tenía al principio de todo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y M, y luego los M sucesos.

## Salida

Los números originales, uno por línea.

## Evaluación

Las pruebas comparan todo el texto ignorando solo blancos finales. Emita un número original por evento L, en orden; D no emite números. Blancos iniciales, estructura interna de líneas y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
20 7
L 5
D 5
L 4
L 5
D 5
L 4
L 5
```

Salida:

```
5
4
6
4
7
```

## Solución

Se guardan los números originales de las salas destruidas en un arreglo
ordenado g. La sala que ahora tiene el número x tiene el número original
x + k, donde k cuenta las salas destruidas por debajo de ella.
Recorriendo el arreglo hacia arriba, la sala g[j] queda por debajo justo
cuando g[j] ≤ x + j, es decir, g[j] − j ≤ x; y g[j] − j nunca decrece
porque los números de g son distintos, así que las salas de abajo forman
un prefijo y su longitud k sale de una búsqueda binaria.

Para «L» se imprime x + k. Para «D» el nuevo número original x + k
encaja justo en la posición k del arreglo: todo lo anterior es menor y
todo lo posterior mayor, así que insertarlo mantiene el orden.
`O(M log D + D²)` con D salas destruidas, donde cada inserción desplaza
como mucho 10⁴ números.

Detalles a tener en cuenta:

- el mismo número de puerta destruido una y otra vez oculta cada vez una
  sala nueva (pruebas 03, 07, gen3);
- los números llegan a mil millones, más de lo que permite un arreglo
  por sala (pruebas 05, gen1).

## Soluciones optimizadas

La aprobación cualitativa anterior de `1439_binary_search_optimized.go` se ha revalidado individualmente frente a `1439_binary_search_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

La revisión C++ conserva la búsqueda binaria en el vector ordenado de etiquetas destruidas y los desplazamientos al insertar. Búferes fijos de 16 KB sustituyen las llamadas formateadas. Se mantiene O(M log D + D²) de tiempo y O(D) de memoria; no es un árbol de estadísticas de orden.

Accepted del fuente exacto (G++ 13.2 x64, #11326643: 0.031 s / 188 KB); base didáctica `1439_binary_search.cpp`: 0.156 s / 424 KB. La medición optimizada anterior era 0.156 s / 216 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 1/80 y de memoria 1/80; por debajo de 1 MiB la regla evalúa solo el puesto de tiempo.

Estas versiones conservan el arreglo ordenado de habitaciones destruidas y la búsqueda binaria del prefijo; las inserciones siguen desplazando datos, así que el tiempo permanece O(M log D + D²). Mejoran el almacenamiento y la E/S. C++ usa etiquetas de 32 bits, suficientes para N ≤ 10⁹, y reserva las 10000 eliminaciones máximas. Go y Rust usan búferes acotados; Rust también usa 32 bits y entrada del C runtime. Python descarta cada línea tras procesarla y acumula bytes de salida en vez de todos los tokens de entrada y enteros de salida. Requiere O(D + bytes de salida); C++, Go y Rust optimizados, O(D) más búferes fijos. Java optimizado reserva long[M], por lo que usa espacio auxiliar O(M), aunque D sea pequeño. Las versiones sencillas anteriores se conservan.

El envío aceptado en Python 3.12 x64 tarda 0.437 s frente a 0.421 s de la base y usa 2 376 KB frente a 21004 KB.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.031 s de la base y usa 96 KB frente a 4664 KB.

Afirmación histórica de admisión bajo una muestra anterior: Las implementaciones base aceptadas [1439_binary_search.java](1439_binary_search.java) también cubren el conjunto rápido: en la instantánea de comparación guardada ya cumplen la regla de inclusión por estar en el 15% superior o en los diez primeros puestos, tanto en tiempo como en memoria. Se reutilizan los mismos fuentes sin copias idénticas. Un asterisco señala una versión que todavía no alcanza el objetivo de clasificación de su lenguaje.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1439_binary_search_optimized.java`. La versión sencilla usa BufferedReader y StringTokenizer, no Scanner. La optimizada sustituye el análisis de líneas/tokens por bytes de GoalInput y la acumulación StringBuilder por el búfer fijo GoalOutput. Ambas reservan long[M] para etiquetas destruidas; espacio auxiliar optimizado O(M) más búferes fijos, mientras la sencilla retiene además caracteres de salida. No cambian la búsqueda en arreglo ordenado ni los desplazamientos al insertar; se conserva el fuente sencillo.

Accepted #11328637 (Java 1.8): **0.14 s / 5792 KB**. Comparación archivada: `1439_binary_search.java` (Java 1.8) — 0.171 s / 10132 KB (#11286253).

## Notas por lenguaje

Todos usan el mismo invariante de etiquetas originales borradas y ordenadas, no un árbol con inserción logarítmica. Los C++/Go/Rust optimizados guardan O(D) etiquetas más búferes acotados. Las etiquetas compactas C++/Rust caben en32bits con N≤10^9. Ambos Java reservan long[M], O(M), y el sencillo retiene además su constructor de salida. Python docente guarda colecciones de entrada/salida O(I + salida) bytes/objetos; el optimizado procesa líneas y retiene bytes de salida. Se conserva O(M log D + D²) trabajo.

La cobertura numérica actual usa C++/Java optimizados y Python/Rust ya admisibles. El anterior párrafo de admisión del Java básico es histórico. Go sin rivales tiene aprobación cualitativa privada ligada al optimizado sin cambios frente al C++ optimizado sin cambios, sin inferir puesto numérico. La marca Go existente refleja comparación numérica pendiente. Se conservan docentes y pares de Accepted exactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1439_binary_search.cpp](1439_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(M log D + D^2) | AC | 0.156 s | 424 KB | 11286248 |
| [1439_binary_search.go](1439_binary_search.go) | Go 1.14 x64 | binary_search | O(M log D + D^2) | AC | 0.171 s | 5708 KB | 11286251 |
| [1439_binary_search.java](1439_binary_search.java) | Java 1.8 | binary_search | O(M log D + D^2) | AC | 0.171 s | 10132 KB | 11286253 |
| [1439_binary_search.py](1439_binary_search.py) | Python 3.12 x64 | binary_search | O(M log D + D^2) | AC | 0.421 s | 21004 KB | 11286252 |
| [1439_binary_search.rs](1439_binary_search.rs) | Rust 1.75 x64 | binary_search | O(M log D + D^2) | AC | 0.031 s | 4664 KB | 11286256 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1439_binary_search_optimized.cpp](1439_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O(M log D + D²) | AC | 0.031 s | 188 KB | 11326643 |
| [1439_binary_search_optimized.go](1439_binary_search_optimized.go) \* | Go 1.14 x64 | binary_search | O(M log D + D²) | AC | 0.031 s | 404 KB | 11314850 |
| [1439_binary_search_optimized.py](1439_binary_search_optimized.py) | Python 3.12 x64 | binary_search | O(M log D + D²) | AC | 0.437 s | 2376 KB | 11314854 |
| [1439_binary_search_optimized.rs](1439_binary_search_optimized.rs) | Rust 1.75 x64 | binary_search | O(M log D + D²) | AC | 0.046 s | 96 KB | 11314853 |
| [1439_binary_search_optimized.java](1439_binary_search_optimized.java) | Java 1.8 | binary_search | O(M log D + D^2) | AC | 0.14 s | 5792 KB | 11328637 |

\* Accepted; Go optimizado no tiene rivales elegibles, por lo que la clasificación numérica es desconocida. Bytes de candidato/referencia intactos, sin renovar aprobación ni editar el registro privado.
