# 1752. Árbol 2

[Timus 1752](https://acm.timus.ru/problem.aspx?space=1&num=1752) · dificultad 259 · graphs

Problema original de Petr Lezhankin, del concurso de la USATU de Ufá en el campus de entrenamiento de verano de Petrozavodsk, agosto de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En un árbol de n vértices, la distancia entre dos vértices es el número
de aristas del camino entre ellos. Para cada consulta, un vértice v y un
número d, hallar un vértice a distancia exactamente d de v.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

La primera línea contiene n (1 ≤ n ≤ 20000) y q (1 ≤ q ≤ 50000). Cada una de las n − 1 líneas siguientes da los dos extremos de una arista, numerados del 1 al n. Siguen q líneas con una consulta v d por línea (1 ≤ v ≤ n, 0 ≤ d ≤ n).

## Salida

Escribe q líneas en el orden de las consultas. En cada una indica cualquier vértice a distancia d de v o 0 si no existe.

## Evaluación

El checker semántico exige exactamente q tokens enteros en 0..n. Si el token de referencia es cero, exige cero al concursante: confía en la imposibilidad de referencia, sin probarla independientemente. En otro caso verifica el vértice no nulo mediante otra tabla LCA de distancias. Acepta cualquier testigo correcto y espacios; rechaza tokens extra. BFS/comprobaciones locales de diámetro validan la factibilidad de referencia por separado.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 8
1 2
2 3
3 4
2 5
5 6
5 7
2 0
2 3
4 4
1 2
3 2
6 3
7 1
5 7
```

Salida:

```
2
0
6
5
1
1
5
0
```

## Solución

Fijemos un diámetro del árbol, un camino de longitud máxima con extremos a y b.
Para cada vértice v, al menos uno de esos extremos está a la máxima distancia
de v. El extremo elegido puede depender de v. Así que
si existe un vértice a distancia d, uno de los dos extremos, a o b, está
a distancia al menos d, y el camino de v hacia él pasa por un vértice
a distancia exactamente d.

Sea y la proyección de un vértice u sobre el diámetro a–b. La distancia de u a y no supera la distancia de y a ninguno de los extremos, pues existiría un camino más largo. Si v se proyecta en x e y pertenece a x–b, pasar por x e y da dist(v,u) ≤ dist(v,b). Al otro lado se usa a. La cota sigue siendo válida cuando x = y incluso si las ramas comparten aristas.

Los extremos se hallan del modo habitual: el vértice más profundo visto
desde el vértice 1 es a, y el más profundo visto desde a es b. Al
recorrer el árbol en profundidad desde una raíz, el camino actual desde
la raíz se guarda en un arreglo por profundidad. Cuando el recorrido
llega a v a profundidad h, cada consulta aún sin responder en v con
d ≤ h se responde con el vértice a profundidad h − d de ese camino.
Tres recorridos, desde 1, desde a y desde b, responden todas las consultas
que tienen respuesta; el resto recibe 0. El tiempo y el espacio son
`O(n + q)`.

En nuestro ejemplo, la tercera consulta admite 6 o 7: ambos a cuatro aristas de 4. (2,0) responde 2; no existe vértice a tres aristas de 2 ni a siete de 5, por lo que esas respuestas son cero.

Trampas:

- se deben saltar todos los caracteres en blanco antes de cada entero,
  incluido el tabulador inicial de la prueba 06; de lo contrario, una
  consulta válida puede leerse como una consulta al vértice 0;
- una consulta con d = 0 se responde con el propio v;
- un camino de 20000 vértices es demasiado profundo para la recursión en
  algunos lenguajes, así que el recorrido usa su propia pila;
- las consultas son muchas, así que se agrupan por vértice en lugar de
  hacer un recorrido para cada una.

## Soluciones optimizadas

C++, Go y Rust guardan enlaces de adyacencia, consultas y caminos en celdas sin signo de 16 bits. Los vértices y distancias no superan 20000, los índices de aristas dirigidas 39998 y los de consultas 50000. Cero termina una lista y 65535 es distinto de toda profundidad válida. Los arreglos ocupan O(n+q). C++ y Go recargan búferes acotados. Rust también guarda los I bytes del texto de entrada, añadiendo O(I).

Python conserva listas de adyacencia para iterar con rapidez y almacena enlaces de consultas, distancias y respuestas en arreglos sin signo de 16 bits. Una búsqueda en anchura desde 1 halla un extremo del diámetro sin procesar consultas. Dos recorridos iterativos en profundidad usan el camino indexado por profundidad. El primero vuelve a enlazar en cada vértice solo las consultas pendientes para el segundo. Cada consulta se visita a lo sumo dos veces. El árbol y las consultas requieren tiempo y espacio O(n+q) más O(I) para separar la entrada.

## Notas por lenguaje

Las versiones optimizadas de C++, Python y Rust redujeron tanto el tiempo como la memoria. Go usó menos memoria con el mismo tiempo registrado. A falta de envíos comparables para Go y Rust, la evaluación usa el algoritmo de C++ y las pruebas locales. La versión básica de Java cumple los criterios. El verificador admite distintos vértices válidos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1752_graphs.cpp](1752_graphs.cpp) | G++ 13.2 x64 | graphs | O(n + q) | AC | 0.109 s | 1500 KB | 11342708 |
| [1752_graphs.go](1752_graphs.go) | Go 1.14 x64 | graphs | O(n + q) | AC | 0.046 s | 6852 KB | 11342709 |
| [1752_graphs.java](1752_graphs.java) | Java 1.8 | graphs | O(n + q) | AC | 0.125 s | 3736 KB | 11342710 |
| [1752_graphs.py](1752_graphs.py) | Python 3.12 x64 | graphs | O(n + q) | AC | 0.328 s | 21336 KB | 11342712 |
| [1752_graphs.rs](1752_graphs.rs) | Rust 1.75 x64 | graphs | O(n + q) | AC | 0.046 s | 4164 KB | 11342713 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1752_graphs_optimized.cpp](1752_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N+Q) | AC | 0.031 s | 376 KB | 11342597 |
| [1752_graphs_optimized.go](1752_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N+Q) | AC | 0.046 s | 1756 KB | 11308205 |
| [1752_graphs_optimized.py](1752_graphs_optimized.py) | Python 3.12 x64 | graphs | O(N+Q) | AC | 0.203 s | 12128 KB | 11342442 |
| [1752_graphs_optimized.rs](1752_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+Q) | AC | 0.031 s | 2124 KB | 11308207 |
