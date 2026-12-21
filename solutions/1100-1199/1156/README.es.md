# 1156. Repartir 2N problemas en dos rondas separando los problemas parecidos

[Timus 1156](https://acm.timus.ru/problem.aspx?space=1&num=1156) · dificultad 320 · graphs

Problema original de Evgeny Bryzgalov, del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que repartir `2N` problemas, `1 ≤ N ≤ 50`, en dos rondas de `N`
problemas. `0 ≤ M ≤ 100` pares de problemas son parecidos y no pueden estar en
la misma ronda. Imprime las dos rondas, o `IMPOSSIBLE`.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N y M (1 ≤ N ≤ 50, 0 ≤ M ≤ 100). Cada una de las M líneas siguientes contiene los números de dos problemas similares. Los problemas se numeran del 1 al 2N.

## Salida

Dos líneas con los `N` problemas de cada ronda, o `IMPOSSIBLE`.

## Evaluación

Se acepta cualquier reparto válido. El comprobador verifica que las dos
líneas tienen `N` problemas cada una y juntas todos los problemas de 1 a
`2N`, que ningún par parecido comparte ronda y que `IMPOSSIBLE` solo se
imprime cuando no existe reparto.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4
1 2
2 3
3 4
5 6
```

Salida:

```
1 3 5
2 4 6
```

## Solución

Se unen con aristas los problemas parecidos. Dentro de una componente
conexa, la ronda de un problema decide las de todos los demás: los
vecinos se alternan. Así que cada componente debe poder colorearse con
dos colores, y un ciclo impar hace imposible el reparto. Una componente
con clases de tamaños `a` y `b` da a la primera ronda `a` o `b`
problemas, y los problemas sin pareja son componentes de tamaño `(1, 0)`.

Falta elegir, para cada componente, qué clase va a la primera ronda para
que esta tenga exactamente `N` problemas. Es una suma de subconjuntos
sobre las componentes: `reach[k]` guarda los tamaños que pueden dar las
primeras `k` componentes, y un recorrido hacia atrás desde `N` recupera la
elección. Hay como mucho `2N = 100` componentes y tamaños hasta `N`, así
que la tabla es diminuta.

Sea C<=2N el número de componentes. Adyacencias, colores, miembros
y pilas explícitas usan O(N+M) palabras. Las bases nativas conservan
(C+1)(N+1) celdas para reconstruir; Python simple hasta N+1 entradas
por cada una de C+1 filas. Espacio auxiliar O(N+M+CN), como máximo
O(N²+M), no solo la fila actual. Python/Rust añaden I bytes de
entrada retenida. Solo C++ optimizado guarda C+1 palabras de ancho fijo y reserva espacio para 100 vértices y 200 arcos. Rust utiliza listas de adyacencia dinámicas y la tabla booleana completa. Python bitmask
guarda C+1 enteros de hasta 2N+1 bits al no truncar sumas mayores
que N: O(CN) bits DP más O(N+M) palabras de grafo. Sin pila recursiva.

Detalles a tener en cuenta:

- colorear no basta: los tamaños de las clases deben sumar `N`;
- un problema parecido a sí mismo hace imposible el reparto;
- un par puede darse dos veces;
- los problemas de cada ronda pueden imprimirse en cualquier orden; aquí
  van en orden creciente.

Las respuestas se comprobaron con el comprobador en todas las pruebas, y
la posibilidad del reparto se comparó con probar todas las elecciones de
`N` problemas en 200 entradas aleatorias de hasta 14 problemas.

## Soluciones optimizadas

Cada bit marca un tamaño alcanzable. Para un componente con lados de tamaños a y b, se desplaza la fila anterior a la izquierda a y b posiciones y se combinan ambos resultados con OR. Al retroceder se elige un lado cuyo bit predecesor esté activo en la fila anterior.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — los tiempos solo empatan al aplicar el mínimo histórico de 0,015 s para la comparación. La versión optimizada consume menos memoria. Las tablas conservan las mediciones originales.
- **Python** — mismo tiempo, menos memoria.

## Notas por lenguaje

C++ básico guarda un vector de vecinos por vértice y una tabla de tamaños alcanzables. C++ optimizado usa arreglos planos para las listas de adyacencia y una palabra de 64 bits por fila porque el objetivo no supera 50. Python básico guarda los tamaños alcanzables en conjuntos. Python optimizado utiliza enteros de precisión arbitraria como conjuntos de bits y ordena los vértices elegidos antes de imprimirlos.
## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1156_graphs.cpp](1156_graphs.cpp) | G++ 13.2 x64 | graphs | O(N·(N + M)) | AC | 0.001 s | 224 KB | 11281228 |
| [1156_graphs.go](1156_graphs.go) | Go 1.14 x64 | graphs | O(N·(N + M)) | AC | 0.015 s | 1136 KB | 11281244 |
| [1156_graphs.java](1156_graphs.java) | Java 1.8 | graphs | O(N·(N + M)) | AC | 0.093 s | 616 KB | 11281275 |
| [1156_graphs.py](1156_graphs.py) | Python 3.12 x64 | graphs | O(N·(N + M)) | AC | 0.078 s | 892 KB | 11281259 |
| [1156_graphs.rs](1156_graphs.rs) | Rust 1.75 x64 | graphs | O(N·(N + M)) | AC | 0.015 s | 244 KB | 11281295 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1156_graphs_optimized.cpp](1156_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N + M), N ≤ 50 | AC | 0.015 s | 112 KB | 11310650 |
| [1156_graphs_bitmask_optimized.py](1156_graphs_bitmask_optimized.py) | Python 3.12 x64 | graphs, bitmask | O(N + M + N²) | AC | 0.078 s | 776 KB | 11344106 |
