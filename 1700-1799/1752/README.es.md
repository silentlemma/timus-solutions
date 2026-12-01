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

n (1 ≤ n ≤ 20000) y q (1 ≤ q ≤ 50000), luego las n − 1 aristas y luego
q consultas v (1 ≤ v ≤ n) y d (0 ≤ d ≤ n).

## Salida

Para cada consulta, un vértice a distancia d de v, o 0 si no lo hay. Se
acepta cualquier vértice válido.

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

Para cualquier diámetro fijo del árbol, su camino más largo, al menos
uno de sus extremos es un vértice más lejano de cada vértice v. Así que
si existe un vértice a distancia d, uno de los dos extremos, a o b, está
a distancia al menos d, y el camino de v hacia él pasa por un vértice
a distancia exactamente d.

Los extremos se hallan del modo habitual: el vértice más profundo visto
desde el vértice 1 es a, y el más profundo visto desde a es b. Al
recorrer el árbol en profundidad desde una raíz, el camino actual desde
la raíz se guarda en un arreglo por profundidad. Cuando el recorrido
llega a v a profundidad h, cada consulta aún sin responder en v con
d ≤ h se responde con el vértice a profundidad h − d de ese camino.
Tres recorridos, desde 1, desde a y desde b, responden todas las consultas
que tienen respuesta; el resto recibe 0. El tiempo y el espacio son
`O(n + q)`.

Los enteros se separan por caracteres en blanco, incluidos los tabuladores.
Las cinco versiones apilan los vecinos en orden inverso al de entrada y
conservan la primera respuesta encontrada, por lo que eligen los mismos vértices.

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

BFS independientes desde cada vértice comprueban todas las consultas vértice/distancia en árboles pequeños y espacios mixtos. Se validan estructura, límites y factibilidad de referencias en pruebas fijas/generadas actuales; los diez fuentes pasan la batería completa. Distintos testigos válidos no tienen que coincidir.

## Soluciones optimizadas

No cambia el algoritmo lineal del árbol con extremos del diámetro y caminos DFS. Las cotas de índices de vértices, aristas, consultas y distancias permiten almacenamiento sin signo de 16 bits, con operaciones intermedias suficientemente anchas. Se eliminan campos de consultas ya innecesarios y se reutilizan arreglos. El mismo invariante de camino elige los mismos ancestros y distancias: solo cambia la representación.

El espacio sigue O(n+q): adyacencia, listas de consultas, respuesta, profundidad, camino y pila DFS explícita. Vértices≤20000, aristas dirigidas≤39998, consultas≤50000 y distancias≤20000 caben en 16 bits sin signo. Cero marca enlace ausente; 65535 marca profundidad no visitada y no coincide con ninguna legal. Java usa char y Python array('H'), con índices/cuentas intermedias suficientemente anchos. C++/Go/Java compactos rellenan búferes fijos de 4096 bytes; Java también vacía un búfer fijo de salida. Python compacto analiza líneas de forma diferida, con máximo de entrada según la mayor línea física, y concatena O(q) cadenas de salida: no son dos búferes fijos. Rust conserva I bytes de lectura completa, añadiendo O(I). Se excluyen gastos de runtime/asignador. Las bases se conservan; los pares compactos Java/Python ahorran memoria pero son más lentos: compacto no garantiza aceleración.

- `1752_graphs_optimized.cpp`: 0.031 s / 372 KB; base `1752_graphs.cpp`: 0.109 s / 1492 KB; cambio respecto a la base: tiempo -71.6%, memoria -75.1%.
- `1752_graphs_optimized.go`: 0.046 s / 1756 KB; base `1752_graphs.go`: 0.062 s / 6500 KB; cambio respecto a la base: tiempo -25.8%, memoria -73.0%.
- `1752_graphs_optimized.java`: 0.125 s / 1100 KB; base `1752_graphs.java`: 0.109 s / 3748 KB; cambio respecto a la base: tiempo +14.7%, memoria -70.7%.
- `1752_graphs_optimized.py`: 0.296 s / 4832 KB; base `1752_graphs.py`: 0.265 s / 21232 KB; cambio respecto a la base: tiempo +11.7%, memoria -77.2%.
- `1752_graphs_optimized.rs`: 0.031 s / 2124 KB; base `1752_graphs.rs`: 0.078 s / 4136 KB; cambio respecto a la base: tiempo -60.3%, memoria -48.6%.

## Notas por lenguaje

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% en métricas exigidas para toda familia, solo tiempo bajo 1024 KB y referencia escasa con 1–10 rivales exactos. Se excluyen tiempos ajenos inferiores a 0.015 s y se toma el mayor límite relativo o de un tick.

Caché: C++ tiene 75 rivales; base falla tiempo 45/76, compacto de 372 KB pasa solo tiempo 2/76. Java tiene 32: ambas versiones pasan tiempo/memoria 1/33. CPython tiene cuatro rivales exactos, no las ocho entradas actuales Python/PyPy; tercero #10715555 (0.906 s/15960 KB) da límites 1.04190 s/18354 KB. Base 0.265 s/21232 KB falla memoria pese al tiempo 1/9; compacto 0.296 s/4832 KB pasa ambos.

Go y Rust no tienen resultados ajenos ni ampliando a toda su familia: carecen de puesto numérico. Compactos #11308205 y #11308207 tienen aprobaciones cualitativas privadas explícitas frente a C++ Accepted exacto #11308204, revisadas individualmente para el contrato actual. Validan algoritmo/espacio, no un primer puesto medido. Se conservan bases y compactos distintos; IDs Accepted y parejas tiempo/memoria iguales.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1752_graphs.cpp](1752_graphs.cpp) | G++ 13.2 x64 | graphs | O(n + q) | AC | 0.109 s | 1492 KB | 11308923 |
| [1752_graphs.go](1752_graphs.go) | Go 1.14 x64 | graphs | O(n + q) | AC | 0.062 s | 6500 KB | 11298038 |
| [1752_graphs.java](1752_graphs.java) | Java 1.8 | graphs | O(n + q) | AC | 0.109 s | 3748 KB | 11308924 |
| [1752_graphs.py](1752_graphs.py) | Python 3.12 x64 | graphs | O(n + q) | AC | 0.265 s | 21232 KB | 11298042 |
| [1752_graphs.rs](1752_graphs.rs) | Rust 1.75 x64 | graphs | O(n + q) | AC | 0.078 s | 4136 KB | 11308925 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1752_graphs_optimized.cpp](1752_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N+Q) | AC | 0.031 s | 372 KB | 11308204 |
| [1752_graphs_optimized.go](1752_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N+Q) | AC | 0.046 s | 1756 KB | 11308205 |
| [1752_graphs_optimized.java](1752_graphs_optimized.java) | Java 1.8 | graphs | O(N+Q) | AC | 0.125 s | 1100 KB | 11309392 |
| [1752_graphs_optimized.py](1752_graphs_optimized.py) | Python 3.12 x64 | graphs | O(N+Q) | AC | 0.296 s | 4832 KB | 11308203 |
| [1752_graphs_optimized.rs](1752_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+Q) | AC | 0.031 s | 2124 KB | 11308207 |
