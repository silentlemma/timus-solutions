# 1227. Una ruta de rally de longitud dada por carreteras de un solo sentido

[Timus 1227](https://acm.timus.ru/problem.aspx?space=1&num=1227) · dificultad 302 · graphs

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `M ≤ 100` ciudades y `N ≤ 10⁴` carreteras de doble sentido de
longitudes dadas. Por seguridad, cada carretera de la ruta del rally se
recorre en un solo sentido, y la ruta puede empezar y acabar en cualquier
punto de una carretera. Hay que decidir si existe una ruta de longitud
exactamente `S ≤ 2·10⁶`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea da enteros `1 ≤ M ≤ 100`, `1 ≤ N ≤ 10000`, `1 ≤ S ≤ 2000000`: ciudades, carreteras y longitud. Siguen N líneas de enteros P,Q,R con `1 ≤ P,Q ≤ M` y `1 ≤ R ≤ 32000`. La carretera une las ciudades P y Q y tiene longitud R. Ciudades desde 1; no se excluyen lazos ni carreteras paralelas. Puede empezarse/terminarse dentro de una carretera, pero cada carretera usada mantiene una dirección elegida durante toda la ruta.

## Salida

`YES` o `NO`.

## Evaluación

Se compara un solo token YES o NO en mayúsculas. Se rechazan tokens adicionales.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 3 9
1 2 2
2 3 3
2 4 4
```

Salida:

```
NO
```

### Ejemplo 2

Entrada:

```
2 2 15
1 2 3
1 2 5
```

Salida:

```
YES
```

## Solución

Si las carreteras contienen un ciclo, la ruta puede darle vueltas una y
otra vez en el mismo sentido, así que cualquier longitud es posible. Un
bucle de una ciudad a sí misma, o una segunda carretera entre las mismas
dos ciudades, también es un ciclo. Una estructura de conjuntos disjuntos
detecta la primera carretera cuyos extremos ya están conectados.

Si no, las carreteras forman un bosque. Recorrer cada carretera en un
solo sentido significa que la ruta nunca puede dar la vuelta, así que
sigue un camino simple, y como puede empezar y parar a mitad de una
carretera, se alcanza cualquier longitud hasta la del camino más largo.
El camino más largo de un árbol es su diámetro: desde cualquier ciudad se
va a la más lejana, y desde allí otra vez a la más lejana. La respuesta
es `YES` exactamente cuando el diámetro de algún árbol es al menos `S`.
`O(N + M²)`, o `O(N + M log M)` en Python.

La cota O(N + M log M) de Python básico supone un coste amortizado esperado constante por operación en los diccionarios de distancias y el conjunto de visitados. Con sondeos lineales la cota conservadora es O(N + M²).

Detalles a tener en cuenta:

- una carretera de una ciudad a sí misma cuenta como ciclo;
- dos carreteras entre el mismo par de ciudades también permiten dar
  vueltas sin fin;
- el bosque puede tener varios árboles, y cada uno necesita su propio
  diámetro;
- una ruta exactamente tan larga como el diámetro está permitida.

Las respuestas se compararon con una solución escrita aparte en 200
mapas aleatorios con y sin ciclos, con `S` cerca del diámetro.

Solo se guardan aristas aceptadas del bosque: antes del primer ciclo hay como máximo M−1 aunque N=10000. Adyacencia, DSU, distancias, marcas y pilas ocupan O(M) espacio vivo de grafo, no O(N) carreteras. Python/Rust sencillos retienen además entrada completa O(I). C++/Go sencillos leen tokens acotados en flujo; Java guarda línea H y búferes. La DP en árboles de Rust lee bytes en flujo, estado O(M) y recursión hasta M. Python optimizado mantiene línea y arrays padre/profundidad/orden, O(M+H+B). Go optimizado reserva realmente arrays para 100 ciudades y 200 aristas dirigidas, recursión y 4096 bytes de entrada incluso con M menor. Los recorridos cambian el trabajo del bosque; las cotas conservadoras incluyen DSU e inicialización.

## Soluciones optimizadas

Las versiones en Go, Rust y Python siguen detectando ciclos con conjuntos disjuntos. En el bosque basta un recorrido por árbol. Cada hijo aporta su camino descendente más largo. Antes de guardar la mayor rama, se combina la nueva con la mejor ya vista en esa ciudad. Un camino que pasa por la ciudad usa dos ramas distintas o empieza en la propia ciudad, así que basta comprobar esas sumas. Python guarda el orden del recorrido y lo procesa al revés para combinar las ramas de los hijos antes que las de sus padres. Go guarda las listas de adyacencia en un solo vector con índices de vértice y de arista de un byte. El recorrido es lineal en el tamaño del bosque.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Python** — mismo tiempo, menos memoria.

## Notas por lenguaje

En Rust la DP en árboles figura junto al doble recorrido como segundo algoritmo básico. Usó menos memoria pero tardó más. Go usa arreglos compactos de adyacencia y Python procesa los vértices en orden inverso para evitar la recursión.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1227_graphs.cpp](1227_graphs.cpp) | G++ 13.2 x64 | graphs | O(N + M²) | AC | 0.015 s | 204 KB | 11283720 |
| [1227_graphs.go](1227_graphs.go) | Go 1.14 x64 | graphs | O(N + M²) | AC | 0.031 s | 1268 KB | 11283721 |
| [1227_graphs.java](1227_graphs.java) | Java 1.8 | graphs | O(N + M²) | AC | 0.093 s | 800 KB | 11283729 |
| [1227_graphs.py](1227_graphs.py) | Python 3.12 x64 | graphs | O(N + M log M) expected, O(N + M²) worst case | AC | 0.078 s | 2608 KB | 11283726 |
| [1227_graphs.rs](1227_graphs.rs) | Rust 1.75 x64 | graphs | O(N + M²) | AC | 0.015 s | 464 KB | 11283730 |
| [1227_dsu_dp.rs](1227_dsu_dp.rs) | Rust 1.75 x64 | dsu, dp | O(N + M²) | AC | 0.031 s | 212 KB | 11310397 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1227_dsu_dp_optimized.go](1227_dsu_dp_optimized.go) | Go 1.14 x64 | dsu, dp | O(N + M²) | AC | 0.015 s | 792 KB | 11310847 |
| [1227_dsu_dp_optimized.py](1227_dsu_dp_optimized.py) | Python 3.12 x64 | dsu, dp | O(N + M²) | AC | 0.078 s | 720 KB | 11310339 |
