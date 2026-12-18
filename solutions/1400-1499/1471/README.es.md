# 1471. Distancias ponderadas con dos métodos de ancestro común

[Timus 1471](https://acm.timus.ru/problem.aspx?space=1&num=1471) · dificultad 163 · trees

Problema original de Dmitry Zhukov, del concurso de la Universidad Estatal de los Urales y la Universidad Técnica Estatal de Oriol en el campus de verano de Petrozavodsk, agosto de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol tiene n vértices (1 ≤ n ≤ 50000), numerados de 0 a n − 1, y
n − 1 aristas con peso (de 0 a 1000). Para cada una de m preguntas
(1 ≤ m ≤ 75000) hay que escribir la longitud del camino entre dos
vértices dados.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n. Siguen n−1 líneas con enteros u,v,w: extremos y peso. La siguiente contiene el entero m y siguen m líneas de pares de índices enteros. Las aristas forman el árbol indicado y todos los índices pertenecen a0..n−1.

## Salida

Una distancia por línea.

## Evaluación

El comparador exact normaliza CRLF/LF al leer texto y elimina espacios finales del conjunto de salida. Conserva espacios iniciales/internos y distribución de líneas; imprime una distancia entera por consulta en orden de entrada.

## Ejemplos

```
5
0 1 4
1 2 0
1 3 7
3 4 2
5
0 4
2 4
3 2
1 1
4 0
```

```
13
9
7
0
13
```

## Solución

Se cuelga el árbol del vértice 0 y se guarda la distancia de cada
vértice a la raíz. El camino entre a y b sube hasta su ancestro común
más bajo, así que su longitud es dist(a) + dist(b) − 2·dist(lca). El
ancestro sale del recorrido de Euler: un recorrido en profundidad que
escribe un vértice al entrar en él y otra vez tras cada hijo. Entre las
primeras apariciones de a y b el recorrido pasa por su ancestro común y
no sube más, así que el ancestro es el vértice menos profundo de ese
tramo. Una tabla dispersa de mínimos sobre tramos de longitud 2^k lo
resuelve con dos consultas que se solapan. `O(n log n)` para
construirla, `O(1)` por pregunta.

Detalles a tener en cuenta:

- un camino de 50000 vértices es demasiado profundo para la recursión en
  la mayoría de los lenguajes, así que el recorrido lleva su propia pila
  (gen3);
- el vértice 0 puede ser una hoja y las aristas vienen en cualquier
  sentido (prueba 03);
- un único vértice no tiene aristas y una pregunta puede nombrar dos
  veces el mismo vértice (prueba 02).

## Soluciones optimizadas

Las variantes compactas sustituyen mínimos del recorrido Euler por caminos pesados. Un orden de anchura obtiene padres, profundidades y distancias raíz sin recursión, pero guardaO(n) orden/cola. En orden inverso suma tamaños de subárboles y elige el hijo máximo como pesado. Cada vértice conserva cabeza de cadena. La consulta salta desde la cabeza más profunda a su padre hasta igualar cabezas; el vértice menos profundo es el ancestro. Cada arista ligera hacia arriba al menos duplica el subárbol:O(log n) saltos. PreprocesamientoO(n), consultas totalesO(m log n), grafo/cadenasO(n).

C++, Go y Java usan lectores enteros acotados de cuatroKiB; Java sustituye StreamTokenizer. Rust también lee con búfer acotado sin String completa y guarda distancias i32. Python lee bloques de cuatroKiB, libera adyacencia tras preparar y escribe lotes de hasta1024 respuestas; sus cadenas aún ocupanO(n). La distancia raíz máxima es49999000 y la suma de dos de ellas cabe en signed32bits. Todo proviene de entrada, sin secuencia pregenerada.

Cada familia conserva una sola variante optimizada de caminos pesados. El adaptador Go adicional Euler/adyacencia compacta pasa al archivo privado: quedan cinco bases Euler y Go pesado mejora ambas métricas frente al adaptador. C++, Go, Java y Python mejoran ambas métricas frente a sus bases; Rust tiene igual tiempo mostrado y menor memoria. Los pares exactos figuran solo en tablas.

## Notas por lenguaje

Euler con tabla dispersa usaO(n log n) almacenamiento de grafo/RMQ yO(1) por consulta; caminos pesados intercambian consultasO(log n) por preparación/espacioO(n). Añade bytes físicos para lectura completa y texto para respuestas acumuladas: Rust básico retiene ambos, Python básico acumula respuestas y Python compacto acota lotes. La cola de anchura ocupa explícitamenteO(n), aunque no haya recursión ni pila de profundidad.

Las cinco familias tienen fuentes aptas según los [criterios compartidos](../../RATING_CRITERIA.md). Las bases siguen siendo útiles sin alcanzar la meta rápida. Solo se ignora memoria estrictamente bajo1024KB. `tests/test_distances.py` sigue independientemente caminos únicos mediante anchura para cada consulta guardada, incluido el ejemplo propio; las suites completas ejecutan también todos los árboles generados máximos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1471_trees.cpp](1471_trees.cpp) | G++ 13.2 x64 | trees | O(n log n + m) | AC | 0.218 s | 9772 KB | 11286556 |
| [1471_trees.go](1471_trees.go) | Go 1.14 x64 | trees | O(n log n + m) | AC | 0.250 s | 24328 KB | 11307211 |
| [1471_trees.java](1471_trees.java) | Java 1.8 | trees | O(n log n + m) | AC | 0.187 s | 18492 KB | 11307212 |
| [1471_trees.py](1471_trees.py) | Python 3.12 x64 | trees | O(n log n + m) | AC | 0.937 s | 44300 KB | 11307213 |
| [1471_trees.rs](1471_trees.rs) | Rust 1.75 x64 | trees | O(n log n + m) | AC | 0.046 s | 22180 KB | 11286571 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1471_trees_bfs_optimized.cpp](1471_trees_bfs_optimized.cpp) | G++ 13.2 x64 | trees, bfs | O(n + m log n) | AC | 0.062 s | 4408 KB | 11307214 |
| [1471_trees_bfs_optimized.go](1471_trees_bfs_optimized.go) | Go 1.14 x64 | trees, bfs | O(n + m log n) | AC | 0.078 s | 9388 KB | 11307215 |
| [1471_trees_bfs_optimized.java](1471_trees_bfs_optimized.java) | Java 1.8 | trees, bfs | O(n + m log n) | AC | 0.171 s | 12544 KB | 11307216 |
| [1471_trees_bfs_optimized.py](1471_trees_bfs_optimized.py) | Python 3.12 x64 | trees, bfs | O(n + m log n) | AC | 0.359 s | 25332 KB | 11307218 |
| [1471_trees_bfs_optimized.rs](1471_trees_bfs_optimized.rs) | Rust 1.75 x64 | trees, bfs | O(n + m log n) | AC | 0.046 s | 8436 KB | 11307219 |
