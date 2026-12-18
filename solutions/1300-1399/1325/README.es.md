# 1325. Barro

[Timus 1325](https://acm.timus.ru/problem.aspx?space=1&num=1325) · dificultad 533 · bfs

Problema original con idea de Stanislav Vasiliev, preparado por Stanislav Vasiliev y Pavel Egorov, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un piso es una cuadrícula de N × M (1 ≤ N, M ≤ 500) con celdas limpias (1),
sucias (2) y paredes (0). Desde una celda se puede pasar a cualquiera
de las ocho celdas que comparten un vértice con ella, y cada paso entre
una celda limpia y una sucia obliga a cambiarse de calzado. Hay que
hallar un camino del ordenador a la nevera con el menor número de
cambios y, entre esos, con el menor número de celdas. Se imprime su
longitud en celdas, contando ambos extremos, y el número de cambios, o
0 0 si no se puede llegar a la nevera.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Enteros N y M, 1 ≤ N,M ≤ 500; fila/columna del ordenador y de la
nevera, luego N filas de exactamente M cifras 0,1,2. Las filas van
de 1 a N, columnas de 1 a M, con (1,1) arriba a la izquierda. Ambos
extremos son celdas no nulas garantizadas.

## Salida

La longitud del camino en celdas y el número de cambios.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): dos enteros,
primero celdas y luego cambios; el espacio alrededor no influye. Primero
se minimizan cambios y después celdas contando ambos extremos. El mismo
extremo da 1 0 y la inaccesibilidad 0 0.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 4
1 1
4 4
1122
1022
1102
1112
```

Salida:

```
5 1
```

### Ejemplo 2

Entrada:

```
3 3
1 1
3 3
100
000
002
```

Salida:

```
0 0
```

## Solución

El coste de un camino es el par (cambios, pasos), comparado primero por
los cambios. Cada cambio alterna entre limpio y sucio, así que todas
las celdas alcanzadas por primera vez tras exactamente c cambios son
del mismo tipo: el del inicio si c es par y el otro si c es impar. Eso
divide la búsqueda en capas c = 0, 1, 2, ….

Dentro de la capa c, una búsqueda en anchura normal por las celdas de
ese tipo da el menor número de pasos. Sus celdas de partida, las
semillas, son las celdas de ese tipo vecinas de la capa c − 1, cada una
con el número de pasos con que se tocó por primera vez. La capa c − 1
se trató en orden de pasos, así que las semillas ya llegan ordenadas.
La búsqueda avanza nivel a nivel: en cada número de pasos primero
recoge las semillas de ese número aún no alcanzadas y luego expande las
celdas del nivel. Una celda del otro tipo que se toca pasa a ser
semilla de la capa c + 1 solo la primera vez en esta capa, que es
también su menor número de pasos. La primera capa que llega a la nevera
da la respuesta. Cada celda se fija una vez y mira ocho vecinas,
`O(N · M)`.

Detalles a tener en cuenta:

- también se puede ir en diagonal (prueba 05);
- menos cambios ganan a un camino más corto: un rodeo limpio de 9
  celdas es mejor que un camino recto de 7 con dos cambios (prueba 06);
- el ordenador y la nevera pueden estar en la misma celda: 1 0
  (prueba 03);
- sin la regla de una vez por capa, una celda puede entrar como semilla
  hasta ocho veces, lo que en un piso de 500 × 500 gasta demasiada
  memoria.

Un oráculo independiente de camino mínimo escalar pesa un cambio
como V+1 y un paso como 1, representando el orden de objetivos. Se
contrasta con todos los caminos simples en rejillas pequeñas legales.
El main Python real también se ejecuta sobre 500 pisos pequeños con
semilla fija. Los casos completos guardan certificados de ruta/cota;
el Python archivado se prueba con su entorno Accepted de PyPy.

Con V=N·M y dimensiones positivas, el borde da `(N+2)(M+2)=O(V)`.
Las versiones por capas guardan rejilla, steps, marcas seeded, dos
fronteras y dos lotes de semillas: espacio vivo `O(V)`. Cada celda
finalizada mira ocho vecinos, así que las semillas pendientes también
totalizan `O(V)`. C++/Go leen filas con búfer: pico `O(V+B)`. Java
acumula texto, Python lee/split y Rust retiene String/vistas de filas;
I bytes añaden espacio `O(I+V+B)`. El C++ Dijkstra didáctico usa
`O(V+B)`, con inserciones exitosas en heap acotadas por O(V) aristas.
La lectura añade `O(I)` tiempo; la respuesta tiene tamaño acotado.

La versión didáctica en C++ aplica Dijkstra a pares (cambios, pasos). Moverse sobre el mismo tipo de suelo suma (0,1) y cambiarlo suma (1,1). Sumar el mismo par conserva el orden lexicográfico y todo movimiento aumenta el coste. La primera entrada vigente del destino da el par óptimo. Se suma uno a los pasos para contar la casilla inicial. Un marco de paredes permite los mismos ocho desplazamientos en cada casilla. Con V=N·M hay O(V) aristas, tiempo O(V log V) y espacio O(V).

## Soluciones optimizadas

La aprobación cualitativa anterior de `1325_graphs_bfs.go` se ha revalidado individualmente frente a `1325_bfs.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go separa los objetivos en dos pasadas. Primero, BFS 0–1 calcula los cambios mínimos, con coste 0 para el mismo suelo y 1 al cambiar. Al procesar la distancia d, una celda nueva recibe d o d + 1. Su etiqueta puede bajar una vez, de d + 1 a d, antes de quedar fijada. Basta una cola doble circular con 2NM + 1 índices uint32. Luego BFS unitario solo sigue changes[v]=changes[u]+edgeCost: costes telescopan al mínimo final. Todo prefijo de una ruta de cambios mínimos también es óptimo, pues reemplazarlo mejoraría la ruta. La segunda pasada minimiza longitud entre esas rutas. Reutilizar deque como FIFO, una etiqueta uint32 por celda y bit visitado en rejilla byte elimina semillas dinámicas y arreglo de pasos. Marco de paredes, ocho vecinos incluyendo paso diagonal entre esquinas. Contar inicio: mismo punto 1 0, imposible0 0. Tiempo/espacio O(NM). Se conservan bases; las otras familias reutilizan las admitidas.

