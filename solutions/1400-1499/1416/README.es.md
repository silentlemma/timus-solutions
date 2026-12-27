# 1416. Confidencial

[Timus 1416](https://acm.timus.ru/problem.aspx?space=1&num=1416) · dificultad 385 · graphs

Problema original de Den Raskovalov, del Campeonato de la Universidad Estatal de los Urales, 29 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo conexo tiene n vértices (2 ≤ n ≤ 500) y m aristas con costes
de 0 a 1000, con como mucho una arista entre dos vértices. Hay que
imprimir el coste de un árbol generador mínimo y el coste del siguiente
árbol generador por coste (que puede ser igual al primero), o −1 si no
hay otro árbol generador.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene los enteros n y m, los números de vértices y aristas no dirigidas, 2≤n≤500 y 1≤m≤n(n−1)/2. Siguen m líneas con extremos enteros a,b en 1..n y coste entero w en 0..1000. No hay bucles ni aristas paralelas y el grafo es conexo.

## Salida

«Cost: » y el primer coste, luego «Cost: » y el segundo.

## Comprobación

Se compara exactamente la salida completa tras normalizar los saltos CRLF/LF y quitar espacio en blanco final: dos líneas con Cost: y los costes del primer y segundo árbol. Importan mayúsculas, dos puntos, el espacio siguiente y salto interior. El segundo coste puede igualar el primero; -1 sólo si no existe otro conjunto de aristas de árbol generador.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 7
1 2 3
2 3 3
3 4 3
4 5 3
5 1 3
1 3 1
3 5 1
```

Salida:

```
Cost: 8
Cost: 8
```

### Ejemplo 2

Entrada:

```
4 3
1 4 0
2 4 5
3 2 2
```

Salida:

```
Cost: 7
Cost: -1
```

## Solución

Fijemos el árbol mínimo T elegido por Prim. Añadir una arista e ajena a T crea un ciclo; quitamos una arista h de peso máximo en el camino de T entre sus extremos. Obtenemos otro árbol de coste `weight(T) + w(e) - w(h)`. Minimizamos entre todas las aristas externas. Si no existen, el propio grafo es un árbol y el segundo coste es -1.

¿Por qué basta para este T concreto? Sea U el árbol más barato distinto de T y elijamos una arista e de U que no pertenece a T. Quitar e divide U en dos partes. El camino entre sus extremos en T cruza ese corte mediante alguna arista f, por lo que `U - e + f` es un árbol generador. La optimalidad de T implica `weight(T) + w(e) - w(f) <= weight(U)`. Como h es la más pesada del camino, quitar h en lugar de f no aumenta el candidato. Cada candidato es distinto de T, de modo que su mínimo es exactamente el coste de U. El argumento incluye incrementos cero cuando hay varios árboles mínimos empatados.

Con hasta 500 vértices, el algoritmo de Prim sobre la matriz de costes
cuesta O(n²). La arista más pesada de cada camino del árbol sale de
paso: cuando el vértice v entra por el padre p con una arista de coste
c, para cada vértice u ya en el árbol
heaviest(u, v) = max(heaviest(u, p), c). `O(n² + m)`.

Detalles a tener en cuenta:

- el segundo árbol puede costar lo mismo que el primero (prueba 01);
- un grafo que ya es un árbol no tiene segundo árbol (pruebas 02, 03,
  gen2);
- los costes pueden ser 0 (pruebas 04, 06).

## Soluciones optimizadas

C++ y Rust compactos conservan las mismas recurrencias de Prim y de la arista máxima del camino en dos matrices planas de 16 bits. El centinela de arista ausente supera todos los pesos legales. Cuando una arista entra en el árbol, ambos extremos ya están fijados: marcarla ausente no altera futuras relajaciones. El recorrido final ve exactamente las aristas ajenas al árbol. Un incremento cero es óptimo y permite terminar antes. No hacen falta una lista de aristas ni una matriz de pertenencia al árbol separadas. Con n <= 500 y pesos <= 1000, los totales y candidatos caben en enteros con signo de 32 bits.

C++ rellena un búfer de entrada de 16384 bytes. Rust lee todos los bytes y convierte directamente los tokens decimales, conservando O(I) espacio para I bytes de entrada. El estado algorítmico es O(n²) en ambos y el espacio total Rust es O(n² + I). El tiempo, incluida la entrada, es O(n² + m + I). Rust usa la entrada ordinaria main y la salida estándar.

Go optimizado mantiene las estructuras del grafo de la versión legible, con un búfer rellenable de 8192 bytes y conversión y salida enteras especializadas. Su espacio algorítmico es O(n² + m), con espacio de entrada acotado para los tokens numéricos habituales.

Los envíos C++ y Go seleccionados mejoran ambas mediciones respecto de sus bases. Con el suelo temporal compartido, Rust empata el tiempo y usa menos memoria, cumpliendo el umbral aplicable. Las mediciones emparejadas incluyen ruido del juez y no aíslan el efecto de un cambio de código. Java y Python legibles ya cumplen; las bases Go y Rust se conservan para enseñanza pero incumplen sus límites de memoria. C++ básico conserva el algoritmo legible de intercambio. No hacen falta copias rápidas idénticas.

## Notas por lenguaje

Las bases mantienen matrices de pesos, máximos de caminos y pertenencia al árbol, una lista de aristas y O(n) estado de Prim, con O(n² + m) espacio algorítmico. Los lectores de entrada completa también conservan texto o tokens; la salida acumulada solo contiene dos enteros acotados. C++ compacto usa un búfer acotado, mientras Rust compacto conserva además I bytes de entrada. Todas las versiones calculan a partir del grafo actual, sin tablas de respuestas preparadas.

Se aplican los [criterios compartidos](../../../docs/RATING_CRITERIA.md) a cada fuente y compilador exactos. Solo las tablas contienen los identificadores Accepted actuales y sus mediciones emparejadas de tiempo y memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1416_graphs.cpp](1416_graphs.cpp) | G++ 13.2 x64 | graphs | O(n^2 + m) | AC | 0.187 s | 3448 KB | 11286111 |
| [1416_graphs.go](1416_graphs.go) | Go 1.14 x64 | graphs | O(n^2 + m) | AC | 0.203 s | 10568 KB | 11286112 |
| [1416_graphs.java](1416_graphs.java) | Java 1.8 | graphs | O(n^2 + m) | AC | 0.109 s | 8164 KB | 11286114 |
| [1416_graphs.py](1416_graphs.py) | Python 3.12 x64 | graphs | O(n^2 + m) | AC | 0.39 s | 44108 KB | 11328275 |
| [1416_graphs.rs](1416_graphs.rs) | Rust 1.75 x64 | graphs | O(n^2 + m) | AC | 0.015 s | 9656 KB | 11286115 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1416_graphs_optimized.cpp](1416_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(n^2 + m) | AC | 0.015 s | 1132 KB | 11310409 |
| [1416_graphs_parsing_implementation_optimized.go](1416_graphs_parsing_implementation_optimized.go) | Go 1.14 x64 | graphs, parsing, implementation | O(n^2 + m) | AC | 0.046 s | 8900 KB | 11331024 |
| [1416_graphs_implementation_optimized.rs](1416_graphs_implementation_optimized.rs) | Rust 1.75 x64 | graphs, implementation | O(n^2 + m) | AC | 0.015 s | 3156 KB | 11345900 |