La comparación guardada admite C++ por capas (tiempo 1/67, memoria
4/67), C++ Dijkstra (6/67 ambas) y Java (1/13 ambas) por top-10 normal.
Python usa su Accepted real PyPy 3.10 `0.250 s / 16492 KB`, un rival
de la misma versión y límites `0.48415 s / 26537.40 KB`. Rust
`0.046 s / 7628 KB` también usa un rival exacto y límites
`0.23345 s / 29720.60 KB`. Estos criterios de grupo pequeño sustituyen
las reglas de puesto y exigen ambas métricas. Las bases ya cubren esos
lenguajes sin duplicar fuentes. Véanse los [criterios](../../RATING_CRITERIA.md).

## Notas por lenguaje

Go nuevo usa búferes tipados compactos y E/S numérica; Go anterior conserva capas lexicográficas. Otros puertos y envíos no cambian. Python mantiene el PyPy3.10 realmente aceptado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1325_bfs.cpp](1325_bfs.cpp) | G++ 13.2 x64 | bfs | O(N·M) | AC | 0.031 s | 3860 KB | 11284971 |
| [1325_bfs.go](1325_bfs.go) | Go 1.14 x64 | bfs | O(N·M) | AC | 0.078 s | 17476 KB | 11284972 |
| [1325_bfs.java](1325_bfs.java) | Java 1.8 | bfs | O(N·M) | AC | 0.156 s | 9092 KB | 11284974 |
| [1325_bfs.py](1325_bfs.py) | PyPy 3.10 x64 | bfs | O(N·M) | AC | 0.250 s | 16492 KB | 11284973 |
| [1325_bfs.rs](1325_bfs.rs) | Rust 1.75 x64 | bfs | O(N·M) | AC | 0.046 s | 7628 KB | 11284975 |
| [1325_dijkstra.cpp](1325_dijkstra.cpp) | G++ 13.2 x64 | dijkstra | O(N·M log(N·M)) | AC | 0.046 s | 4500 KB | 11315868 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1325_graphs_bfs.go](1325_graphs_bfs.go) \* | Go 1.14 x64 | graphs, bfs | O(N·M) | AC | 0.031 s | 3572 KB | 11315686 |

\* Go no tiene rivales elegibles en la tabla completa guardada: su puesto numérico es desconocido, no un fallo medido. La revisión algorítmica asistida por modelo previa estaba vinculada al enunciado antiguo; aclarar límites y Checking invalida el vínculo hasta renovarla.
